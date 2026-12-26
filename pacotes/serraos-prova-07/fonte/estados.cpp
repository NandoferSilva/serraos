#include "estados.h"

#include <BluezQt/Adapter>
#include <BluezQt/Battery>
#include <BluezQt/Device>
#include <BluezQt/InitManagerJob>
#include <BluezQt/Manager>
#include <BluezQt/PendingCall>

#include <NetworkManagerQt/AccessPoint>
#include <NetworkManagerQt/ActiveConnection>
#include <NetworkManagerQt/Manager>

#include <PulseAudioQt/Context>
#include <PulseAudioQt/Server>
#include <PulseAudioQt/Sink>

#include <KConfigGroup>

#include <QDateTime>
#include <QDBusArgument>
#include <QDBusConnection>
#include <QDBusConnectionInterface>
#include <QDBusMessage>
#include <QDBusPendingReply>
#include <QDBusServiceWatcher>
#include <QDebug>

#include <algorithm>

using namespace Qt::StringLiterals;

namespace
{
const QString s_props = u"org.freedesktop.DBus.Properties"_s;
const QString s_brilho = u"org.kde.ScreenBrightness"_s;
const QString s_brilhoObjeto = u"/org/kde/ScreenBrightness"_s;
const QString s_notif = u"org.freedesktop.Notifications"_s;
const QString s_logind = u"org.freedesktop.login1"_s;
const QString s_logindObjeto = u"/org/freedesktop/login1"_s;
const QString s_saida = u"org.kde.Shutdown"_s;
const QString s_contexto = u"serraos-controle:"_s;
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
        const QString medida = KConfigGroup(m_pref, u"Prova"_s).readEntry("Medir", QString());
        if (medida != m_medida) {
            m_medida = medida;
            Q_EMIT medirPedido();
            return;
        }
        lerCenario();
    });
    lerCenario();
    iniciarRede();
    iniciarBluetooth();
    iniciarNotificacoes();
    iniciarBrilho();
    iniciarVolume();
    iniciarEnergia();
    m_anotacao.setSingleShot(true);
    m_anotacao.setInterval(400);
    connect(&m_anotacao, &QTimer::timeout, this, [this] {
        qInfo().noquote() << "serraos-controle: ordem ·" << m_ordem << "·" << m_escritas << (m_escritas == 1 ? "pedido" : "pedidos");
        m_escritas = 0;
    });
}

void Estados::anotar(const QString &ordem)
{
    m_ordem = ordem;
    ++m_escritas;
    m_anotacao.start();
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
    connect(m_bt, &BluezQt::Manager::bluetoothBlockedChanged, this, &Estados::bloqueioBluetoothMudou);
    connect(m_bt, &BluezQt::Manager::adapterAdded, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::adapterRemoved, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::adapterChanged, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::deviceAdded, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::deviceRemoved, this, &Estados::lerBluetooth);
    connect(m_bt, &BluezQt::Manager::deviceChanged, this, &Estados::lerBluetooth);
    m_btEspera.setSingleShot(true);
    connect(&m_btEspera, &QTimer::timeout, this, [this] {
        encerrarPedidoBluetooth(u"sem confirmação"_s);
        lerBluetooth();
    });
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
    if (!m_bt->isOperational() || (m_bt->adapters().isEmpty() && !m_bt->isBluetoothBlocked())) {
        x.bt = u"ausente"_s;
    } else if (!m_bt->isBluetoothOperational()) {
        x.bt = u"desligado"_s;
        m_btAparelhos.clear();
    } else {
        x.bt = u"ligado"_s;
        auto aparelhos = m_bt->devices();
        // sempre na mesma ordem: conectar não muda a linha de lugar
        std::sort(aparelhos.begin(), aparelhos.end(), [](const auto &a, const auto &b) {
            const int c = QString::localeAwareCompare(a->friendlyName(), b->friendlyName());
            return c != 0 ? c < 0 : a->ubi() < b->ubi();
        });
        for (const auto &a : std::as_const(aparelhos)) {
            const PedidoAparelho p = m_btAparelhos.value(a->ubi());
            // chegou ao estado pedido, mesmo que por fora ou depois do limite: a falha não vale mais
            if ((p.tipo == u"falha-conectar"_s && a->isConnected()) || (p.tipo == u"falha-desconectar"_s && !a->isConnected())) {
                m_btAparelhos.remove(a->ubi());
            }
            if (!a->isPaired() && !a->isConnected()) {
                continue;
            }
            x.btConectados += a->isConnected() ? 1 : 0;
            const auto bateria = a->battery();
            x.btAparelhos.append(QVariantMap{{u"ubi"_s, a->ubi()},
                                             {u"nome"_s, a->friendlyName()},
                                             {u"conectado"_s, a->isConnected()},
                                             {u"bateria"_s, a->isConnected() && bateria ? bateria->percentage() : -1},
                                             {u"pedido"_s, m_btAparelhos.value(a->ubi()).tipo}});
        }
    }
    if ((m_btPedido == u"ligando"_s && x.bt == u"ligado"_s) || (m_btPedido == u"desligando"_s && x.bt == u"desligado"_s)) {
        encerrarPedidoBluetooth(QString());
    } else if (m_btPedido == u"falha"_s && x.bt != m_real.bt) {
        m_btPedido.clear();
    }
    x.btPedido = m_btPedido;
    publicar(x, "BlueZ");
}

