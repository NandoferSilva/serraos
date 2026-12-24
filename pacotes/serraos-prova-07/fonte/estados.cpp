#include "estados.h"

#include <BluezQt/Adapter>
#include <BluezQt/Battery>
#include <BluezQt/Device>
#include <BluezQt/InitManagerJob>
#include <BluezQt/Manager>

#include <NetworkManagerQt/AccessPoint>
#include <NetworkManagerQt/ActiveConnection>
#include <NetworkManagerQt/Manager>

#include <PulseAudioQt/Context>
#include <PulseAudioQt/Server>
#include <PulseAudioQt/Sink>

#include <KConfigGroup>

#include <QDBusConnection>
#include <QDBusConnectionInterface>
#include <QDBusMessage>
#include <QDBusPendingReply>
#include <QDBusServiceWatcher>
#include <QDebug>

using namespace Qt::StringLiterals;

namespace
{
const QString s_props = u"org.freedesktop.DBus.Properties"_s;
const QString s_brilho = u"org.kde.ScreenBrightness"_s;
const QString s_brilhoObjeto = u"/org/kde/ScreenBrightness"_s;
const QString s_notif = u"org.freedesktop.Notifications"_s;
const QString s_notifObjeto = u"/org/freedesktop/Notifications"_s;

QDBusMessage obter(const QString &servico, const QString &objeto, const QString &interface, const QString &propriedade)
{
    auto m = QDBusMessage::createMethodCall(servico, objeto, s_props, u"Get"_s);
    m << interface << propriedade;
    m.setAutoStartService(false); // ler não pode ligar um serviço
    return m;
}
}

Estados::Estados(QObject *parent)
    : QObject(parent)
{
    m_pref = KSharedConfig::openConfig(u"serraos-prova-07rc"_s, KConfig::SimpleConfig);
    m_vigia = KConfigWatcher::create(m_pref);
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this] {
        m_pref->reparseConfiguration();
        lerCenario();
    });
    lerCenario();
    iniciarRede();
    iniciarBluetooth();
    iniciarNotificacoes();
    iniciarBrilho();
    iniciarVolume();
}

Estados::~Estados() = default;

void Estados::publicar(const Dados &novos, const char *origem)
{
    if (novos == m_real) {
        return;
    }
    m_real = novos;
    qInfo().noquote() << "serraos-controle: sinal de" << origem << "·" << resumo();
    Q_EMIT mudou();
}

QString Estados::resumo() const
{
    // sem nomes de redes nem de aparelhos
    return u"rede %1 · bluetooth %2 (%3) · notificações %4 · não perturbe %5 · brilho %6 · volume %7%8"_s.arg(m_real.rede, m_real.bt)
        .arg(m_real.btConectados)
        .arg(m_real.notif ? u"sim"_s : u"não"_s, m_real.quieto ? u"sim"_s : u"não"_s)
        .arg(m_real.brilho)
        .arg(m_real.volume)
        .arg(m_real.mudo ? u" mudo"_s : QString());
}

// ---------------------------------------------------------------- rede
void Estados::iniciarRede()
{
    auto *n = NetworkManager::notifier();
    connect(n, &NetworkManager::Notifier::primaryConnectionChanged, this, &Estados::lerRede);
    connect(n, &NetworkManager::Notifier::activeConnectionsChanged, this, &Estados::lerRede);
    connect(n, &NetworkManager::Notifier::statusChanged, this, &Estados::lerRede);
    connect(n, &NetworkManager::Notifier::serviceAppeared, this, &Estados::lerRede);
    connect(n, &NetworkManager::Notifier::serviceDisappeared, this, [this] {
        Dados x = m_real;
        x.rede = u"indisponivel"_s;
        x.redeNome.clear();
        x.ethernet = false;
        publicar(x, "NetworkManager");
    });
    lerRede();
}

