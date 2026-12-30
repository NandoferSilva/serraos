// SerraOS — controles: o traço fino entre dois itens do mesmo cartão.
import QtQuick

Traje {
    id: raiz
    property real recuo: 12
    property Item item: null                 // item de lista com seções: o traço só entre dois da mesma seção
    readonly property bool mostra: item ? item.ListView.view !== null && item.y > item.ListView.view.originY + 1 && item.ListView.previousSection === item.ListView.section
                                        : alvo !== null && alvo.y > 1
    x: recuo
    y: 0
    width: parent ? parent.width - 2 * recuo : 0
    height: 1
    Rectangle { anchors.fill: parent; color: raiz.cores.linha; visible: raiz.mostra }
}
