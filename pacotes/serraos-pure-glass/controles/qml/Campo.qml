// SerraOS — controles: campo de texto (a busca das redes e do histórico, a senha, a edição de um texto copiado).
import QtQuick
import QtQuick.Layouts

Traje {
    id: raiz
    anchors.fill: parent
    z: -1
    property bool sozinho: false             // a busca que tem a linha toda (área de transferência): alinha com o cartão da lista
    Troca { de: raiz; target: raiz.sozinho ? raiz.alvo.Layout : null; property: "leftMargin"; value: 8 }
    Troca { de: raiz; target: raiz.sozinho ? raiz.alvo.Layout : null; property: "rightMargin"; value: 8 }
    Troca { de: raiz; target: raiz.sozinho ? raiz.alvo.Layout : null; property: "preferredHeight"; value: Math.round(34 * raiz.escala) }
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
