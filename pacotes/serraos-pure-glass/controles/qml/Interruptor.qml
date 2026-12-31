// SerraOS — controles: a chave da Central de Controle, 35 × 21. A que tem a linha inteira vai para a direita, com o texto à esquerda; as outras
// ficam onde o Plasma as põe.
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    readonly property Item rotulo: alvo.contentItem && ("label" in alvo.contentItem) ? alvo.contentItem.label : null
    property bool aDireita: false
    Encobre { de: raiz; target: raiz.alvo.indicator }
    Troca { de: raiz; target: raiz.aDireita ? raiz.alvo.contentItem : null; property: "leftPadding"; value: 0 }
    Troca { de: raiz; target: raiz.aDireita ? raiz.alvo.contentItem : null; property: "rightPadding"; value: 35 + 8 }
    Troca { de: raiz; target: raiz.rotulo; property: "color"; value: raiz.cores.texto }
    Troca { de: raiz; target: raiz.aDireita ? raiz.alvo : null; property: "font.weight"; value: 550 }
    Rectangle {
        id: trilho
        readonly property Item nativo: raiz.alvo.indicator
        x: raiz.aDireita ? (raiz.alvo.mirrored ? raiz.alvo.leftPadding : raiz.width - raiz.alvo.rightPadding - width)
                         : nativo ? Math.round(nativo.x + (nativo.width - width) / 2) : 0
        y: Math.round((raiz.height - height) / 2)
        width: 35; height: 21; radius: 10.5
        color: raiz.alvo.checked ? raiz.cores.destaque : raiz.cores.trilho
        opacity: raiz.alvo.enabled ? 1 : 0.5
        Rectangle {
            anchors.fill: parent; radius: parent.radius
            color: raiz.cores.sobre
            visible: raiz.alvo.enabled && raiz.alvo.hovered
        }
        Rectangle {
            x: 3 + raiz.alvo.visualPosition * (parent.width - width - 6)
            y: 3
            width: 15; height: 15; radius: 7.5
            color: raiz.alvo.checked ? raiz.cores.solido : raiz.cores.simbolo
        }
        Anel { cores: raiz.cores; anchors.fill: parent; anchors.margins: -4; radius: 14.5; visible: raiz.alvo.visualFocus }
    }
}
