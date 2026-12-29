#include "nativo.h"
#include <KConfigGroup>
#include <KWindowEffects>
#include <QDBusConnection>
#include <QGuiApplication>
#include <QMetaObject>
#include <QPainterPath>
#include <QRegion>

Nativo::Nativo(QObject *pai)
    : QObject(pai)
    , m_pref(KSharedConfig::openConfig(QStringLiteral("serraos-pure-glassrc"), KConfig::SimpleConfig))
    , m_vigia(KConfigWatcher::create(m_pref))
{
    const auto ler = [this] { return m_pref->group(QStringLiteral("Indicadores")).readEntry("DoPlasma", false); };
    m_doPlasma = ler();
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this, ler] {
        if (const bool v = ler(); v != m_doPlasma) { m_doPlasma = v; Q_EMIT doPlasmaMudou(); }
    });
}
QObject *Nativo::servico() const
{
    QObject *o = QDBusConnection::sessionBus().objectRegisteredAt(QStringLiteral("/org/kde/osdService"));
    if (!o || o->metaObject()->indexOfSignal("osdProgress(QString,int,int,QString)") < 0 || o->metaObject()->indexOfSignal("osdText(QString,QString)") < 0) return nullptr;
    QQmlEngine::setObjectOwnership(o, QQmlEngine::CppOwnership);
    return o;
}
QObject *Nativo::janela() const
{
    for (QWindow *w : QGuiApplication::allWindows()) {
        if (!w->inherits("OsdWindow")) continue;
        QQmlEngine::setObjectOwnership(w, QQmlEngine::CppOwnership);
        return w;
    }
    return nullptr;
}
bool Nativo::vestir(QObject *janela, qreal raio, bool vidro)
{
    auto *j = qobject_cast<QQuickWindow *>(janela);
    if (!j) return false;
    if (m_janela != j) {
        QQuickItem *fundo = nullptr;
        const auto filhos = j->contentItem()->childItems();
        for (QQuickItem *f : filhos)
            if (f->inherits("PlasmaQuick::DialogBackground") && f->metaObject()->indexOfSignal("maskChanged()") >= 0) fundo = f;
        if (!fundo) return false;
        despir();
        m_janela = j;
        m_fundo = fundo;
        fundo->setOpacity(0);
        // o Plasma refaz o desfoque a cada tamanho, com o canto do estilo; o nosso vem logo depois, no mesmo aviso
        connect(fundo, SIGNAL(maskChanged()), this, SLOT(contornar()));
        connect(j, &QWindow::visibleChanged, this, &Nativo::contornar);
    }
    m_raio = raio;
    m_vidro = vidro;
    contornar();
    return true;
}
void Nativo::contornar()
{
    if (!m_janela) return;
    QPainterPath p;
    // 1 px para dentro: a borda do painel cobre a diferença, e nada desfocado escapa pelos cantos
    p.addRoundedRect(QRectF(QPointF(0, 0), QSizeF(m_janela->size())).adjusted(1, 1, -1, -1), m_raio - 1, m_raio - 1);
    KWindowEffects::enableBlurBehind(m_janela, m_vidro, QRegion(p.toFillPolygon().toPolygon()));
}
void Nativo::despir()
{
    if (m_janela) m_janela->disconnect(this);
    if (m_fundo) {
        m_fundo->disconnect(this);
        m_fundo->setOpacity(1);
        QMetaObject::invokeMethod(m_fundo, "maskChanged");      // o Plasma refaz o contorno dele
    }
    m_janela = nullptr;
    m_fundo = nullptr;
}
