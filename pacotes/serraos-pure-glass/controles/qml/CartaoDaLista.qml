// SerraOS — controles: o cartão atrás de uma lista de aparelhos ou de redes. Rola junto com ela.
import QtQuick

Cartela {
    id: raiz
    property Item lista: null
    property bool folgada: false             // a lista já tem as próprias folgas (a da área de transferência)
    readonly property real cabeca: folgada && lista && lista.headerItem ? lista.headerItem.height : 0
    x: 0
    y: lista ? lista.originY + cabeca : 0
    width: lista ? lista.width - lista.leftMargin - lista.rightMargin : 0
    height: lista ? lista.contentHeight - cabeca + (folgada ? 0 : 4) : 0
    visible: ligado && lista !== null && lista.count > 0
    Troca { de: raiz; target: raiz.folgada ? null : raiz.lista; property: "topMargin"; value: 3 }
    Troca { de: raiz; target: raiz.folgada ? null : raiz.lista; property: "bottomMargin"; value: 10 }
}
