// SerraOS — Painel do OneDrive: uma conta
#include "conta.h"
#include "diagnostico.h"

#include <KConfigGroup>
#include <KSharedConfig>

#include <QDesktopServices>
#include <QDir>
#include <QFile>
#include <QFileInfo>
#include <QHash>
#include <QLocale>
#include <QProcess>
#include <QRegularExpression>
#include <QStandardPaths>
#include <QTimer>
#include <QUrl>

using namespace Qt::Literals::StringLiterals;

// quanto do fim do registro é lido: na primeira vez, o bastante para achar uma falha de horas atrás que
// ainda valha; depois só o que mudou
namespace { constexpr int Linhas = 200, LinhasNaPrimeira = 3000; }

Conta::Conta(const QString &id, const QString &nome, const QString &pasta, const QString &icone, QObject *parent)
    : QObject(parent), m_id(id), m_nome(nome), m_pasta(pasta), m_icone(icone)
{
}

QString Conta::caminho() const { return QDir::homePath() + u'/' + m_pasta; }
QString Conta::servico() const { return u"serraos-onedrive@%1.service"_s.arg(m_id); }

bool Conta::logado() const
{
    const QString cfg = QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation);
    QFile f(cfg + u"/serraos-onedrive/"_s + m_id + u"/refresh_token"_s);
    return f.exists() && f.size() > 0;
}

// o cliente regrava o login a cada renovação aceita: um login mais novo que o erro já o resolveu
bool Conta::loginMaisNovoQue(const QDateTime &t) const
{
    const QString cfg = QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation);
    const QFileInfo f(cfg + u"/serraos-onedrive/"_s + m_id + u"/refresh_token"_s);
    return t.isValid() && f.exists() && f.lastModified() > t.addSecs(1);
}

void Conta::definir(const QString &estado, const QString &detalhe)
{
    if (estado == m_estado && detalhe == m_detalhe)
        return;
    m_estado = estado;
    m_detalhe = detalhe;
    Q_EMIT mudou();
}

void Conta::atualizar()
{
    if (m_entrada)
        return;  // login em andamento: o estado é "entrando"
    if (!logado()) {
        definir(u"semlogin"_s, QString());
        return;
    }
    if (m_consulta)
        return;
    // o que o systemd sabe do serviço (só leitura)
    auto *p = new QProcess(this);
    m_consulta = p;
    connect(p, &QProcess::finished, this, [this, p](int) {
        p->deleteLater();
        if (m_pausando)
            return;
        QHash<QString, QString> v;
        const QStringList linhas = QString::fromUtf8(p->readAllStandardOutput()).split(u'\n', Qt::SkipEmptyParts);
        for (const QString &l : linhas)
            v.insert(l.section(u'=', 0, 0), l.section(u'=', 1));
        const QString ativo = v.value(u"ActiveState"_s), sub = v.value(u"SubState"_s), res = v.value(u"Result"_s);
        // Pausado só com a pausa confirmada; falha só quando o systemd registra uma; o resto
        // sem serviço em execução é "parado".
        Situacao sit = Situacao::Desconhecida;
        if (ativo == "active"_L1 || ativo == "reloading"_L1) sit = Situacao::Ativo;
        else if (ativo == "failed"_L1 && pausaConfirmada()) sit = Situacao::Pausado;  // parou a pedido
        else if (ativo == "failed"_L1 || (sub == "auto-restart"_L1 && res != "success"_L1)) sit = Situacao::Falhou;
        else if (ativo == "activating"_L1) sit = Situacao::Iniciando;
        else if (ativo == "deactivating"_L1) return;  // está encerrando: espera a próxima leitura
        else if (ativo == "inactive"_L1) sit = pausaConfirmada() ? Situacao::Pausado : Situacao::Parado;
        if (sit == Situacao::Ativo && pausaConfirmada())
            guardarPausa(false);  // retomado por fora do painel
        const bool rodando = sit == Situacao::Ativo || sit == Situacao::Iniciando || sub == "auto-restart"_L1;
        if (rodando != m_rodando) {
            m_rodando = rodando;
            Q_EMIT mudou();
        }
        lerDiario(sit, sub == "auto-restart"_L1);
    });
    connect(p, &QProcess::errorOccurred, this, [this, p](QProcess::ProcessError e) {
        if (e == QProcess::FailedToStart) {
            p->deleteLater();
            definir(u"desconhecido"_s, u"Não foi possível consultar o serviço."_s);
        }
    });
    p->start(u"systemctl"_s, {u"--user"_s, u"show"_s, servico(), u"-p"_s, u"ActiveState,SubState,Result"_s});
}

