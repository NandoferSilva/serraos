// SerraOS — controles: o cartão em volta de uma chave que ocupa a linha inteira.
import QtQuick
import QtQuick.Layouts

Cartela {
    id: raiz
    anchors.fill: parent
    anchors.leftMargin: -12
    anchors.rightMargin: -12
    anchors.topMargin: -10
    anchors.bottomMargin: -10
    property int beira: 8
    property int embaixo: 0
    property Item faixa: null                // a barra que a segura, quando tem recuo próprio de um lado
    property Item enchimento: null           // o vazio elástico ao lado da chave, que encolhe para ela ocupar a linha
    Troca { de: raiz; target: raiz.alvo.Layout; property: "fillWidth"; value: true }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "leftMargin"; value: raiz.beira + 12 }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "rightMargin"; value: raiz.beira + 12 }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "topMargin"; value: 10 }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "bottomMargin"; value: 10 + raiz.embaixo }
    Troca { de: raiz; target: raiz.faixa; property: "leftPadding"; value: 0 }
    Troca { de: raiz; target: raiz.faixa; property: "rightPadding"; value: 0 }
    Troca { de: raiz; target: raiz.enchimento; property: "visible"; value: false }
}
