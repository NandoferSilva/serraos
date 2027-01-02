// SerraOS — controles: a escolha entre abas, como um trilho com a aba atual por cima.
import QtQuick
import QtQuick.Layouts

Traje {
    id: raiz
    anchors.fill: parent
    z: -1
    readonly property Item lista: alvo.contentItem
    readonly property Item realce: lista && lista.highlightItem ? lista.highlightItem : null
    Encobre { de: raiz; target: raiz.realce }
    property bool embaixo: false             // logo abaixo da busca
    Troca { de: raiz; target: raiz.embaixo ? raiz.alvo.Layout : null; property: "topMargin"; value: 8 }
    readonly property bool naLinha: embaixo || alvo.parent instanceof RowLayout          // as abas de cima do painel alinham com os cartões
    Troca { de: raiz; target: raiz.naLinha ? raiz.alvo.Layout : null; property: "leftMargin"; value: 8 }
    Troca { de: raiz; target: raiz.naLinha ? raiz.alvo.Layout : null; property: "rightMargin"; value: 8 }
    Rectangle {
        anchors.fill: parent
        radius: 11
        color: raiz.cores.escuro ? Qt.rgba(2 / 255, 12 / 255, 22 / 255, 0.24) : raiz.cores.sobre      // fundo, e não relevo: o texto em destaque da aba precisa de 4,5:1
    }
    Rectangle {
        visible: raiz.realce !== null
        x: raiz.realce ? raiz.lista.x - raiz.lista.contentX + raiz.realce.x + 3 : 0
        y: 3
        width: raiz.realce ? raiz.realce.width - 6 : 0
        height: parent.height - 6
        radius: 8
        color: raiz.cores.escuro ? Qt.rgba(1, 1, 1, 0.10) : Qt.rgba(1, 1, 1, 0.62)
        border.width: 1
        border.color: raiz.cores.cartaoBorda
        Anel { cores: raiz.cores; anchors.fill: parent; radius: 8; visible: raiz.comAnel || (raiz.roupa.entrada.teclado && raiz.alvo.currentItem !== null && raiz.alvo.currentItem.activeFocus && (raiz.alvo.currentItem.visualFocus || raiz.alvo.currentItem.focusReason === Qt.OtherFocusReason)) }
    }
}
