#include "area.h"

#include <KWindowSystem>

#include <QDBusConnection>
#include <QDBusInterface>
#include <QDBusReply>
#include <QDBusVariant>

using namespace Qt::StringLiterals;

AreaDeTrabalho::AreaDeTrabalho(QObject *parent)
    : QObject(parent)
{
    QDBusConnection::sessionBus().connect(u"org.kde.KWin"_s, u"/KWin"_s, u"org.kde.KWin"_s, u"showingDesktopChanged"_s, this, SLOT(kwinAvisou(bool)));
    QDBusInterface props(u"org.kde.KWin"_s, u"/KWin"_s, u"org.freedesktop.DBus.Properties"_s);
    const QDBusReply<QDBusVariant> r = props.call(u"Get"_s, u"org.kde.KWin"_s, u"showingDesktop"_s);
    m_mostrando = r.isValid() ? r.value().variant().toBool() : KWindowSystem::showingDesktop();
    connect(KWindowSystem::self(), &KWindowSystem::showingDesktopChanged, this, &AreaDeTrabalho::kwinAvisou);
}

void AreaDeTrabalho::kwinAvisou(bool mostrando)
{
    if (mostrando != m_mostrando) {
        m_mostrando = mostrando;
        Q_EMIT mudou();
    }
}

void AreaDeTrabalho::definirMostrando(bool sim)
{
    QDBusInterface kwin(u"org.kde.KWin"_s, u"/KWin"_s, u"org.kde.KWin"_s);
    if (kwin.isValid()) {
        kwin.asyncCall(u"showDesktop"_s, sim);
    } else {
        KWindowSystem::setShowingDesktop(sim);
    }
}

void AreaDeTrabalho::alternar()
{
    definirMostrando(!m_mostrando);
}
