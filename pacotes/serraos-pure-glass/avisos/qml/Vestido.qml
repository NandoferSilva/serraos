// SerraOS — avisos: uma camada dentro do aviso nativo. As peças do Plasma ficam no lugar, ocultas por ligações que se desfazem sozinhas:
// ao sair, cada uma volta ao que era. O tamanho segue pelo layout nativo, então a janela, a pilha e a lista acompanham.
import QtQuick
import QtQuick.Layouts
import org.kde.kirigami as Kirigami
import org.serraos.topo
import org.serraos.painel

Item {
    id: v
    objectName: "serraos-aviso"
    property Item nativo: null
    property var janela: null                    // só nos avisos flutuantes
    property var registro
    property string programa                     // o notifyrc de quem avisou, ou nada
    readonly property var mi: nativo ? nativo.modelInterface : null
    readonly property bool flutuante: janela !== null
    property bool ligado: true
    readonly property bool pronto: !flutuante || vidraca.pronta
    property var nativas: []
    property Item rodape: null
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property Cores cores: Cores { escuro: v.escuro }
    readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)

    Layout.row: 9
    Layout.column: 0
    Layout.columnSpan: nativo ? Math.max(1, nativo.columns) : 1
    Layout.fillWidth: true
    Layout.alignment: Qt.AlignTop
    implicitWidth: 0
    implicitHeight: flutuante ? Math.max(1, Math.ceil(aviso.implicitHeight) - janela.topPadding - janela.bottomPadding) : Math.ceil(aviso.implicitHeight)

    Component.onCompleted: {
        const l = []
        for (const f of nativo.children) {
            if (f === v) continue
            l.push(f)
            if (("sourceComponent" in f) && ("iconContainerItem" in f)) rodape = f
        }
        nativas = l
        situar()
    }
    Instantiator {
        model: v.nativas
        delegate: Binding { required property var modelData; target: modelData; when: v.ligado; property: "visible"; value: false; restoreMode: Binding.RestoreBindingOrValue }
    }
    // o rodapé nativo (ações, miniatura, tarefa) nem chega a ser criado; no lugar dele, o Plasma pergunta a nós se há menu aberto ou arraste
    Binding { target: v.rodape; when: v.ligado && v.rodape !== null; property: "active"; value: false; restoreMode: Binding.RestoreBindingOrValue }
    Item { id: ponte; readonly property bool menuOpen: aviso.menuAberto; readonly property bool dragging: aviso.arrastando }
    Binding { target: v.nativo; when: v.ligado && v.nativo !== null; property: "footer"; value: ponte; restoreMode: Binding.RestoreBindingOrValue }

    // ---- nos flutuantes, o desenho ocupa a janela inteira, e não só o miolo que o Plasma reserva
    property point deslocado: Qt.point(0, 0)
    function situar() { if (flutuante) { const p = v.mapToItem(null, 0, 0); if (p.x !== deslocado.x || p.y !== deslocado.y) deslocado = p } }
    onXChanged: situar()
    onYChanged: situar()
    onWidthChanged: situar()
    Connections { target: v.nativo; function onYChanged() { v.situar() } function onHeightChanged() { Qt.callLater(v.situar) } }
    Connections { target: v.janela; ignoreUnknownSignals: true; function onHeightChanged() { Qt.callLater(v.situar) } function onVisibleChanged() { v.situar() } }

    Vidraca {
        id: vidraca
        raio: Math.round(18 * v.escala)
        vidro: Vidro.desfoque && Vidro.nivel !== "off"
        janela: v.ligado ? v.janela : null
    }
    Fundo { id: fundo; parent: v.flutuante ? v.janela.contentItem : v; visible: v.flutuante && v.ligado; cores: v.cores; raio: vidraca.raio }
    Rectangle {                                  // no histórico, o cartão: por baixo dele o vidro do painel fica tão cheio quanto o do aviso, para o texto pequeno se ler no Alto
        visible: !v.flutuante
        anchors.fill: parent
        radius: 13 * v.escala
        color: Qt.alpha(v.cores.solido, v.cores.opacidade < 1 ? 0.55 : 0)
    }
    Rectangle {
        visible: !v.flutuante
        anchors.fill: parent
        radius: 13 * v.escala
        color: v.cores.cartao
        border.width: 1
        border.color: v.cores.cartaoBorda
    }
    Aviso {
        id: aviso
        x: -v.deslocado.x
        y: -v.deslocado.y
        width: v.flutuante ? v.janela.width : v.width
        height: v.flutuante ? Math.max(implicitHeight, v.janela.height) : implicitHeight
        mi: v.mi
        cores: v.cores
        escala: v.escala
        flutuante: v.flutuante
        raio: vidraca.raio
        programa: v.programa
    }
    function despir() {
        if (!ligado) return
        ligado = false                           // as ligações devolvem cada peça antes de isto sair
        vidraca.largar()
        fundo.parent = v
        visible = false
        destroy()
    }
}
