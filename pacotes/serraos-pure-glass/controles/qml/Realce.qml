// SerraOS — controles: a marca do item da lista sob o ponteiro ou com o teclado. Mora na marca nativa, que já sabe onde e quando estar.
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    property Item lista: null
    readonly property Item fundo: { for (const f of alvo.children) if (f !== raiz && ("imagePath" in f)) return f; return null }
    Encobre { de: raiz; target: raiz.fundo }
    // na grade não há cartão por baixo: o véu dos cartões entra só sob a marca, para o nome manter 4,5:1 com uma janela clara atrás
    Rectangle { anchors.fill: marca; radius: 10; color: raiz.cores.veu; visible: marca.visible && raiz.grade && raiz.cores.lidas.veu > 0 }
    Rectangle {
        id: marca
        anchors.fill: parent
        anchors.leftMargin: 4; anchors.rightMargin: 4; anchors.topMargin: 2; anchors.bottomMargin: 1
        radius: 10
        visible: !raiz.grade || raiz.sobre || raiz.teclado      // a grade já abre com um item marcado: sem ponteiro nem teclado nele, não há o que mostrar
        color: raiz.cores.sobre
        border.width: raiz.teclado ? 2 : 0
        border.color: raiz.cores.destaque
    }
    // O Plasma leva o foco junto com o ponteiro. O anel é só do teclado: aparece com o Tab ou as setas, e some quando o ponteiro anda.
    // Sem lista, é a marca de foco dos detalhes
    HoverHandler { id: mouse; parent: raiz.lista ? raiz.lista.contentItem : raiz; enabled: raiz.lista !== null }
    readonly property bool grade: lista !== null && ("cellWidth" in lista)
    readonly property bool sobre: mouse.hovered && mouse.point.position.y >= alvo.y && mouse.point.position.y < alvo.y + alvo.height
                                  && (!grade || (mouse.point.position.x >= alvo.x && mouse.point.position.x < alvo.x + alvo.width))
    Entrada { id: entrada; item: raiz.lista; mostrarNoTab: raiz.grade && raiz.lista.activeFocus && raiz.lista.currentIndex >= 0 }
    readonly property bool teclado: lista === null || (lista.activeFocus && entrada.teclado)
}