// ---- o rádio, pelo mesmo caminho do miniaplicativo do Plasma: o bloqueio (rfkill) e os adaptadores
void Estados::pedirBluetooth(bool ligar)
{
    if (!m_cenario.isEmpty() || !m_btPronto || m_btPedido == u"ligando"_s || m_btPedido == u"desligando"_s
        || (d().bt != u"ligado"_s && d().bt != u"desligado"_s) || ligar == (d().bt == u"ligado"_s)) {
        return;
    }
    anotar(ligar ? u"bluetooth sim"_s : u"bluetooth não"_s);
    m_btPedido = ligar ? u"ligando"_s : u"desligando"_s;
    m_btInicio = QDateTime::currentMSecsSinceEpoch();
    m_btEspera.start(8000);
    m_bt->setBluetoothBlocked(!ligar);
    const auto adaptadores = m_bt->adapters();
    for (const auto &a : adaptadores) {
        a->setPowered(ligar);
    }
    lerBluetooth();
}

void Estados::bloqueioBluetoothMudou(bool bloqueado)
{
    // o adaptador recusa ligar enquanto o bloqueio não cai: repete quando o sistema avisa que caiu
    if (!bloqueado && m_btPedido == u"ligando"_s) {
        const auto adaptadores = m_bt->adapters();
        for (const auto &a : adaptadores) {
            if (!a->isPowered()) {
                a->setPowered(true);
            }
        }
    }
    lerBluetooth();
}

void Estados::encerrarPedidoBluetooth(const QString &erro)
{
    m_btEspera.stop();
    qInfo().noquote() << "serraos-controle: bluetooth ·" << m_btPedido << "·" << (erro.isEmpty() ? u"confirmado"_s : erro) << "em"
                      << QDateTime::currentMSecsSinceEpoch() - m_btInicio << "ms";
    m_btPedido = erro.isEmpty() ? QString() : u"falha"_s;
}

