// SerraOS — prova 0.6 r6: lançador como primeiro elemento da Dock (SVG aprovado da r2).
// Declara-se "lançador de aplicativos" (org.kde.plasma.launchermenu): o Plasma o aciona pela
// tecla Super sozinha, como antes fazia com o símbolo do topo. Um acionamento por gesto.
// Também desenha o vidro da Dock pela preferência do usuário (prova): o contêiner da Dock
// passa a "sem fundo" e este miniaplicativo põe, atrás dos ícones, um retângulo de raio 20 com
// o preenchimento do nível escolhido e pede ao KWin o desfoque só nessa área.
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.kde.plasma.workspace.dbus as DBus
import org.serraos.topo

PlasmoidItem {
    id: raiz

    preferredRepresentation: fullRepresentation
    toolTipMainText: "Central de Aplicativos"
    toolTipSubText: "Clique ou tecla Super"

    Plasmoid.icon: "serraos-aplicativos"
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    Plasmoid.onActivated: raiz.alternar()

    readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)
    // referência QHD: ícones de 44 px a cada 60 px
    Layout.minimumWidth: 60
    Layout.preferredWidth: 60
    Layout.maximumWidth: 60
    Layout.fillHeight: true

    function alternar() {
        DBus.SessionBus.asyncCall({
            "service": "org.serraos.Central",
            "path": "/Central",
            "iface": "org.serraos.Central",
            "member": "Alternar"
        })
    }

    MouseArea {
        id: area
        anchors.fill: parent
        activeFocusOnTab: true
        hoverEnabled: true
        onClicked: Plasmoid.activated()
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                Plasmoid.activated()
                e.accepted = true
            }
        }
        Accessible.name: "Central de Aplicativos"
        Accessible.role: Accessible.Button
        Accessible.onPressAction: Plasmoid.activated()

        Rectangle {
            anchors.centerIn: parent
            width: 60
            height: Math.min(parent.height, 60)
            radius: 14
            color: Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.10)
            visible: area.containsMouse
        }
        // r7: sem arredondar para os tamanhos-padrão de ícone (o Kirigami.Icon, por padrão,
        // levava 44 → 32 px). [Dock] TamanhoLancador em serraos-topo-livrerc (padrão 44) para
        // comparar 32/40/44; a célula e a área de clique continuam 60 px.
        Kirigami.Icon {
            anchors.centerIn: parent
            width: Vidro.tamanhoLancador
            height: Vidro.tamanhoLancador
            roundToIconSize: false
            source: Plasmoid.icon
            active: area.containsMouse
        }
    }

    // ---- vidro da Dock (prova) ----
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property bool encostada: (Plasmoid.containmentDisplayHints & PlasmaCore.Types.ContainmentPrefersOpaqueBackground) !== 0
    // níveis experimentais da Dock (roteiro r6): claro 0/24/36/42 %, escuro 0/20/28/32 %
    readonly property var tabela: ({ claro: { off: 0, low: 24, medium: 36, high: 42 }, escuro: { off: 0, low: 20, medium: 28, high: 32 } })
    readonly property real transparencia: (tabela[escuro ? "escuro" : "claro"][Vidro.nivel] || 0) / 100
    readonly property bool comVidro: Vidro.proprio && Vidro.desfoque && transparencia > 0 && !encostada

    property Item conteiner: null
    property Item fundoDock: null
    // O item do contêiner (o painel da Dock) só fica acima do miniaplicativo depois que o
    // Plasma o encaixa no layout, então a busca se repete até achar (no máximo ~10 s).
    function acharConteiner() {
        let p = raiz.parent
        let profundidade = 0
        while (p) {
            if (p.plasmoid && p.plasmoid.isContainment) {
                conteiner = p
                console.warn("serraos-prova-06: vidro da Dock no contêiner", p, "a", profundidade, "níveis")
                return true
            }
            p = p.parent
            ++profundidade
        }
        return false
    }
    Timer {
        id: procurar
        interval: 250
        repeat: true
        property int tentativas: 0
        onTriggered: {
            if (raiz.acharConteiner() || ++tentativas > 40) {
                stop()
                if (!raiz.conteiner) {
                    console.warn("serraos-prova-06: contêiner da Dock não encontrado; a Dock fica com o fundo nativo")
                }
            }
        }
    }
    onParentChanged: if (!conteiner) procurar.restart()
    Component {
        id: fundoComponente
        Rectangle {
            z: -1000
            anchors.fill: parent
            radius: 20
            color: raiz.comVidro
                ? (raiz.escuro ? Qt.rgba(24 / 255, 40 / 255, 50 / 255, 1 - raiz.transparencia) : Qt.rgba(240 / 255, 244 / 255, 247 / 255, 1 - raiz.transparencia))
                : (raiz.escuro ? "#202B34" : "#F5F7F9")
            border.width: 1
            border.color: raiz.escuro ? Qt.rgba(1, 1, 1, 0.15) : Qt.rgba(23 / 255, 41 / 255, 60 / 255, 0.14)
        }
    }
    function aplicarVidro() {
        if (!conteiner) {
            return
        }
        const c = Plasmoid.containment
        if (!Vidro.proprio) {
            if (fundoDock) {
                fundoDock.destroy()
                fundoDock = null
            }
            if (c && c.backgroundHints !== PlasmaCore.Types.StandardBackground) c.backgroundHints = PlasmaCore.Types.StandardBackground
            Ajustes.desfoque(conteiner, Qt.rect(0, 0, 0, 0), 0, false)
            return
        }
        if (c && c.backgroundHints !== PlasmaCore.Types.NoBackground) c.backgroundHints = PlasmaCore.Types.NoBackground
        if (!fundoDock) {
            fundoDock = fundoComponente.createObject(conteiner)
        }
        const p = conteiner.mapToItem(null, 0, 0)
        Ajustes.desfoque(conteiner, Qt.rect(p.x, p.y, conteiner.width, conteiner.height), 20, comVidro)
    }
    Timer {
        id: reaplicar
        interval: 50
        onTriggered: raiz.aplicarVidro()
    }
    onComVidroChanged: reaplicar.restart()
    onConteinerChanged: reaplicar.restart()
    Connections {
        target: Vidro
        function onMudou() { reaplicar.restart() }
    }
    Connections {
        target: raiz.conteiner
        ignoreUnknownSignals: true
        function onWidthChanged() { reaplicar.restart() }
        function onHeightChanged() { reaplicar.restart() }
        function onXChanged() { reaplicar.restart() }
        function onYChanged() { reaplicar.restart() }
    }
    Component.onCompleted: {
        if (!acharConteiner()) {
            procurar.start()
        }
        reaplicar.restart()
    }
}
