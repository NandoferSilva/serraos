// imitação da estrutura dos painéis nativos, só com as peças públicas do Qt: serve para ver se os trajes entram, desenham e saem
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls.Basic as B
import QtQuick.Templates as T
import org.serraos.controles
Rectangle {
    id: cena
    width: 432; height: 760; color: escuro ? Qt.rgba(102/255, 112/255, 120/255, 1) : "#dfe6ea"      // escuro: o vidro Alto sobre branco puro
    property bool escuro: ESC
    property alias painel: painel
    property alias barra: barra; property alias estranha: estranha; property alias chave: chave; property alias abas: abas; property alias lista2: bt
    property var roupa: null
    Component { id: rc; Roupa { } }
    function ligar(q) { roupa = rc.createObject(cena, { qual: q, painel: painel }) }
    function desligar() { roupa.despir(); roupa.destroy(); roupa = null }
    function conta(i) { let n = i.objectName === "serraos-traje" ? 1 : 0; for (const f of i.children) n += conta(f); return n }
    function foto(i, pre) { let s = pre + [String(i).split("_QML")[0].split("(")[0], i.x.toFixed(1), i.y.toFixed(1), i.width.toFixed(1), i.height.toFixed(1), i.opacity, i.visible].join(","); if ("font" in i) s += "," + i.font.weight; if ("topPadding" in i) s += "," + i.topPadding + "," + i.leftPadding; if (i.Layout) s += "," + [i.Layout.leftMargin, i.Layout.topMargin, i.Layout.fillWidth].join("/"); for (const f of i.children) if (f.objectName !== "serraos-traje") s += "\n" + foto(f, pre + " "); return s }
    component Rotulo: Item { id: rt; property alias label: l; property real leftPadding: 0; property real rightPadding: 0; property string text; implicitHeight: 16; implicitWidth: l.implicitWidth + leftPadding + rightPadding; Text { id: l; x: rt.leftPadding; width: rt.width - rt.leftPadding - rt.rightPadding; text: rt.text; elide: Text.ElideRight } }
    component Titulo: T.ItemDelegate { property alias label: th.text; background: null; implicitHeight: 16 + topPadding; topPadding: 6; leftPadding: 8; contentItem: RowLayout { Text { id: hh; text: th.text; opacity: 0.75; elide: Text.ElideRight; readonly property string xx: th.text } Rectangle { property string elementId: "horizontal-line"; Layout.fillWidth: true; height: 1; color: "gray" } } id: th }
    component Aparelho: T.ItemDelegate { id: ap; required property int index; property bool isStream: false; property string fullNameToShowOnHover; width: ListView.view.width; implicitHeight: 68; padding: 6; background: Rectangle { visible: false }
        contentItem: ColumnLayout { B.RadioButton { text: "Aparelho " + ap.index; checked: ap.index === 1; padding: 0; contentItem: Rotulo { text: "Aparelho " + ap.index; leftPadding: 24 } } RowLayout { B.Slider { Layout.fillWidth: true; value: 0.4 } Text { text: "40%" } B.ToolButton { text: "Testar"; flat: false } } } }
    component Realce: Item { property bool hovered: true; property bool pressed: false; property var marginHints: null; Rectangle { property string imagePath: "x"; anchors.fill: parent; color: "#88aa8800" } }
    component Duas: B.ScrollView { property var upperModel: 3; property var lowerModel: 1; property Component upperDelegate: null
        contentItem: Flickable { contentHeight: col.implicitHeight; ColumnLayout { id: col; width: parent.width; spacing: 0
            Titulo { label: "Saídas"; Layout.fillWidth: true } ListView { id: u; Layout.fillWidth: true; implicitHeight: contentHeight; model: 3; delegate: Aparelho { } highlight: Realce { } currentIndex: 1; Component.onCompleted: cena.us_ = u }
            Item { Layout.fillWidth: true; implicitHeight: 1; visible: false } Titulo { label: "Entradas"; Layout.fillWidth: true } ListView { Layout.fillWidth: true; implicitHeight: contentHeight; model: 1; delegate: Aparelho { } } } } }
    property var us_: null
    property Item us: us_
    T.Page {
        id: painel
        anchors.fill: parent
        header: T.ToolBar { property alias onSwitch: chave; implicitHeight: hc.implicitHeight; leftPadding: 4; contentItem: ColumnLayout { id: hc
            RowLayout { Layout.fillWidth: true; B.Switch { id: chave; text: "Habilitar"; checked: true; padding: 0; contentItem: Rotulo { text: "Habilitar"; leftPadding: 44 } } Item { Layout.fillWidth: true } }
            B.TabBar { id: abas; Layout.fillWidth: true; B.TabButton { text: "Um"; contentItem: Rotulo { text: "Um" } } B.TabButton { text: "Dois"; contentItem: Rotulo { text: "Dois" } } }
            B.TextField { Layout.fillWidth: true; placeholderText: "Buscar" } } }
        // o aviso do Kirigami, com as mesmas peças públicas
        footer: T.ToolBar { implicitHeight: fc.implicitHeight; contentItem: ColumnLayout { id: fc; spacing: 0
            T.Control { id: av; Layout.fillWidth: true; Layout.margins: 4; property bool showCloseButton: true; property var actions: []; property int type: 2; leftPadding: 5; rightPadding: 5; topPadding: 5; bottomPadding: 5
                implicitHeight: lb.implicitHeight + topPadding + bottomPadding
                background: Rectangle { color: "#4d2f14"; border.color: "orange"; radius: 5 }
                contentItem: Item { Rectangle { id: ic; property bool isMask: false; property string source: "emblem-warning"; x: 4; y: 4; width: 22; height: 22; color: "orange" }
                    TextEdit { id: lb; x: 34; width: parent.width - 34 - 36; wrapMode: TextEdit.WordWrap; readOnly: true; font.pointSize: 10; text: "O uso prolongado deste recurso danificará os alto-falantes do dispositivo. Use-o apenas temporariamente para tornar a mídia silenciosa audível." }
                    B.ToolButton { text: "Fechar"; display: T.AbstractButton.IconOnly; contentItem: Item { } background: Rectangle { color: "red" } width: 28; height: 28; anchors.right: parent.right; anchors.verticalCenter: parent.verticalCenter } } }
            B.Switch { Layout.fillWidth: true; Layout.margins: 4; text: "Aumentar o volume máximo"; checked: true; padding: 0; contentItem: Rotulo { text: "Aumentar o volume máximo"; leftPadding: 44 } } } }
        ColumnLayout { anchors.fill: parent
            Duas { Layout.fillWidth: true; Layout.preferredHeight: 380 }
            T.Slider { id: estranha; Layout.fillWidth: true; implicitHeight: 14; value: 0.3; background: Rectangle { height: 4; color: "gray" } }      // sem o botão: não é reconhecida e fica nativa
            B.Slider { id: barra; Layout.fillWidth: true; value: 0.7 }
            ListView { id: bt; Layout.fillWidth: true; Layout.fillHeight: true; clip: true; leftMargin: 8; rightMargin: 8; model: ListModel { ListElement { Section: "A"; n: "x" } ListElement { Section: "A"; n: "y" } } section.property: "Section"; section.delegate: Titulo { required property string section; label: section; width: 300 }
                highlight: Realce { }
                delegate: Item { required property int index; property string subtitle: "s"; property var defaultActionButtonAction: null; width: 400; height: 40; Text { text: "legenda nativa"; elide: Text.ElideRight; opacity: 0.75; x: 14; y: 14; color: cena.escuro ? "#f3f7fc" : "#172635" } B.ToolButton { text: "Conectar"; anchors.right: parent.right } } }
        }
    }
}