bool Conta::pausaConfirmada() const
{
    return KConfigGroup(KSharedConfig::openConfig(u"serraos-onedrive-painelrc"_s), m_id).readEntry("Pausada", false);
}

void Conta::guardarPausa(bool pausada)
{
    KConfigGroup g(KSharedConfig::openConfig(u"serraos-onedrive-painelrc"_s), m_id);
    if (pausada) g.writeEntry("Pausada", true);
    else g.deleteEntry("Pausada");
    g.sync();
}

// lê as últimas linhas do registro do cliente e resume o estado
void Conta::lerDiario(Situacao sit, bool tentando)
{
    const int lidas = m_primeira ? LinhasNaPrimeira : Linhas;
    m_primeira = false;
    auto *p = new QProcess(this);
    m_consulta = p;
    connect(p, &QProcess::finished, this, [this, p, sit, tentando, lidas](int) {
        p->deleteLater();
        if (m_pausando)
            return;
        QStringList linhas = QString::fromUtf8(p->readAllStandardOutput()).split(u'\n', Qt::SkipEmptyParts);
        // cada linha: "2026-12-15T16:20:01-03:00 host onedrive[123]: mensagem"
        auto mensagem = [](const QString &l) { const qsizetype i = l.indexOf(u"]: "_s); return i < 0 ? l : l.mid(i + 3); };
        auto quando = [](const QString &l) { return QDateTime::fromString(l.section(u' ', 0, 0), Qt::ISODate); };
        // o registro guarda também o que veio antes do último login feito aqui, talvez de outra conta
        const QDateTime desde = KConfigGroup(KSharedConfig::openConfig(u"serraos-onedrive-painelrc"_s), m_id).readEntry("Desde", QDateTime());
        if (desde.isValid()) linhas.removeIf([&](const QString &l) { const QDateTime t = quando(l); return t.isValid() && t < desde; });
        QStringList mensagens;
        for (const QString &l : std::as_const(linhas)) mensagens << mensagem(l);
        qsizetype inicio = -1, fim = -1, caiu = -1, voltou = -1, erro = -1, arquivo = -1, desistiu = -1, inicioDoFim = -1;
        bool completa = false;   // a última sincronização terminou sem faltar nada
        QString textoErro, tecnicoErro;
        QList<Diagnostico> erros;   // os que o próprio cliente escreveu
        for (qsizetype i = 0; i < linhas.size(); ++i) {
            const QString &m = mensagens[i];
            if (m.startsWith(u"Starting a sync with Microsoft OneDrive"_s)) inicio = i;
            else if (m.startsWith(u"Sync with Microsoft OneDrive is complete"_s)) { fim = i; inicioDoFim = inicio; completa = true; }
            else if (m.startsWith(u"Sync with Microsoft OneDrive has completed, however"_s)) {
                fim = i;
                inicioDoFim = inicio;
                completa = false;
                erro = i + 1;  // terminou, mas o próprio cliente diz que faltaram itens
                textoErro = u"A última sincronização terminou, mas alguns itens não foram sincronizados."_s;
            }
            else if (m.contains(u"connectivity to Microsoft OneDrive service has been interrupted"_s)
                     || m.startsWith(u"Cannot connect to the Microsoft OneDrive Service"_s)
                     || m.startsWith(u"Unable to reach the Microsoft OneDrive API"_s)) caiu = i;
            else if (m.contains(u"connectivity to Microsoft OneDrive service has been restored"_s)) voltou = i;
            if (m.startsWith(u"ERROR"_s) || m.endsWith(u"failed!"_s)
                || m.contains(u"due to insufficient free space available on Microsoft OneDrive"_s) || m.startsWith(u"Insufficient local disk space"_s)) {
                const Diagnostico d = diagnosticar(mensagens, i);
                erros << d;
                if (d.tipo == Diagnostico::Desistiu) desistiu = i;
            } else if (m.contains(u".service: Failed with result"_s)) {
                // o systemd registra a falha aqui; fica guardada mesmo que alguém pare o serviço depois
                erro = i;
                textoErro = u"O serviço de sincronização encerrou com uma falha."_s;
            }
            if (m.startsWith(u"Downloading"_s) || m.startsWith(u"Uploading"_s)) arquivo = i;
        }
        // aviso: erro depois da última sincronização completa. Entre os que o cliente escreveu vale o
        // mais grave (e, igual, o mais recente); a queda de conexão reconhecida não vira aviso, porque
        // o estado já a mostra. Dúvida nunca é escondida: vira o aviso geral, com os detalhes.
        Diagnostico pior;
        for (const Diagnostico &d : std::as_const(erros)) {
            // uma sincronização que terminou com itens faltando não resolve a causa registrada nela mesma
            const bool causaConhecida = d.tipo == Diagnostico::Permissao || (exigeAcao(d.tipo) && d.tipo != Diagnostico::Desistiu);
            if (d.linha <= (causaConhecida && !completa ? inicioDoFim : fim)) continue;
            if (d.tipo == Diagnostico::Sessao && loginMaisNovoQue(quando(linhas[d.linha]))) continue;
            if (d.tipo == Diagnostico::Desistiu && voltou > d.linha) continue;
            if (d.tipo >= pior.tipo) pior = d;
        }
        // as novas tentativas sem rede podem empurrar a falha para fora das linhas lidas: ela continua
        // valendo até uma sincronização terminar (ou, no login, até ele ser renovado)
        if (exigeAcao(pior.tipo)) m_vigente = pior;
        else if (fim >= 0 || linhas.size() < lidas || m_vigente.tipo == Diagnostico::Desistiu || m_vigente.tipo == Diagnostico::Sessao) m_vigente = Diagnostico();
        else if (exigeAcao(m_vigente.tipo)) pior = m_vigente;
        QString novoAviso = (erro > fim) ? textoErro : QString();
        if (pior.tipo > Diagnostico::SemRede) {
            novoAviso = textoDoDiagnostico(pior.tipo);
            tecnicoErro = pior.tecnico;
        }
        if (novoAviso.isEmpty() && sit == Situacao::Falhou)
            novoAviso = u"O serviço de sincronização encerrou com uma falha."_s;
        if (novoAviso != m_aviso || tecnicoErro != m_avisoTecnico) {
            m_aviso = novoAviso;
            m_avisoTecnico = tecnicoErro;
            if (!m_aviso.isEmpty() && !m_avisouErro) {
                m_avisouErro = true;
                Q_EMIT avisar(u"OneDrive — "_s + m_nome, u"Houve um problema na sincronização. Abra o painel para ver."_s);
            }
            if (m_aviso.isEmpty())
                m_avisouErro = false;
            Q_EMIT mudou();
        }
        // sem o serviço em execução, o diário só serve para guardar o último diagnóstico
        if (sit == Situacao::Pausado) {
            definir(u"pausado"_s, u"A sincronização está pausada."_s);
        } else if (sit == Situacao::Falhou) {
            definir(u"erro"_s, tentando ? u"O serviço caiu e está tentando voltar sozinho."_s : u"O serviço parou com uma falha."_s);
        } else if (sit == Situacao::Parado && !m_aviso.isEmpty()) {
            definir(u"erro"_s, u"Serviço parado depois de um problema."_s);
        } else if (sit == Situacao::Parado) {
            definir(u"parado"_s, u"A sincronização não está em execução."_s);
        } else if (sit == Situacao::Desconhecida) {
            definir(u"desconhecido"_s, u"Não foi possível consultar o serviço."_s);
        } else if (sit == Situacao::Iniciando) {
            definir(u"iniciando"_s, u"Preparando a sincronização…"_s);
        } else if (pior.tipo == Diagnostico::Sessao) {
            // com ou sem rede, sem um novo login nada volta
            definir(u"erro"_s, u"É preciso entrar novamente."_s);
        } else if (desistiu > voltou && desistiu > fim) {
            definir(u"erro"_s, u"As tentativas de reconexão terminaram."_s);
        } else if (exigeAcao(pior.tipo)) {
            // a falta de espaço vale mais que a falta de rede e fica até uma sincronização terminar
            definir(u"erro"_s, caiu > voltou && caiu > fim ? u"Sem conexão com a internet no momento."_s : QString());
        } else if (caiu > voltou && caiu > fim) {
            // a nova tentativa só é prometida com o cliente em execução e sem ter desistido
            definir(u"semconexao"_s, u"O OneDrive tentará se reconectar automaticamente."_s);
        } else if (inicio > fim) {
            QString d = u"Procurando mudanças…"_s;
            if (arquivo > inicio) {
                QString m = mensagem(linhas[arquivo]);
                m.remove(QRegularExpression(u"\\s*\\.\\.\\..*$"_s));
                m.replace(u"Downloading file: "_s, u"Baixando "_s).replace(u"Downloading: "_s, u"Baixando "_s);
                m.replace(u"Uploading new file: "_s, u"Enviando "_s).replace(u"Uploading modified file: "_s, u"Enviando "_s);
                m.replace(u"Uploading: "_s, u"Enviando "_s);
                d = m;
            }
            definir(u"sincronizando"_s, d);
        } else if (fim >= 0) {
            const QDateTime t = quando(linhas[fim]);
            definir(u"emdia"_s, t.isValid() ? u"Conferido às %1"_s.arg(QLocale().toString(t.time(), u"HH:mm"_s))
                                            : QString());
        } else {
            definir(u"iniciando"_s, u"Preparando a sincronização…"_s);
        }
    });
    p->start(u"journalctl"_s, {u"--user"_s, u"-u"_s, servico(), u"-n"_s, QString::number(lidas), u"-o"_s, u"short-iso"_s,
                               u"--no-pager"_s, u"-q"_s});
}

