#include "entrada.h"
#include <QKeyEvent>
#include <QMouseEvent>

namespace
{
constexpr auto marca = "serraosTeclado";
}

Entrada::Entrada(QObject *pai)
    : QObject(pai)
{
}

void Entrada::definirItem(QQuickItem *i)
{
    if (i == m_item) return;
    if (m_item) disconnect(m_item, nullptr, this, nullptr);
    m_item = i;
    if (i) connect(i, &QQuickItem::windowChanged, this, &Entrada::vigiar);
    vigiar(i ? i->window() : nullptr);
    Q_EMIT itemMudou();
}

void Entrada::vigiar(QQuickWindow *j)
{
    if (j == m_janela) return;
    if (m_janela) m_janela->removeEventFilter(this);
    m_janela = j;
    if (j) j->installEventFilter(this);
    // um painel que nasce numa janela já em uso pelo teclado começa sabendo disso (Enter num item da grade, Voltar)
    definir(j && j->property(marca).toBool());
}

void Entrada::definir(bool t)
{
    if (m_janela) m_janela->setProperty(marca, t);
    if (t == m_teclado) return;
    m_teclado = t;
    Q_EMIT tecladoMudou();
}

bool Entrada::eventFilter(QObject *o, QEvent *e)
{
    switch (e->type()) {
    case QEvent::KeyPress:
        switch (static_cast<QKeyEvent *>(e)->key()) {
        case Qt::Key_Tab:
        case Qt::Key_Backtab: {
            const bool soMostrar = m_mostrar && !m_teclado;
            definir(true);
            if (soMostrar) return true;
            break;
        }
        case Qt::Key_Up: case Qt::Key_Down: case Qt::Key_Left: case Qt::Key_Right:
        case Qt::Key_Home: case Qt::Key_End: case Qt::Key_PageUp: case Qt::Key_PageDown:
            definir(true);
        }
        break;
    case QEvent::MouseMove: {
        // o Qt repete a posição quando a lista rola ou a janela muda de tamanho: só conta o ponteiro que andou
        const QPointF p = static_cast<QMouseEvent *>(e)->globalPosition();
        if (p != m_onde) { m_onde = p; definir(false); }
        break;
    }
    case QEvent::MouseButtonPress: case QEvent::Wheel: case QEvent::TouchBegin: case QEvent::Hide:
        definir(false);
        break;
    default:
        break;
    }
    return QObject::eventFilter(o, e);
}