// ---- um aparelho já pareado. O resultado mostrado é o estado real; a resposta do BlueZ só encerra a
// espera, e um erro só conta se o aparelho não chegou ao estado pedido
void Estados::pedirAparelho(const QString &ubi, bool conectar)
{
    if (!m_cenario.isEmpty() || !m_btPronto) {
        return;
    }
    const auto a = m_bt->deviceForUbi(ubi);
    if (!a || a->isConnected() == conectar || m_btAparelhos.value(ubi).tipo.endsWith(u"ectando"_s)) {
        return;
    }
    anotar(conectar ? u"aparelho conectar"_s : u"aparelho desconectar"_s);
    const quint64 numero = ++m_btNumero;
    m_btAparelhos[ubi] = PedidoAparelho{conectar ? u"conectando"_s : u"desconectando"_s, numero, QDateTime::currentMSecsSinceEpoch()};
    auto *p = conectar ? a->connectToDevice() : a->disconnectFromDevice();
    connect(p, &BluezQt::PendingCall::finished, this, [this, ubi, numero](BluezQt::PendingCall *p) {
        if (p->error()) {
            aparelhoRespondeu(ubi, numero, u"erro %1"_s.arg(p->error()));
        } else {
            // a resposta pode chegar um instante antes do sinal com o novo estado
            QTimer::singleShot(400, this, [this, ubi, numero] { aparelhoRespondeu(ubi, numero, QString()); });
        }
    });
    lerBluetooth();
}

void Estados::aparelhoRespondeu(const QString &ubi, quint64 numero, const QString &erro)
{
    const PedidoAparelho p = m_btAparelhos.value(ubi);
    if (p.numero != numero || !p.tipo.endsWith(u"ectando"_s)) {
        return;
    }
    const auto a = m_bt->deviceForUbi(ubi);
    const bool conectar = p.tipo == u"conectando"_s;
    const bool chegou = a && a->isConnected() == conectar;
    qInfo().noquote() << "serraos-controle: aparelho ·" << p.tipo << "·" << (chegou ? u"confirmado"_s : erro.isEmpty() ? u"sem confirmação"_s : erro) << "em"
                      << QDateTime::currentMSecsSinceEpoch() - p.inicio << "ms";
    if (chegou || !a) {
        m_btAparelhos.remove(ubi);
    } else {
        m_btAparelhos[ubi].tipo = conectar ? u"falha-conectar"_s : u"falha-desconectar"_s;
    }
    lerBluetooth();
}

