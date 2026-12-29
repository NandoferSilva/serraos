import QtQuick
import QtQuick.Window
import org.kde.kirigami as Kirigami
import org.serraos.topo
import org.serraos.indicadores
Item {
    id: raiz
    property var passos: []
    property var tema: Kirigami.Theme
    property var vidro: Vidro
    property var nat: Nativo
    property alias lig: carga.item
    property var win: null
    property int nasceram: 0
    // cópia fiel do Osd.qml do Plasma 6.8.4, no que importa aqui
    Component { id: osd
        Window {
            id: w
            property real leftPadding: 8; property real topPadding: 8; property real rightPadding: 8; property real bottomPadding: 8
            property Item mainItem: nativo
            property alias timeout: nativo.timeout; property alias osdValue: nativo.osdValue; property alias osdMaxValue: nativo.osdMaxValue
            property alias osdAdditionalText: nativo.osdAdditionalText; property alias icon: nativo.icon; property alias showingProgress: nativo.showingProgress
            color: raiz.papel; flags: Qt.FramelessWindowHint
            width: Math.max(Math.min(1280, mainItem.implicitWidth), Kirigami.Units.gridUnit * 15) + leftPadding + rightPadding
            height: mainItem.implicitHeight + topPadding + bottomPadding
            property Item anterior: null
            function por() { if (anterior && anterior !== mainItem) anterior.parent = null; anterior = mainItem; mainItem.parent = contentItem; mainItem.x = leftPadding; mainItem.y = topPadding; mainItem.width = Qt.binding(() => w.width - 16); mainItem.height = Qt.binding(() => w.height - 16) }
            onMainItemChanged: por(); Component.onCompleted: por()
            Rectangle { objectName: "nativo"; anchors.fill: parent; radius: 20; color: "#445" }
            Item { id: nativo; objectName: "OsdItem"; property int timeout: 1800; property var osdValue; property int osdMaxValue: 100; property string osdAdditionalText; property string icon; property bool showingProgress; implicitWidth: 200; implicitHeight: 40 }
        }
    }
    property color papel: "#6d7f86"
    function nascer() { win = osd.createObject(null); Nativo.j = win; nasceram++; return win }
    Loader { id: carga; active: true; sourceComponent: Component { Ligacao { ligado: raiz.usar; somMudo: "Sem áudio"; micMudo: "Sem som" } } }
    property alias carregada: carga.active
    property bool usar: true
    Connections { target: carga.item ? carga.item.leitura : null; function onAtualChanged() { const a = carga.item.leitura.atual; raiz.passos.push(a.forma === "nada" ? "-" : a.tipo + ":" + (a.simbolo || "[" + a.icone + "]") + ":" + (a.forma === "barra" ? a.numero + (a.mudo ? "(" + a.nivel + ")" : "") + (a.alerta ? "!" + a.alerta : "") : a.texto)) } }
    function limpar() { const p = passos.join(" > "); passos = []; return p }
}
