// SerraOS — controles: um item de lista dentro de um cartão: o traço fino que o separa do anterior e o recuo até as bordas.
import QtQuick
import QtQuick.Layouts

Traje {
    id: raiz
    property Item item: null                 // aparelho ou rede: item que se expande, numa lista com seções
    readonly property bool mostra: item ? item.ListView.view !== null && item.y > item.ListView.view.originY + 1 && item.ListView.previousSection === item.ListView.section
                                        : alvo !== null && alvo.y > 1
    readonly property Item icone: item ? roupa.achar(item, (x) => ("isMask" in x) && ("source" in x), 4) : null
    readonly property Item linha: icone ? icone.parent : null
    Troca { de: raiz; target: raiz.linha ? raiz.linha.Layout : null; property: "leftMargin"; value: 8 }
    Troca { de: raiz; target: raiz.linha ? raiz.linha.Layout : null; property: "rightMargin"; value: 6 }
    Troca { de: raiz; target: raiz.item ? null : raiz.alvo; property: "rightPadding"; value: 11 }
    x: 12
    y: 0
    width: parent ? parent.width - 24 : 0
    height: 1
    Rectangle { anchors.fill: parent; color: raiz.cores.linha; visible: raiz.mostra }
}
