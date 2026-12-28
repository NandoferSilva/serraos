// SerraOS — Pure Glass 0.6 · r6: pequenos ajustes em itens que não são nossos, sem mexer em arquivos
// do KDE: cor do texto herdada (bandeja do sistema) e desfoque do KWin atrás de uma área.
#pragma once

#include <QColor>
#include <QHash>
#include <QJSValue>
#include <QObject>
#include <QPointer>
#include <QQmlEngine>
#include <QRectF>

#include <Plasma/Theme>
#include <QQuickItem>
#include <QWindow>

class Ajustes : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON

public:
    explicit Ajustes(QObject *parent = nullptr);

    // Cor de texto do tema do Kirigami para o item e tudo dentro dele (ícones simbólicos da
    // bandeja seguem essa cor).
    Q_INVOKABLE void corDoTexto(QQuickItem *item, const QColor &cor);
    // devolve a cor do tema
    Q_INVOKABLE void corDoTema(QQuickItem *item);

    // Desfoque do KWin atrás de um retângulo arredondado da janela do item (coordenadas da
    // janela). ligado=false tira. Reaplica quando a janela muda de tamanho ou posição.
    Q_INVOKABLE void desfoque(QQuickItem *item, const QRectF &area, qreal raio, bool ligado);

    // 0.7.5: a animação com que o painel do Plasma desce e sobe (propriedade "floatingness" do item
    // raiz) termina apagando o desfoque, sem aviso. Chamada de dentro de um passo dela, acha o objeto
    // e passa a refazer o pedido logo depois desse último apagão. Devolve se já está ligada; sem ela,
    // o pedido volta uma volta do laço depois, como antes.
    Q_INVOKABLE bool seguirAnimacao(QQuickItem *painel);

    // r11: Esc na janela do item (só ela; nenhum atalho global, nenhuma tecla de outro app). A
    // função roda antes do Plasma; se devolver true, a tecla para ali. Sem função, desliga.
    Q_INVOKABLE void aoApertarEsc(QQuickItem *item, const QJSValue &funcao);

    bool eventFilter(QObject *o, QEvent *e) override;

private:
    struct Pedido {
        QRectF area;
        qreal raio = 0;
        bool ligado = false;
    };
    void aplicar(QWindow *janela);
    QHash<QWindow *, Pedido> m_pedidos;
    QPointer<QObject> m_animacao;
    Plasma::Theme m_tema;
    QPointer<QWindow> m_janelaEsc;
    QJSValue m_aoEsc;
};
