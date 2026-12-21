#include "ajustes.h"

#include <Kirigami/Platform/PlatformTheme>
#include <KWindowEffects>

#include <QPainterPath>
#include <QQuickItem>
#include <QQuickWindow>
#include <QRegion>
#include <QTimer>

Ajustes::Ajustes(QObject *parent)
    : QObject(parent)
{
}

void Ajustes::corDoTexto(QQuickItem *item, const QColor &cor)
{
    if (!item) {
        return;
    }
    auto *tema = qobject_cast<Kirigami::Platform::PlatformTheme *>(
        qmlAttachedPropertiesObject<Kirigami::Platform::PlatformTheme>(item, true));
    if (!tema) {
        return;
    }
    if (cor.isValid()) {
        tema->setCustomTextColor(cor);
        tema->setCustomDisabledTextColor(cor);
    } else {
        tema->setCustomTextColor();
        tema->setCustomDisabledTextColor();
    }
}

void Ajustes::corDoTema(QQuickItem *item)
{
    corDoTexto(item, QColor());
}

void Ajustes::desfoque(QQuickItem *item, const QRectF &area, qreal raio, bool ligado)
{
    if (!item || !item->window()) {
        return;
    }
    QWindow *janela = item->window();
    const bool novo = !m_pedidos.contains(janela);
    m_pedidos[janela] = Pedido{area, raio, ligado};
    if (novo) {
        // o Plasma refaz a máscara do painel quando ele muda de tamanho: reaplica depois dele
        const auto depois = [this, janela] {
            QTimer::singleShot(0, this, [this, janela] { aplicar(janela); });
            QTimer::singleShot(250, this, [this, janela] { aplicar(janela); });
        };
        connect(janela, &QWindow::widthChanged, this, depois);
        connect(janela, &QWindow::heightChanged, this, depois);
        connect(janela, &QWindow::xChanged, this, depois);
        connect(janela, &QWindow::yChanged, this, depois);
        connect(janela, &QWindow::visibleChanged, this, depois);
        connect(janela, &QObject::destroyed, this, [this, janela] { m_pedidos.remove(janela); });
    }
    aplicar(janela);
}

void Ajustes::aplicar(QWindow *janela)
{
    const auto it = m_pedidos.constFind(janela);
    if (it == m_pedidos.constEnd()) {
        return;
    }
    if (!it->ligado || it->area.isEmpty()) {
        KWindowEffects::enableBlurBehind(janela, false);
        return;
    }
    QPainterPath caminho;
    caminho.addRoundedRect(it->area, it->raio, it->raio);
    const QRegion regiao(caminho.toFillPolygon().toPolygon());
    KWindowEffects::enableBlurBehind(janela, true, regiao);
}
