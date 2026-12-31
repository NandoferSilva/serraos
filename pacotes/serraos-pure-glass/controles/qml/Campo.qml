// SerraOS — controles: campo de texto (a busca das redes, a senha).
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    z: -1
    Encobre { de: raiz; target: raiz.alvo.background }
    Troca { de: raiz; target: raiz.alvo; property: "color"; value: raiz.cores.texto }
    Troca { de: raiz; target: raiz.alvo; property: "placeholderTextColor"; value: raiz.cores.apoioLido }
    Rectangle {
        anchors.fill: parent
        radius: 10
        opacity: raiz.alvo.enabled ? 1 : 0.6
        color: raiz.cores.fundoDoCampo
        Rectangle { anchors.fill: parent; radius: 10; color: raiz.cores.sobre; visible: raiz.alvo.enabled && raiz.alvo.hovered && !raiz.alvo.activeFocus }
        Anel { cores: raiz.cores; anchors.fill: parent; radius: 10; visible: raiz.alvo.activeFocus }
    }
}
