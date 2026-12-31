// SerraOS — controles: barra de volume e de brilho. Trilho de 6 e botão de 16, como na Central de Controle.
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    Encobre { de: raiz; target: raiz.alvo.background }
    Encobre { de: raiz; target: raiz.alvo.handle }
    readonly property Item pega: alvo.handle
    readonly property real meio: pega ? pega.x + pega.width / 2 : 0
    readonly property real borda: pega ? pega.width / 2 - 8 : 0       // o botão nativo é maior: o nosso anda no mesmo centro
    readonly property real x0: alvo.leftPadding + Math.max(0, borda)
    readonly property real largura: alvo.availableWidth - 2 * Math.max(0, borda)
    readonly property bool volume: ("volumeObject" in alvo) && ("showVolumeIndicator" in alvo)
    Rectangle {
        x: raiz.x0
        y: Math.round((raiz.height - height) / 2)
        width: raiz.largura; height: 6; radius: 3
        color: raiz.cores.trilhoBarra
        Rectangle {
            id: cheio
            x: raiz.alvo.mirrored ? parent.width - width : 0
            width: Math.max(6, raiz.alvo.position * (parent.width - 16) + 8); height: 6; radius: 3
            color: raiz.cores.destaqueBarra
            // o nível do som que está saindo, que o Plasma mostra dentro da barra
            Rectangle {
                visible: raiz.volume && raiz.alvo.showVolumeIndicator && raiz.alvo.volume > 0
                x: raiz.alvo.mirrored ? parent.width - width : 0
                y: 2
                width: visible ? Math.max(2, Math.min(parent.width, raiz.alvo.volume * parent.width)) : 0
                height: 2; radius: 1
                color: raiz.cores.sobreAcao
                opacity: 0.75
            }
        }
    }
    Rectangle {
        x: raiz.meio - 8
        y: Math.round((raiz.height - 16) / 2)
        width: 16; height: 16; radius: 8
        color: "#F7FBFF"
        border.width: 1
        border.color: Qt.rgba(24 / 255, 55 / 255, 80 / 255, raiz.alvo.enabled && (raiz.alvo.hovered || raiz.alvo.pressed) ? 0.45 : 0.16)
        Anel { cores: raiz.cores; anchors.fill: parent; anchors.margins: -4; radius: 12; visible: raiz.alvo.visualFocus }
    }
}
