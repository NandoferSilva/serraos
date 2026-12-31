// SerraOS — controles: a marca de escolha única (qual saída ou entrada de som é a padrão).
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    readonly property Item nativo: alvo.indicator
    readonly property Item rotulo: alvo.contentItem && ("label" in alvo.contentItem) ? alvo.contentItem.label : null
    Encobre { de: raiz; target: raiz.nativo }
    Troca { de: raiz; target: raiz.rotulo; property: "color"; value: raiz.cores.texto }
    Troca { de: raiz; target: raiz.alvo; property: "font.weight"; value: 570 }
    Rectangle {
        x: raiz.nativo ? Math.round(raiz.nativo.x + (raiz.nativo.width - width) / 2) : 0
        y: Math.round((raiz.height - height) / 2)
        width: 17; height: 17; radius: 8.5
        color: raiz.alvo.enabled && raiz.alvo.hovered ? raiz.cores.sobre : "transparent"
        border.width: 1.5
        border.color: raiz.alvo.checked ? raiz.cores.destaque : raiz.cores.apoio
        Rectangle { anchors.centerIn: parent; width: 9; height: 9; radius: 4.5; color: raiz.cores.destaque; visible: raiz.alvo.checked }
        Anel { cores: raiz.cores; anchors.fill: parent; anchors.margins: -4; radius: 12.5; visible: raiz.alvo.visualFocus }
    }
}
