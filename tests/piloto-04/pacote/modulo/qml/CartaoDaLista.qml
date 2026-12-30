// SerraOS — controles: o cartão atrás de uma lista de aparelhos ou de redes. Rola junto com ela.
import QtQuick

Cartela {
    id: raiz
    property Item lista: null
    x: 0
    y: lista ? lista.originY : 0
    width: lista ? lista.width - lista.leftMargin - lista.rightMargin : 0
    height: lista ? lista.contentHeight + 4 : 0
    visible: ligado && lista !== null && lista.count > 0
    Troca { de: raiz; target: raiz.lista; property: "topMargin"; value: 10 }
    Troca { de: raiz; target: raiz.lista; property: "bottomMargin"; value: 10 }
}
