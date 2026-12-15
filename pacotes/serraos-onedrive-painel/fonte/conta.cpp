// SerraOS — Painel do OneDrive: uma conta
#include "conta.h"

#include <QDesktopServices>
#include <QDir>
#include <QFile>
#include <QLocale>
#include <QProcess>
#include <QRegularExpression>
#include <QStandardPaths>
#include <QTimer>
#include <QUrl>

using namespace Qt::Literals::StringLiterals;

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
    // ativo? (systemctl --user is-active)
    auto *p = new QProcess(this);
    m_consulta = p;
    connect(p, &QProcess::finished, this, [this, p](int) {
        p->deleteLater();
        const bool ativo = QString::fromUtf8(p->readAllStandardOutput()).trimmed() == "active"_L1;
        if (!ativo) {
            definir(u"pausado"_s, u"A sincronização está pausada."_s);
            return;
        }
        lerDiario(true);
    });
    p->start(u"systemctl"_s, {u"--user"_s, u"is-active"_s, servico()});
}

// lê as últimas linhas do registro do cliente e resume o estado
void Conta::lerDiario(bool)
{
    auto *p = new QProcess(this);
    m_consulta = p;
    connect(p, &QProcess::finished, this, [this, p](int) {
        p->deleteLater();
        const QStringList linhas = QString::fromUtf8(p->readAllStandardOutput()).split(u'\n', Qt::SkipEmptyParts);
        // cada linha: "2026-12-15T16:20:01-03:00 host onedrive[123]: mensagem"
        auto mensagem = [](const QString &l) { const qsizetype i = l.indexOf(u"]: "_s); return i < 0 ? l : l.mid(i + 3); };
        auto quando = [](const QString &l) { return QDateTime::fromString(l.section(u' ', 0, 0), Qt::ISODate); };
        qsizetype inicio = -1, fim = -1, caiu = -1, voltou = -1, erro = -1, arquivo = -1;
        for (qsizetype i = 0; i < linhas.size(); ++i) {
            const QString m = mensagem(linhas[i]);
            if (m.startsWith(u"Starting a sync with Microsoft OneDrive"_s)) inicio = i;
            else if (m.startsWith(u"Sync with Microsoft OneDrive is complete"_s)) fim = i;
            else if (m.contains(u"connectivity to Microsoft OneDrive service has been interrupted"_s)
                     || m.startsWith(u"Cannot connect to the Microsoft OneDrive Service"_s)
                     || m.startsWith(u"Unable to reach the Microsoft OneDrive API"_s)) caiu = i;
            else if (m.contains(u"connectivity to Microsoft OneDrive service has been restored"_s)) voltou = i;
            if (m.startsWith(u"ERROR"_s) || m.endsWith(u"failed!"_s)) erro = i;
            if (m.startsWith(u"Downloading"_s) || m.startsWith(u"Uploading"_s)) arquivo = i;
        }
        // aviso: erro depois da última sincronização completa
        const QString novoAviso = (erro > fim) ? mensagem(linhas[erro]) : QString();
        if (novoAviso != m_aviso) {
            m_aviso = novoAviso;
            if (!m_aviso.isEmpty() && !m_avisouErro) {
                m_avisouErro = true;
                Q_EMIT avisar(u"OneDrive — "_s + m_nome, u"Houve um problema na sincronização. Abra o painel para ver."_s);
            }
            if (m_aviso.isEmpty())
                m_avisouErro = false;
            Q_EMIT mudou();
        }
        if (caiu > voltou && caiu > fim) {
            definir(u"semconexao"_s, u"Sem conexão com o OneDrive; tentando de novo sozinho."_s);
        } else if (inicio > fim) {
            QString d = u"Sincronizando…"_s;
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
            definir(u"emdia"_s, t.isValid() ? u"Em dia · conferido às %1"_s.arg(QLocale().toString(t.time(), u"HH:mm"_s))
                                            : u"Em dia"_s);
        } else {
            definir(u"iniciando"_s, u"Preparando a sincronização…"_s);
        }
    });
    p->start(u"journalctl"_s, {u"--user"_s, u"-u"_s, servico(), u"-n"_s, u"200"_s, u"-o"_s, u"short-iso"_s,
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
    QProcess::startDetached(u"systemctl"_s, {u"--user"_s, u"disable"_s, u"--now"_s, servico()});
    definir(u"pausado"_s, u"A sincronização está pausada."_s);
}

void Conta::retomar()
{
    QProcess::startDetached(u"systemctl"_s, {u"--user"_s, u"enable"_s, u"--now"_s, servico()});
    definir(u"iniciando"_s, u"Retomando…"_s);
}

void Conta::entrar()
{
    if (m_entrada)
        return;
    auto *p = new QProcess(this);
    m_entrada = p;
    p->setProcessChannelMode(QProcess::MergedChannels);
    connect(p, &QProcess::finished, this, [this, p](int codigo, QProcess::ExitStatus status) {
        p->deleteLater();
        m_entrada = nullptr;
        const QString saida = QString::fromUtf8(p->readAll());
        if (status == QProcess::NormalExit && codigo == 0 && logado()) {
            Q_EMIT avisar(u"OneDrive — "_s + m_nome, u"Conta conectada. Sincronizando em ~/"_s + m_pasta + u'.');
            definir(u"iniciando"_s, u"Preparando a sincronização…"_s);
        } else if (saida.contains(u"administrator"_s, Qt::CaseInsensitive) || saida.contains(u"consent"_s, Qt::CaseInsensitive)) {
            definir(u"semlogin"_s, u"A empresa precisa aprovar o app antes (pedido à TI)."_s);
        } else {
            definir(u"semlogin"_s, u"O login não foi concluído. Pode tentar de novo."_s);
        }
    });
    definir(u"entrando"_s, u"Faça o login na janela anônima do navegador que abriu…"_s);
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
        definir(u"semlogin"_s, u"Conta desconectada. Os arquivos continuam no PC."_s);
    });
    p->start(u"serraos-onedrive"_s, {u"sair"_s, m_id});
}
