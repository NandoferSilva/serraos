#include "vidro.h"

#include <KConfigGroup>
#include <KWindowEffects>

#include <QDBusConnection>
#include <QDBusMessage>

using namespace Qt::StringLiterals;

Vidro::Vidro(QObject *parent)
    : QObject(parent)
{
    m_pref = KSharedConfig::openConfig(u"serraos-pure-glassrc"_s, KConfig::SimpleConfig);
    m_topo = KSharedConfig::openConfig(u"serraos-topo-livrerc"_s, KConfig::SimpleConfig);
    m_vigia = KConfigWatcher::create(m_pref);
    m_vigiaTopo = KConfigWatcher::create(m_topo);
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this] {
        m_pref->reparseConfiguration();
        ler();
    });
    connect(m_vigiaTopo.data(), &KConfigWatcher::configChanged, this, [this] {
        m_topo->reparseConfiguration();
        ler();
    });
    ler();
}

void Vidro::ler()
{
    QString n = KConfigGroup(m_pref, u"Materiais"_s).readEntry("Transparencia", u"medium"_s);
    if (n != u"off"_s && n != u"low"_s && n != u"medium"_s && n != u"high"_s) {
        n = u"medium"_s;
    }
    m_nivel = n;
    m_proprio = KConfigGroup(m_topo, u"Dock"_s).readEntry("VidroProprio", true);
    conferirDesfoque();
    Q_EMIT mudou();
}

void Vidro::conferirDesfoque()
{
    bool d = KWindowEffects::isEffectAvailable(KWindowEffects::BlurBehind);
    if (!d) {
        QDBusMessage p = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/Effects"_s, u"org.kde.kwin.Effects"_s, u"isEffectLoaded"_s);
        p << u"blur"_s;
        const QDBusMessage r = QDBusConnection::sessionBus().call(p, QDBus::Block, 200);
        d = r.type() == QDBusMessage::ReplyMessage && !r.arguments().isEmpty() && r.arguments().constFirst().toBool();
    }
    if (d != m_desfoque) {
        m_desfoque = d;
        Q_EMIT mudou();
    }
}
