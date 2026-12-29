import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import QtQuick.Templates as T
import org.kde.kirigami as Kirigami
import org.serraos.topo
import org.serraos.avisos
import plasma.applet.org.kde.plasma.notifications as N

Item {
    id: raiz
    width: 10; height: 10
    property var tema: Kirigami.Theme
    property var vidro: Vidro
    property var glob: N.Globals
    property var arraste: N.DragHelper
    property var lig: carga.item
    property alias carregada: carga.active
    Loader { id: carga; active: true; sourceComponent: Component { Ligacao { } } }
    component Base: GridLayout {
        id: base
        property Interface modelInterface: Interface { }
        property Item body: corpo; property Item icon: ic; property Item footer: pe.item as Item
        readonly property bool menuOpen: Boolean(footer?.menuOpen); readonly property bool dragging: Boolean(footer?.dragging)
        rowSpacing: 0; columnSpacing: 4; columns: 3
        Text { objectName: "nativoTitulo"; Layout.row: 0; Layout.columnSpan: 3; text: base.modelInterface.summary; visible: text !== "" }
        Text { id: corpo; Layout.row: 1; Layout.fillWidth: true; text: base.modelInterface.body; visible: base.modelInterface.body.length > 0; height: 60 }
        Rectangle { id: ic; Layout.row: 1; Layout.column: 1; implicitWidth: 48; implicitHeight: 48; visible: true }
        Loader { id: pe; property Item iconContainerItem: ic; Layout.row: 4; Layout.columnSpan: 2; active: true; visible: active && sourceComponent !== null; sourceComponent: Component { Rectangle { implicitWidth: 100; implicitHeight: 30; property bool menuOpen: false; property bool dragging: false } } }
    }
    Component { id: janelaComp
        Window {
            id: w
            property var modelInterface: ni.modelInterface
            property var nativo: ni
            property alias pairando: ml.containsMouse
            readonly property real leftPadding: 8; readonly property real topPadding: 8; readonly property real rightPadding: 8; readonly property real bottomPadding: 8
            property Item mainItem: principal
            color: raiz.papel; flags: Qt.FramelessWindowHint
            width: N.Globals.popupWidth + 16; height: principal.implicitHeight + 16
            Item { id: principal; x: 8; y: 8; width: N.Globals.popupWidth; height: w.height - 16; implicitHeight: ni.implicitHeight
                HoverHandler { id: ml; property bool containsMouse: hovered }
                T.SwipeDelegate { anchors.fill: parent; anchors.topMargin: -8; swipe.enabled: false
                    TapHandler { acceptedButtons: ni.modelInterface.hasDefaultAction ? Qt.LeftButton | Qt.MiddleButton : Qt.MiddleButton; onTapped: (p, b) => { if (b === Qt.MiddleButton) ni.modelInterface.closeClicked(); else ni.modelInterface.defaultActionInvoked() } }
                    contentItem: Base { id: ni; modelInterface.onBodyClicked: if (modelInterface.hasDefaultAction) modelInterface.defaultActionInvoked() } } }
        } }
    property color papel: "#6d7f86"
    Component { id: tarefaComp; QtObject { property var effectiveDestUrl: ""; property int totalFiles: 32; property int processedFiles: 23; property real totalBytes: 314572800; property real processedBytes: 226492416; property real speed: 6291456; property bool hasDetails: true; property string descriptionLabel1: "Origem"; property string descriptionValue1: "/home/teste/Downloads/fotos-da-serra"; property string descriptionLabel2: "Destino"; property string descriptionValue2: "/home/teste/Imagens" } }
    function aviso(p) { const w = janelaComp.createObject(null); for (const k in p) w.modelInterface[k] = p[k]; N.Globals.popupInstantiator.l = N.Globals.popupInstantiator.l.concat([w]); w.visible = true; N.Globals.popupInstantiator.objectAdded(0, w); return w }
    function tarefa(p) { const d = tarefaComp.createObject(raiz); return aviso(Object.assign({ notificationType: 2, jobState: 1, percentage: 72, suspendable: true, killable: true, jobDetails: d, applicationName: "Dolphin", summary: "Copiando", body: "32 arquivos para “Imagens”", closable: false, dismissable: true }, p)) }
    // ---- o histórico: a mesma forma da lista do Plasma
    property Item mini: Item { property Item fullRepresentationItem: null; property bool expanded: false }
    property Item bandejaS: Item { property rect availableScreenRect: Qt.rect(0, 40, 2560, 1300); Item { objectName: "moldura"; property rect areaUtil; property string qual: "org.kde.plasma.notifications"; readonly property var comLista: ["org.kde.plasma.bluetooth"]; property var lembradas: ({}); property int medidas: 0; function medir() { } function agendar() { medidas++ } } }
    ListModel { id: linhas }
    property alias linhas: linhas
    Component { id: histComp
        Window { id: hw; width: 448; height: 640; color: raiz.papel
            property var lista: li
            Item { anchors.fill: parent; anchors.margins: 8
                ListView { id: li; anchors.fill: parent; model: linhas; spacing: 4
                    section.property: "app"; section.delegate: Item { width: li.width; height: y > 0 ? 8 : 0; Rectangle { property string imagePath: "widgets/line"; anchors.left: parent.left; anchors.right: parent.right; height: 1 } }
                    delegate: T.SwipeDelegate { id: dl; width: li.width; required property int index; required property var model; signal dismissRequested; leftPadding: 8; rightPadding: 8; implicitHeight: contentItem.implicitHeight; swipe.enabled: false
                        contentItem: Loader { sourceComponent: dl.model.grupo ? cg : ci; onLoaded: item.modelInterface.inHistory = true
                            Component { id: ci; Base { modelInterface.summary: dl.model.titulo; modelInterface.applicationName: dl.model.app; modelInterface.inGroup: dl.model.dentro } }
                            Component { id: cg; RowLayout { property Interface modelInterface: Interface { applicationName: dl.model.app }
                                property string closeButtonTooltip: "Fechar grupo"; Text { text: "nativo"; Layout.fillWidth: true } } } } } } } } }
    property var janelaH
    function historico() { const h = histComp.createObject(null); janelaH = h; h.visible = true; mini.fullRepresentationItem = h.contentItem; mini.expanded = true; carga.item.mini = mini; carga.item.serraos = bandejaS; return h }
    function limpar() { const c = Registro.chamadas; Registro.chamadas = []; return c.join(" | ") }
}