void Estados::lerRede()
{
    Dados x = m_real;
    x.redeNome.clear();
    x.ethernet = false;
    const auto ligacoes = NetworkManager::activeConnections();
    for (const auto &c : ligacoes) {
        connect(c.data(), &NetworkManager::ActiveConnection::stateChanged, this, &Estados::lerRede, Qt::UniqueConnection);
        if (c->state() != NetworkManager::ActiveConnection::Activated) {
            continue;
        }
        if (c->type() == NetworkManager::ConnectionSettings::Wired) {
            x.ethernet = true;
        } else if (c->type() == NetworkManager::ConnectionSettings::Wireless) {
            const QString ponto = c->specificObject();
            x.redeNome = ponto.startsWith(u'/') && ponto.size() > 1 ? NetworkManager::AccessPoint(ponto).ssid() : QString();
            if (x.redeNome.isEmpty()) {
                x.redeNome = c->id();
            }
        }
    }
    const auto principal = NetworkManager::primaryConnection();
    const auto estado = NetworkManager::status();
    if (principal && principal->state() == NetworkManager::ActiveConnection::Activated) {
        x.rede = principal->type() == NetworkManager::ConnectionSettings::Wired ? u"ethernet"_s
            : principal->type() == NetworkManager::ConnectionSettings::Wireless ? u"wifi"_s
                                                                                : u"outra"_s;
    } else if (!QDBusConnection::systemBus().interface()->isServiceRegistered(u"org.freedesktop.NetworkManager"_s)) {
        x.rede = u"indisponivel"_s;
    } else if (estado == NetworkManager::Unknown || estado == NetworkManager::Connecting) {
        x.rede = u"carregando"_s;
    } else {
        x.rede = u"sem"_s;
    }
    publicar(x, "NetworkManager");
}

// ---------------------------------------------------------------- Bluetooth
void Estados::iniciarBluetooth()
{
    m_bt = new BluezQt::Manager(this);
    connect(m_bt, &BluezQt::Manager::operationalChanged, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::bluetoothOperationalChanged, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::bluetoothBlockedChanged, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::adapterAdded, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::adapterRemoved, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::adapterChanged, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::deviceAdded, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::deviceRemoved, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::deviceChanged, this, &Estados::lerBluetooth);
    auto *inicio = m_bt->init();
    connect(inicio, &BluezQt::InitManagerJob::result, this, [this] {
        m_btPronto = true;
        lerBluetooth();
    });
    inicio->start();
}

void Estados::lerBluetooth()
{
    if (!m_btPronto) {
        return;
    }
    Dados x = m_real;
    x.btConectados = 0;
    x.btAparelhos.clear();
    if (!m_bt->isOperational() || m_bt->adapters().isEmpty()) {
        x.bt = u"ausente"_s;
    } else if (!m_bt->isBluetoothOperational()) {
        x.bt = u"desligado"_s;
    } else {
        x.bt = u"ligado"_s;
        const auto aparelhos = m_bt->devices();
        for (const auto &a : aparelhos) {
            if (!a->isPaired() && !a->isConnected()) {
                continue;
            }
            x.btConectados += a->isConnected() ? 1 : 0;
            const auto bateria = a->battery();
            x.btAparelhos.append(QVariantMap{{u"nome"_s, a->friendlyName()},
                                             {u"conectado"_s, a->isConnected()},
                                             {u"bateria"_s, a->isConnected() && bateria ? bateria->percentage() : -1}});
        }
    }
    publicar(x, "BlueZ");
}

// ---------------------------------------------------------------- notificações
void Estados::iniciarNotificacoes()
{
    auto c = QDBusConnection::sessionBus();
    auto *v = new QDBusServiceWatcher(s_notif, c, QDBusServiceWatcher::WatchForOwnerChange, this);
    connect(v, &QDBusServiceWatcher::serviceRegistered, this, &Estados::lerNotificacoes);
    connect(v, &QDBusServiceWatcher::serviceUnregistered, this, [this] {
        Dados x = m_real;
        x.notif = x.quieto = false;
        publicar(x, "notificações");
    });
    c.connect(s_notif, s_notifObjeto, s_props, u"PropertiesChanged"_s, this, SLOT(notificacoesMudaram(QString, QVariantMap, QStringList)));
    lerNotificacoes();
}