void Estados::esquecerFalhasBluetooth()
{
    m_btAparelhos.removeIf([](const auto &i) { return i.value().tipo.startsWith(u"falha"_s); });
    if (m_btPedido == u"falha"_s) {
        m_btPedido.clear();
    }
    lerBluetooth();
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

void Estados::brilhoMudou(const QString &tela, int valor, const QString &, const QString &contexto)
{
    if (contexto.startsWith(s_contexto) && QStringView(contexto).mid(s_contexto.size()).toULongLong() < m_pedidoBrilho) {
        return; // eco de um pedido nosso que já foi substituído
    }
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
    m_tela.clear();
    for (auto it = m_telas.cbegin(); it != m_telas.cend(); ++it) {
        const Tela &c = *it;
        if (c.maximo > 0 && (!t || (!m_modelo.isEmpty() && c.nome.contains(m_modelo) && !t->nome.contains(m_modelo)))) {
            t = &c;
            m_tela = it.key();
        }
    }
    if (t) {
        x.brilho = qRound(100.0 * t->valor / t->maximo);
    }
    publicar(x, "brilho");
}

void Estados::pedirBrilho(int porcento)
{
    if (!m_cenario.isEmpty() || m_tela.isEmpty()) {
        return;
    }
    const int bruto = qRound(qBound(0, porcento, 100) / 100.0 * m_telas.value(m_tela).maximo);
    auto m = QDBusMessage::createMethodCall(s_brilho, s_brilhoObjeto + u'/' + m_tela, s_brilho + u".Display"_s, u"SetBrightnessWithContext"_s);
    // 1 = sem o aviso no meio da tela: o valor já está à vista no painel
    m << bruto << uint(1) << s_contexto + QString::number(++m_pedidoBrilho);
    m.setAutoStartService(false);
    QDBusConnection::sessionBus().asyncCall(m);
    anotar(u"brilho %1"_s.arg(porcento));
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

void Estados::pedirVolume(int porcento)
{
    if (!m_cenario.isEmpty() || !m_saida || !temVolume()) {
        return;
    }
    m_saida->setVolume(qRound64(qMax(0, porcento) / 100.0 * PulseAudioQt::normalVolume()));
    anotar(u"volume %1"_s.arg(porcento));
}

void Estados::pedirMudo(bool mudo)
{
    if (!m_cenario.isEmpty() || !m_saida || !temVolume()) {
        return;
    }
    m_saida->setMuted(mudo);
    anotar(mudo ? u"mudo sim"_s : u"mudo não"_s);
}

// ---------------------------------------------------------------- Não perturbe pelo próprio Plasma
void Estados::alternarPeloPlasma()
{
    if (!m_cenario.isEmpty()) {
        return;
    }
    auto m = QDBusMessage::createMethodCall(u"org.kde.kglobalaccel"_s, u"/component/plasmashell"_s, u"org.kde.kglobalaccel.Component"_s, u"invokeShortcut"_s);
    m << u"toggle do not disturb"_s;
    QDBusConnection::sessionBus().asyncCall(m);
}

// ---------------------------------------------------------------- energia: o que impede agora
void Estados::iniciarEnergia()
{
    QDBusConnection::systemBus().connect(s_logind, s_logindObjeto, s_props, u"PropertiesChanged"_s, this, SLOT(logindMudou(QString, QVariantMap, QStringList)));
    // plasma-shutdown só existe enquanto uma saída corre: some ao cancelar
    auto sessao = QDBusConnection::sessionBus();
    auto *v = new QDBusServiceWatcher(s_saida, sessao, QDBusServiceWatcher::WatchForOwnerChange, this);
    const auto marcar = [this](bool sim) {
        if (m_saindo != sim) {
            m_saindo = sim;
            qInfo().noquote() << "serraos-controle: saída" << (sim ? "em andamento" : "terminada ou cancelada");
            Q_EMIT saindoMudou();
        }
    };
    connect(v, &QDBusServiceWatcher::serviceRegistered, this, [marcar] { marcar(true); });
    connect(v, &QDBusServiceWatcher::serviceUnregistered, this, [marcar] { marcar(false); });
    m_saindo = sessao.interface()->isServiceRegistered(s_saida);
    const QString bloqueio = u"org.freedesktop.ScreenSaver"_s, bloqueioObjeto = u"/ScreenSaver"_s;
    sessao.connect(bloqueio, bloqueioObjeto, bloqueio, u"ActiveChanged"_s, this, SLOT(bloqueioMudou(bool)));
    auto m = QDBusMessage::createMethodCall(bloqueio, bloqueioObjeto, bloqueio, u"GetActive"_s);
    m.setAutoStartService(false);
    auto *w = new QDBusPendingCallWatcher(sessao.asyncCall(m), this);
    connect(w, &QDBusPendingCallWatcher::finished, this, [this](QDBusPendingCallWatcher *w) {
        w->deleteLater();
        const QDBusPendingReply<bool> r = *w;
        if (r.isValid()) {
            bloqueioMudou(r.value());
        }
    });
    lerImpedimentos();
}

void Estados::bloqueioMudou(bool sim)
{
    if (m_bloqueada != sim) {
        m_bloqueada = sim;
        Q_EMIT bloqueadaMudou();
    }
}

void Estados::perguntarSessao(int pedido)
{
    auto m = QDBusMessage::createMethodCall(u"org.kde.ksmserver"_s, u"/KSMServer"_s, u"org.kde.KSMServerInterface"_s, u"isShuttingDown"_s);
    m.setAutoStartService(false);
    auto *w = new QDBusPendingCallWatcher(QDBusConnection::sessionBus().asyncCall(m, 3000), this);
    connect(w, &QDBusPendingCallWatcher::finished, this, [this, pedido](QDBusPendingCallWatcher *w) {
        w->deleteLater();
        const QDBusPendingReply<bool> r = *w;
        const QString resposta = !r.isValid() ? QString() : r.value() ? u"sim"_s : u"nao"_s;
        qInfo().noquote() << "serraos-controle: gerenciador da sessão · saindo" << (resposta.isEmpty() ? u"sem resposta"_s : resposta);
        Q_EMIT sessaoRespondeu(pedido, resposta);
    });
}

void Estados::logindMudou(const QString &interface, const QVariantMap &novos, const QStringList &invalidos)
{
    if (interface == u"org.freedesktop.login1.Manager"_s && (novos.contains(u"BlockInhibited"_s) || invalidos.contains(u"BlockInhibited"_s))) {
        lerImpedimentos();
    }
}

void Estados::lerImpedimentos()
{
    auto m = QDBusMessage::createMethodCall(s_logind, s_logindObjeto, u"org.freedesktop.login1.Manager"_s, u"ListInhibitors"_s);
    m.setAutoStartService(false);
    auto *w = new QDBusPendingCallWatcher(QDBusConnection::systemBus().asyncCall(m), this);
    connect(w, &QDBusPendingCallWatcher::finished, this, [this](QDBusPendingCallWatcher *w) {
        w->deleteLater();
        QString desligar, suspender;
        const QDBusMessage r = w->reply();
        if (r.type() == QDBusMessage::ReplyMessage && !r.arguments().isEmpty()) {
            const auto a = r.arguments().constFirst().value<QDBusArgument>();
            a.beginArray();
            while (!a.atEnd()) {
                QString oque, quem, porque, modo;
                uint uid = 0, pid = 0;
                a.beginStructure();
                a >> oque >> quem >> porque >> modo >> uid >> pid;
                a.endStructure();
                if (modo != u"block"_s) {
                    continue;
                }
                const QStringList itens = oque.split(u':');
                if (desligar.isEmpty() && itens.contains(u"shutdown"_s)) {
                    desligar = quem.isEmpty() ? u"outro programa"_s : quem;
                }
                if (suspender.isEmpty() && itens.contains(u"sleep"_s)) {
                    suspender = quem.isEmpty() ? u"outro programa"_s : quem;
                }
            }
            a.endArray();
        }
        if (desligar != m_impedeDesligar || suspender != m_impedeSuspender) {
            m_impedeDesligar = desligar;
            m_impedeSuspender = suspender;
            qInfo().noquote() << "serraos-controle: impedimentos · desligar" << (desligar.isEmpty() ? "não" : "sim") << "· suspender" << (suspender.isEmpty() ? "não" : "sim");
            Q_EMIT energiaMudou();
        }
    });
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
    } else if (c == u"bt-varios"_s || c == u"bt-pedidos"_s) {
        const auto linha = [](const QString &nome, bool conectado, int bateria, const QString &pedido) {
            return QVariantMap{{u"ubi"_s, nome}, {u"nome"_s, nome}, {u"conectado"_s, conectado}, {u"bateria"_s, bateria}, {u"pedido"_s, pedido}};
        };
        const bool pedidos = c == u"bt-pedidos"_s;
        t.btAparelhos = {linha(u"Controle sem fio"_s, !pedidos, pedidos ? -1 : 80, pedidos ? u"conectando"_s : QString()),
                         linha(u"Fone de ouvido"_s, false, -1, pedidos ? u"falha-conectar"_s : QString()),
                         linha(u"Teclado"_s, true, -1, QString())};
        t.btConectados = pedidos ? 1 : 2;
    } else if (c == u"bt-desligado"_s) {
        t.bt = u"desligado"_s;
        t.btConectados = 0;
        t.btAparelhos.clear();
    } else if (c != u"pc"_s && !c.startsWith(u"saida-"_s)) {
        existe = false;
    }
    m_teste = t;
    m_cenario = existe ? c : QString();
    qInfo().noquote() << "serraos-controle:" << (existe ? u"DADOS DE TESTE · cenário "_s + c : u"leitura real"_s);
    Q_EMIT mudou();
}

#include "moc_estados.cpp"
