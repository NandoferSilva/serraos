// A mesma árvore de itens dos painéis do Plasma (ScreenLayoutSelection, PresentationModeItem, DeviceItem), com controles simples. Só para o ensaio local.
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls
import org.serraos.controles
import org.serraos.painel

Rectangle {
    id: cena
    width: 900; height: 900; color: ESC ? "#2b3a48" : "#dfe7ee"
    property int telas: 1
    property color corDoTexto: ESC ? "white" : "black"
    property real pt: 10
    property var roupa: null
    property var roupa2: null
    component Icone: Rectangle { property string source; property bool isMask; implicitWidth: 32; implicitHeight: 32; color: "#4a8ad8" }
    component Ferramenta: ToolButton { font.pointSize: cena.pt }
    property Item applet: Item { property QtObject plasmoid: QtObject { property int connectedOutputCount: cena.telas } }
    ColumnLayout {
        id: painel; x: 10; y: 10; width: 432; height: implicitHeight; spacing: 0
        ColumnLayout {
            id: disposicao
            property var screenLayouts
            Layout.fillWidth: true; spacing: 8
            states: [State { when: cena.telas < 2; PropertyChanges { fila.enabled: false } PropertyChanges { aviso.visible: true } }]
            Label { property int level: 3; Layout.fillWidth: true; text: "Layout de tela"; font.pointSize: cena.pt * 1.2; color: ESC ? "white" : "black" }
            RowLayout {
                id: fila
                readonly property int buttonSize: Math.round((width - spacing * 4) / 5)
                Layout.fillWidth: true; spacing: 4; uniformCellSizes: true
                Repeater {
                    model: [{ action: 1, iconName: "osd-shutd-laptop", label: "Usar apenas tela externa" }, { action: 2, iconName: "osd-shutd-screen", label: "Usar apenas a tela integrada" }, { action: 3, iconName: "osd-duplicate", label: "Espelhar telas" }, { action: 4, iconName: "osd-sbs-left", label: "esq" }, { action: 5, iconName: "osd-sbs-sright", label: "dir" }]
                    Button { required property var modelData; Layout.fillWidth: true; Layout.preferredWidth: 64; Layout.preferredHeight: fila.buttonSize; font.pointSize: cena.pt; display: AbstractButton.IconOnly; text: modelData.label; contentItem: Item { Icone { anchors.centerIn: parent } } }
                }
            }
            Label { id: aviso; Layout.fillWidth: true; Layout.maximumWidth: Math.min(360, implicitWidth); opacity: 0.75; elide: Text.ElideNone; wrapMode: Text.Wrap; font.pointSize: cena.pt * .85; visible: false; text: "Você pode aplicar apenas um layout de tela diferente quando houver mais de uma tela conectada." }
        }
        ColumnLayout {
            Layout.fillWidth: true; Layout.topMargin: 8
            Switch { id: chave; Layout.fillWidth: true; text: "Habilitar modo de apresentação"; font.pointSize: cena.pt }
            Label { Layout.fillWidth: true; wrapMode: Text.Wrap; opacity: 0.75; font.pointSize: cena.pt * .85; text: "Isto irá prevenir que sua tela ou computador seja desligado automaticamente." }
        }
        Item { Layout.fillHeight: true }
    }
    component Unidade: Item {
        id: u
        property string title; property string subtitle; property var defaultActionButtonAction: null
        property real deviceFreeSpace: 0; property real deviceSize: 0; property bool deviceIsBusy: false; property bool isOperationFinished: false; property bool hasMessage: false; property color subtitleColor: "white"
        property string acao: "Montar e abrir"
        property alias botao: b
        width: 416; height: m.height
        ColumnLayout { id: m; width: parent.width; spacing: 0
            RowLayout { Layout.fillWidth: true; Layout.margins: 4; Layout.minimumHeight: b.height
                Icone { }
                ColumnLayout { Layout.fillWidth: true; Layout.alignment: Qt.AlignVCenter; spacing: 0
                    Label { text: u.title; Layout.fillWidth: true; elide: Text.ElideRight; maximumLineCount: 1; font.pointSize: cena.pt; color: ESC ? "white" : "black" }
                    Label { objectName: "escrito"; text: u.subtitle; opacity: color === cena.corDoTexto ? 0.75 : 1; elide: Text.ElideRight; visible: text !== ""; Layout.fillWidth: true; wrapMode: Text.Wrap; font.pointSize: cena.pt * .85; color: cena.corDoTexto }
                }
                Icone { visible: u.deviceIsBusy; property int marca: 0 }
                Ferramenta { id: b; visible: !u.deviceIsBusy && u.acao !== ""; text: u.acao }
                Ferramenta { text: "v"; display: AbstractButton.IconOnly; implicitWidth: 32 }
            }
        }
    }
    Column {
        id: lista; x: 460; y: 20; spacing: 14
        Unidade { id: curta; title: "PENDRIVE" }
        Unidade { id: curtam; title: "PENDRIVE"; acao: "Remover com segurança"; subtitle: "511,0 MiB livres de 511,0 MiB"; deviceSize: 511; deviceFreeSpace: 500 }
        Unidade { id: longa; title: "Fotografias e anotacoes de teste da caminhada na Serra da Mantiqueira" }
        Unidade { id: longam; title: longa.title; acao: "Remover com segurança"; subtitle: "493,0 MiB livres de 900,0 MiB"; deviceSize: 900; deviceFreeSpace: 493 }
        Unidade { id: recusa; title: longa.title; acao: "Remover com segurança"; isOperationFinished: true; hasMessage: true; subtitle: "Um ou mais arquivos deste dispositivo estão abertos dentro do aplicativo \"tail\"."; deviceSize: 900; deviceFreeSpace: 493 }
        Unidade { id: recusac; title: "PENDRIVE"; acao: "Remover com segurança"; isOperationFinished: true; hasMessage: true; subtitle: recusa.subtitle; deviceSize: 900; deviceFreeSpace: 493 }
    }
    Component { id: r; Roupa { } }
    function ligar() { roupa = r.createObject(cena, { qual: "org.kde.kscreen", painel: painel, applet: applet }); roupa2 = r.createObject(cena, { qual: "org.kde.plasma.devicenotifier", painel: lista }) }
    function desligar() { roupa.despir(); roupa.destroy(); roupa2.despir(); roupa2.destroy() }
    function foto(i, p) { if (!i.visible) return ""; let s = p + i.x.toFixed(1) + "," + i.y.toFixed(1) + "," + i.width.toFixed(1) + "," + i.height.toFixed(1) + " " + i.visible + i.opacity + (i.text ?? "") + "\n"; for (const f of i.children) if (f.objectName !== "serraos-traje") s += foto(f, p + " "); return s }
    property var nomes: ({ curta: curta, curtam: curtam, longa: longa, longam: longam, recusa: recusa, recusac: recusac })
    function medidas() { const o = {}; for (const n in nomes) { const u = nomes[n], b = u.botao, t = u.children[0].children[0].children[1].children[0], q = b.mapToItem(u, 0, 0); o[n] = [u.height, q.x, q.y, t.width, t.lineCount, t.truncated] } return o }
    function legenda(u) { return u.children[0].children[0].children[1].children[1].opacity }
    function recusar(u) { u.deviceIsBusy = true; u.subtitle = "Removendo…"; u.deviceIsBusy = false; u.hasMessage = true; u.isOperationFinished = true; u.subtitle = recusa.subtitle }
    function botoes() { return [...fila.children].filter((x) => x instanceof Button) }
}
