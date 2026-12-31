// SerraOS — controles: a marca do item da lista sob o ponteiro ou com o teclado. Mora na marca nativa, que já sabe onde e quando estar.
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    property Item lista: null
    readonly property Item fundo: { for (const f of alvo.children) if (f !== raiz && ("imagePath" in f)) return f; return null }
    Encobre { de: raiz; target: raiz.fundo }
    Rectangle {
        anchors.fill: parent
        anchors.leftMargin: 4; anchors.rightMargin: 4; anchors.topMargin: 2; anchors.bottomMargin: 1
        radius: 10
        color: raiz.cores.sobre
        border.width: raiz.teclado ? 2 : 0
        border.color: raiz.cores.destaque
    }
    // o Plasma leva o foco junto com o ponteiro: o anel só aparece quando o ponteiro não está no item. Sem lista, é a marca de foco dos detalhes
    HoverHandler { id: mouse; parent: raiz.lista ? raiz.lista.contentItem : raiz; enabled: raiz.lista !== null }
    readonly property bool sobre: mouse.hovered && mouse.point.position.y >= alvo.y && mouse.point.position.y < alvo.y + alvo.height
    readonly property bool teclado: lista === null || (lista.activeFocus && !sobre)
}