void Conta::atualizarTamanho()
{
    if (!QDir(caminho()).exists())
        return;
    auto *p = new QProcess(this);
    connect(p, &QProcess::finished, this, [this, p](int) {
        p->deleteLater();
        const qint64 bytes = QString::fromUtf8(p->readAllStandardOutput()).section(u'\t', 0, 0).toLongLong();
        const QString t = QLocale().formattedDataSize(bytes, 1, QLocale::DataSizeTraditionalFormat);
        if (t != m_tamanho) {
            m_tamanho = t;
            Q_EMIT mudou();
        }
    });
    p->start(u"du"_s, {u"-sb"_s, caminho()});
}

void Conta::abrirPasta()
{
    QDir().mkpath(caminho());
    QDesktopServices::openUrl(QUrl::fromLocalFile(caminho()));
}

void Conta::pausar()
{
    if (m_pausando)
        return;
    m_pausando = true;
    definir(m_estado, u"Pausando…"_s);
    auto *p = new QProcess(this);
    // só diz "Pausado" depois de o systemd confirmar que parou
    auto concluir = [this, p](bool ok) {
        p->deleteLater();
        m_pausando = false;
        if (ok) {
            guardarPausa(true);
            m_rodando = false;
            definir(u"pausado"_s, u"A sincronização está pausada."_s);
            Q_EMIT mudou();
        } else {
            Q_EMIT avisar(u"OneDrive — "_s + m_nome, u"Não foi possível pausar a sincronização."_s);
            atualizar();
        }
    };
    connect(p, &QProcess::finished, this, [concluir](int codigo, QProcess::ExitStatus s) { concluir(s == QProcess::NormalExit && codigo == 0); });
    connect(p, &QProcess::errorOccurred, this, [concluir](QProcess::ProcessError e) { if (e == QProcess::FailedToStart) concluir(false); });
    p->start(u"systemctl"_s, {u"--user"_s, u"disable"_s, u"--now"_s, servico()});
}

