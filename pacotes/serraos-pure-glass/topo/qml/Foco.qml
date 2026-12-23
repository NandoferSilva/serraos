// SerraOS — Pure Glass 0.6 · r6: anel de foco do teclado no topo (2 px, na cor da tinta do grupo).
import QtQuick

Rectangle {
    property Item alvo
    property color cor: "white"
    anchors.fill: alvo
    anchors.margins: -3
    radius: 8
    color: "transparent"
    border.width: 2
    border.color: cor
    visible: alvo && alvo.activeFocus
}
