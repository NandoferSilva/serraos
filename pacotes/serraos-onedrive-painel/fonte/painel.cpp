// SerraOS — Painel do OneDrive
#include "painel.h"

#include <KConfigGroup>
#include <QAction>
#include <QIcon>
#include <QMenu>
#include <QSystemTrayIcon>

using namespace Qt::Literals::StringLiterals;

Painel::Painel(QObject *parent) : QObject(parent)
{
    m_contas = {
        new Conta(u"pessoal"_s, u"Pessoal"_s, u"OneDrive - Pessoal"_s, u"serraos-onedrive"_s, this),
    };
    for (Conta *c : m_contas) {
        connect(c, &Conta::mudou, this, [this] { Q_EMIT mudou(); atualizarBandeja(); });
        connect(c, &Conta::avisar, this, [this](const QString &t, const QString &x) {
            if (m_bandeja) m_bandeja->showMessage(t, x, QIcon::fromTheme(u"serraos-onedrive"_s), 6000);
        });
        c->atualizar();
        c->atualizarTamanho();
    }
    // aparência da nuvem: aviso do KConfig, sem consulta periódica. Sem a chave, ícones de sempre.
    m_topo = KSharedConfig::openConfig(u"serraos-topo-livrerc"_s, KConfig::SimpleConfig);
    m_vigiaTopo = KConfigWatcher::create(m_topo);
    auto lerNuvem = [this] {
        m_topo->reparseConfiguration();
        m_nuvemSerra = KConfigGroup(m_topo, u"OneDrive"_s).readEntry("NuvemSerra", false);
        atualizarBandeja();
    };
    connect(m_vigiaTopo.data(), &KConfigWatcher::configChanged, this, lerNuvem);
    lerNuvem();
    m_relogio.setInterval(3000);
    connect(&m_relogio, &QTimer::timeout, this, [this] { for (Conta *c : m_contas) c->atualizar(); });
    m_relogio.start();
    m_relogioTamanho.setInterval(30000);
    connect(&m_relogioTamanho, &QTimer::timeout, this, [this] { for (Conta *c : m_contas) c->atualizarTamanho(); });
    m_relogioTamanho.start();
}

QList<QObject *> Painel::contas() const
{
    QList<QObject *> l;
    for (Conta *c : m_contas) l << c;
    return l;
}

// o pior estado entre as contas conectadas manda no ícone da bandeja
QString Painel::estadoGeral() const
{
    static const QStringList ordem = {u"erro"_s, u"semconexao"_s, u"entrando"_s, u"sincronizando"_s,
                                      u"iniciando"_s, u"parado"_s, u"desconhecido"_s, u"pausado"_s, u"emdia"_s};
    int melhor = ordem.size();
    for (Conta *c : m_contas) {
        QString e = c->estado();
        if (e == "emdia"_L1 && !c->aviso().isEmpty()) e = u"erro"_s;
        const int i = ordem.indexOf(e);
        if (i >= 0 && i < melhor) melhor = i;
    }
    return melhor < ordem.size() ? ordem[melhor] : u"semlogin"_s;
}

QString Painel::resumo() const
{
    const QString e = estadoGeral();
    if (e == "emdia"_L1) return u"Tudo em dia"_s;
    if (e == "sincronizando"_L1 || e == "iniciando"_L1) return u"Sincronizando…"_s;
    if (e == "semconexao"_L1) return u"Sem conexão"_s;
    if (e == "pausado"_L1) return u"Pausado"_s;
    if (e == "parado"_L1) return u"Serviço parado"_s;
    if (e == "desconhecido"_L1) return u"Estado desconhecido"_s;
    if (e == "erro"_L1) return u"Precisa de atenção"_s;
    if (e == "entrando"_L1) return u"Aguardando login"_s;
    return u"Nenhuma conta conectada"_s;
}

void Painel::pausarTudo() { for (Conta *c : m_contas) if (c->estado() != "semlogin"_L1) c->pausar(); }
void Painel::retomarTudo() { for (Conta *c : m_contas) if (c->estado() != "semlogin"_L1 && c->estado() != "entrando"_L1 && !c->rodando()) c->retomar(); }

void Painel::criarBandeja()
{
    if (m_bandeja || !QSystemTrayIcon::isSystemTrayAvailable())
        return;
    m_bandeja = new QSystemTrayIcon(this);
    m_menu = new QMenu();
    m_menu->addAction(QIcon::fromTheme(u"serraos-onedrive"_s), u"Abrir o painel do OneDrive"_s, this, &Painel::mostrarJanela);
    m_menu->addSeparator();
    for (Conta *c : m_contas)
        m_menu->addAction(QIcon::fromTheme(c->property("icone").toString()), u"Abrir a pasta "_s + c->property("pasta").toString(),
                          c, &Conta::abrirPasta);
    m_menu->addSeparator();
    m_menu->addAction(QIcon::fromTheme(u"media-playback-pause"_s), u"Pausar tudo"_s, this, &Painel::pausarTudo);
    m_menu->addAction(QIcon::fromTheme(u"media-playback-start"_s), u"Retomar tudo"_s, this, &Painel::retomarTudo);
    m_menu->addSeparator();
    m_menu->addAction(QIcon::fromTheme(u"application-exit"_s), u"Fechar o painel (a sincronização continua)"_s, this, &Painel::sair);
    m_bandeja->setContextMenu(m_menu);
    connect(m_bandeja, &QSystemTrayIcon::activated, this, [this](QSystemTrayIcon::ActivationReason r) {
        if (r == QSystemTrayIcon::Trigger) Q_EMIT alternarJanela();
    });
    connect(m_bandeja, &QSystemTrayIcon::messageClicked, this, &Painel::mostrarJanela);
    atualizarBandeja();
    m_bandeja->show();
}

void Painel::atualizarBandeja()
{
    if (!m_bandeja) return;
    const QString e = estadoGeral();
    if (m_nuvemSerra) {
        // nuvem do SerraOS: publicada pelo nome, para a bandeja poder dar a cor da região.
        // Só "emdia" (o cliente registrou a sincronização completa, sem erro depois) ganha a
        // marca; carregando, parado, aguardando login ou sem conta é a nuvem vazia.
        QString nome = u"unknown"_s;
        if (e == "emdia"_L1) nome = u"synced"_s;
        else if (e == "sincronizando"_L1) nome = u"syncing"_s;
        else if (e == "pausado"_L1) nome = u"paused"_s;
        else if (e == "semconexao"_L1) nome = u"offline"_s;
        else if (e == "erro"_L1) nome = u"error"_s;
        const QIcon nuvem = QIcon::fromTheme(u"serra-onedrive-"_s + nome);
        if (!nuvem.isNull()) {
            m_bandeja->setIcon(nuvem);
            // a dica diz o mesmo que a nuvem: ao iniciar ainda não há sincronização confirmada
            m_bandeja->setToolTip(u"OneDrive — "_s + (e == "iniciando"_L1 ? u"Preparando a sincronização…"_s : resumo()));
            return;
        }
    }
    QString icone = u"emdia"_s;
    if (e == "sincronizando"_L1 || e == "iniciando"_L1 || e == "entrando"_L1) icone = u"sincronizando"_s;
    else if (e == "pausado"_L1 || e == "parado"_L1 || e == "desconhecido"_L1 || e == "semlogin"_L1) icone = u"pausado"_s;
    else if (e == "erro"_L1 || e == "semconexao"_L1) icone = u"erro"_s;
    m_bandeja->setIcon(QIcon(u":/icones/bandeja-%1.svg"_s.arg(icone)));
    m_bandeja->setToolTip(u"OneDrive — "_s + resumo());
}