void Estados::lerNotificacoes()
{
    auto *w = new QDBusPendingCallWatcher(QDBusConnection::sessionBus().asyncCall(obter(s_notif, s_notifObjeto, s_notif, u"Inhibited"_s)), this);
    connect(w, &QDBusPendingCallWatcher::finished, this, [this](QDBusPendingCallWatcher *w) {
        w->deleteLater();
        const QDBusPendingReply<QDBusVariant> r = *w;
        Dados x = m_real;
        x.notif = !r.isError();
        x.quieto = !r.isError() && r.value().variant().toBool();
        publicar(x, "notificações");
    });
}

void Estados::notificacoesMudaram(const QString &interface, const QVariantMap &novos, const QStringList &)
{
    if (interface != s_notif || !novos.contains(u"Inhibited"_s)) {
        return;
    }
    Dados x = m_real;
    x.notif = true;
    x.quieto = novos.value(u"Inhibited"_s).toBool();
    publicar(x, "notificações");
}

// ---------------------------------------------------------------- brilho
void Estados::iniciarBrilho()
{
    auto c = QDBusConnection::sessionBus();
    auto *v = new QDBusServiceWatcher(s_brilho, c, QDBusServiceWatcher::WatchForOwnerChange, this);
    connect(v, &QDBusServiceWatcher::serviceRegistered, this, &Estados::lerTelas);
    connect(v, &QDBusServiceWatcher::serviceUnregistered, this, [this] {
        m_telas.clear();
        publicarBrilho();
    });
    c.connect(s_brilho, s_brilhoObjeto, s_brilho, u"BrightnessChanged"_s, this, SLOT(brilhoMudou(QString, int, QString, QString)));
    c.connect(s_brilho, s_brilhoObjeto, s_brilho, u"BrightnessRangeChanged"_s, this, SLOT(faixaMudou(QString, int, int)));
    c.connect(s_brilho, s_brilhoObjeto, s_brilho, u"DisplayAdded"_s, this, SLOT(telaEntrou(QString)));
    c.connect(s_brilho, s_brilhoObjeto, s_brilho, u"DisplayRemoved"_s, this, SLOT(telaSaiu(QString)));
    lerTelas();
}

void Estados::lerTelas()
{
    auto *w = new QDBusPendingCallWatcher(QDBusConnection::sessionBus().asyncCall(obter(s_brilho, s_brilhoObjeto, s_brilho, u"DisplaysDBusNames"_s)), this);
    connect(w, &QDBusPendingCallWatcher::finished, this, [this](QDBusPendingCallWatcher *w) {
        w->deleteLater();
        const QDBusPendingReply<QDBusVariant> r = *w;
        if (r.isError()) {
            return;
        }
        const QStringList telas = r.value().variant().toStringList();
        for (const QString &t : telas) {
            lerTela(t);
        }
    });
}

void Estados::lerTela(const QString &tela)
{
    auto m = QDBusMessage::createMethodCall(s_brilho, s_brilhoObjeto + u'/' + tela, s_props, u"GetAll"_s);
    m << s_brilho + u".Display"_s;
    m.setAutoStartService(false);
    auto *w = new QDBusPendingCallWatcher(QDBusConnection::sessionBus().asyncCall(m), this);
    connect(w, &QDBusPendingCallWatcher::finished, this, [this, tela](QDBusPendingCallWatcher *w) {
        w->deleteLater();
        const QDBusPendingReply<QVariantMap> r = *w;
        if (r.isError()) {
            return;
        }
        const QVariantMap p = r.value();
        m_telas[tela] = Tela{p.value(u"Label"_s).toString(), p.value(u"Brightness"_s).toInt(), p.value(u"MaxBrightness"_s).toInt()};
        publicarBrilho();
    });
}

void Estados::brilhoMudou(const QString &tela, int valor, const QString &, const QString &)
{
    if (m_telas.contains(tela)) {
        m_telas[tela].valor = valor;
        publicarBrilho();
    }
}

void Estados::faixaMudou(const QString &tela, int maximo, int valor)
{
    if (m_telas.contains(tela)) {
        m_telas[tela].maximo = maximo;
        m_telas[tela].valor = valor;
        publicarBrilho();
    }
}

void Estados::telaEntrou(const QString &tela)
{
    lerTela(tela);
}

void Estados::telaSaiu(const QString &tela)
{
    m_telas.remove(tela);
    publicarBrilho();
}