void Conta::retomar()
{
    guardarPausa(false);
    QProcess::startDetached(u"systemctl"_s, {u"--user"_s, u"enable"_s, u"--now"_s, servico()});
    definir(u"iniciando"_s, u"Retomando…"_s);
}

void Conta::entrar()
{
    if (m_entrada)
        return;
    auto *p = new QProcess(this);
    m_entrada = p;
    m_inicioEntrada = QDateTime::currentDateTime();
    p->setProcessChannelMode(QProcess::MergedChannels);
    connect(p, &QProcess::finished, this, [this, p](int codigo, QProcess::ExitStatus status) {
        p->deleteLater();
        m_entrada = nullptr;
        const QString saida = QString::fromUtf8(p->readAll());
        if (status == QProcess::NormalExit && codigo == 0 && logado()) {
            guardarPausa(false);
            KConfigGroup g(KSharedConfig::openConfig(u"serraos-onedrive-painelrc"_s), m_id);
            g.writeEntry("Desde", m_inicioEntrada);
            g.sync();
            m_vigente = Diagnostico();
            Q_EMIT avisar(u"OneDrive — "_s + m_nome, u"Conta conectada. Sincronizando em ~/"_s + m_pasta + u'.');
            definir(u"iniciando"_s, u"Preparando a sincronização…"_s);
        } else {
            definir(u"semlogin"_s, u"O login não foi concluído. Pode tentar de novo."_s);
        }
    });
    definir(u"entrando"_s, u"Faça o login na janela do navegador que abriu…"_s);
    p->start(u"serraos-onedrive"_s, {u"entrar"_s, m_id});
    p->closeWriteChannel();
    // sem resposta em 10 min: desiste
    QTimer::singleShot(10 * 60 * 1000, this, [this] { cancelarEntrada(); });
}

void Conta::cancelarEntrada()
{
    if (m_entrada) {
        m_entrada->terminate();
        if (!m_entrada->waitForFinished(3000))
            m_entrada->kill();
    }
}

void Conta::sair()
{
    auto *p = new QProcess(this);
    connect(p, &QProcess::finished, this, [this, p](int) {
        p->deleteLater();
        guardarPausa(false);
        definir(u"semlogin"_s, u"Conta desconectada. Os arquivos continuam no PC."_s);
    });
    p->start(u"serraos-onedrive"_s, {u"sair"_s, m_id});
}
