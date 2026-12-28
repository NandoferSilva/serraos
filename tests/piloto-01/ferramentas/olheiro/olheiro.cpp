#include "olheiro.h"
#include <KWindowEffects>
#include <QGuiApplication>
#include <QPainterPath>
#include <QTimer>
QList<QObject *> Olheiro::janelas() const
{
    QList<QObject *> l;
    for (QWindow *w : QGuiApplication::allWindows()) l << w;
    return l;
}
QString Olheiro::classes(QObject *o) const
{
    QStringList l;
    for (const QMetaObject *m = o ? o->metaObject() : nullptr; m && l.size() < 7; m = m->superClass()) l << QString::fromLatin1(m->className());
    return l.join(QLatin1Char('<'));
}
QQuickItem *Olheiro::fundoNativo(QObject *janela) const
{
    if (auto *j = qobject_cast<QQuickWindow *>(janela)) {
        for (QQuickItem *f : j->contentItem()->childItems())
            if (f->inherits("PlasmaQuick::DialogBackground")) return f;
    }
    return nullptr;
}
void Olheiro::aplicar(QQuickWindow *j)
{
    if (!m_roupas.contains(j)) return;
    QPainterPath p;
    p.addRoundedRect(QRectF(QPointF(0, 0), QSizeF(j->size())), m_roupas[j].raio, m_roupas[j].raio);
    KWindowEffects::enableBackgroundContrast(j, false);
    KWindowEffects::enableBlurBehind(j, m_roupas[j].vidro, QRegion(p.toFillPolygon().toPolygon()));
    j->update();
}
void Olheiro::refazer()
{
    for (auto it = m_roupas.constBegin(); it != m_roupas.constEnd(); ++it) aplicar(it.key());
}
bool Olheiro::vestir(QObject *janela, qreal raio, bool vidro)
{
    auto *j = qobject_cast<QQuickWindow *>(janela);
    auto *f = fundoNativo(janela);
    if (!j || !f) return false;
    const bool nova = !m_roupas.contains(j);
    m_roupas[j] = {raio, vidro};
    f->setOpacity(0);
    if (nova) {
        connect(f, SIGNAL(maskChanged()), this, SLOT(refazer()));
        connect(j, &QWindow::widthChanged, this, &Olheiro::refazer, Qt::QueuedConnection);
        connect(j, &QWindow::heightChanged, this, &Olheiro::refazer, Qt::QueuedConnection);
        connect(j, &QWindow::visibleChanged, this, &Olheiro::refazer, Qt::QueuedConnection);
        connect(j, &QObject::destroyed, this, [this, j] { m_roupas.remove(j); });
    }
    aplicar(j);
    return true;
}
void Olheiro::despir(QObject *janela)
{
    auto *j = qobject_cast<QQuickWindow *>(janela);
    if (!j || !m_roupas.remove(j)) return;
    if (auto *f = fundoNativo(j)) {
        disconnect(f, nullptr, this, nullptr);
        f->setOpacity(1);
        QMetaObject::invokeMethod(f, "maskChanged");
    }
}
