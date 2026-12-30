#include "vidraca.h"
#include <KWindowEffects>
#include <QMetaObject>
#include <QPainterPath>
#include <QRegion>

Vidraca::Vidraca(QObject *pai)
    : QObject(pai)
{
    connect(this, &Vidraca::mudou, this, &Vidraca::contornar);
}
Vidraca::~Vidraca() { largar(); }

void Vidraca::setJanela(QObject *janela)
{
    auto *j = qobject_cast<QQuickWindow *>(janela);
    if (j == m_janela) return;
    largar();
    if (!j) return;
    const auto filhos = j->contentItem()->childItems();
    for (QQuickItem *f : filhos)
        if (f->inherits("PlasmaQuick::DialogBackground") && f->metaObject()->indexOfSignal("maskChanged()") >= 0) m_fundo = f;
    if (!m_fundo) return;
    m_janela = j;
    m_fundo->setOpacity(0);
    // o Plasma refaz o desfoque a cada tamanho, com o canto do estilo; o nosso vem logo depois, no mesmo aviso
    connect(m_fundo, SIGNAL(maskChanged()), this, SLOT(contornar()));
    connect(j, &QWindow::visibleChanged, this, &Vidraca::contornar);
    Q_EMIT mudou();
}
void Vidraca::contornar()
{
    if (!m_janela || !m_fundo) return;
    QPainterPath p;
    // 1 px para dentro: a borda cobre a diferença, e nada desfocado escapa pelos cantos
    p.addRoundedRect(QRectF(QPointF(0, 0), QSizeF(m_janela->size())).adjusted(1, 1, -1, -1), m_raio - 1, m_raio - 1);
    KWindowEffects::enableBlurBehind(m_janela, m_vidro, QRegion(p.toFillPolygon().toPolygon()));
}
void Vidraca::largar()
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