void Estados::usarTela(const QString &modelo)
{
    m_modelo = modelo;
    publicarBrilho();
}

void Estados::publicarBrilho()
{
    Dados x = m_real;
    x.brilho = -1;
    const Tela *t = nullptr;
    for (const Tela &c : std::as_const(m_telas)) {
        if (c.maximo > 0 && (!t || (!m_modelo.isEmpty() && c.nome.contains(m_modelo) && !t->nome.contains(m_modelo)))) {
            t = &c;
        }
    }
    if (t) {
        x.brilho = qRound(100.0 * t->valor / t->maximo);
    }
    publicar(x, "brilho");
}

// ---------------------------------------------------------------- volume
void Estados::iniciarVolume()
{
    auto *servidor = PulseAudioQt::Context::instance()->server();
    connect(servidor, &PulseAudioQt::Server::defaultSinkChanged, this, &Estados::trocarSaida);
    trocarSaida(servidor->defaultSink());
}

void Estados::trocarSaida(PulseAudioQt::Sink *saida)
{
    if (m_saida) {
        disconnect(m_saida, nullptr, this, nullptr);
    }
    m_saida = saida;
    if (saida) {
        connect(saida, &PulseAudioQt::VolumeObject::volumeChanged, this, &Estados::lerVolume);
        connect(saida, &PulseAudioQt::VolumeObject::mutedChanged, this, &Estados::lerVolume);
        connect(saida, &QObject::destroyed, this, [this] {
            m_saida.clear();
            lerVolume();
        });
    }
    lerVolume();
}

void Estados::lerVolume()
{
    Dados x = m_real;
    // "auto_null" é a saída de faz de conta do PipeWire quando não há nenhuma
    if (m_saida && m_saida->name() != u"auto_null"_s) {
        x.volume = qRound(100.0 * m_saida->volume() / PulseAudioQt::normalVolume());
        x.mudo = m_saida->isMuted();
    } else {
        x.volume = -1;
        x.mudo = false;
    }
    publicar(x, "volume");
}

// ---------------------------------------------------------------- dados de teste (os cenários da prévia)
void Estados::lerCenario()
{
    const QString c = KConfigGroup(m_pref, u"Prova"_s).readEntry("Cenario", QString());
    Dados t;
    t.rede = u"ethernet"_s;
    t.ethernet = true;
    t.bt = u"ligado"_s;
    t.btConectados = 1;
    t.btAparelhos = {QVariantMap{{u"nome"_s, u"Dispositivo pareado"_s}, {u"conectado"_s, true}, {u"bateria"_s, -1}}};
    t.notif = true;
    t.brilho = 75;
    t.volume = 40;
    const auto semBluetooth = [&t] {
        t.bt = u"ausente"_s;
        t.btConectados = 0;
        t.btAparelhos.clear();
    };
    const auto semRede = [&t] {
        t.rede = u"sem"_s;
        t.ethernet = false;
    };
    bool existe = true;
    if (c == u"wifi"_s) {
        t.rede = u"wifi"_s;
        t.ethernet = false;
        t.redeNome = u"Serra · 5 GHz"_s;
    } else if (c == u"sem-rede"_s) {
        semRede();
    } else if (c == u"sem-bluetooth"_s) {
        semBluetooth();
    } else if (c == u"sem-brilho"_s) {
        t.brilho = -1;
    } else if (c == u"sem-som"_s) {
        t.volume = -1;
    } else if (c == u"minimo"_s) {
        semBluetooth();
        semRede();
        t.brilho = t.volume = -1;
    } else if (c == u"volume-125"_s) {
        t.volume = 125;
    } else if (c == u"nao-perturbe"_s) {
        t.quieto = true;
    } else if (c == u"sem-notificacoes"_s) {
        t.notif = false;
    } else if (c == u"impedido"_s) {
        t.impedimento = u"Impedido por uma atualização"_s;
    } else if (c != u"pc"_s) {
        existe = false;
    }
    m_teste = t;
    m_cenario = existe ? c : QString();
    qInfo().noquote() << "serraos-controle:" << (existe ? u"DADOS DE TESTE · cenário "_s + c : u"leitura real"_s);
    Q_EMIT mudou();
}

#include "moc_estados.cpp"
