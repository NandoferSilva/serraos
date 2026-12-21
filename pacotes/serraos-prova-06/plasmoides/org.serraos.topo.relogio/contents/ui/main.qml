// SerraOS — prova 0.6 r6: hora em uma linha, no centro físico da tela (x = metade da tela,
// qualquer que seja a largura da bandeja ou do clima). Ocupa o meio do painel e desenha a hora
// na posição exata; só a área da hora responde ao mouse. Data ao apontar, calendário ao clicar.
// Atualiza uma vez por minuto, no virar do minuto.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PlasmaComponents3
import org.kde.plasma.extras as PlasmaExtras
import org.kde.plasma.workspace.calendar as PlasmaCalendar
import org.kde.kirigami as Kirigami
import org.serraos.topo

PlasmoidItem {
    id: raiz

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: compactRepresentation
    toolTipMainText: ""
    toolTipSubText: ""
    Layout.fillWidth: true
    Layout.fillHeight: true

    FundoDoPainel {
        id: fundo
        plasmoide: raiz.plasmoid
    }

    property date agora: new Date()
    Timer {
        id: tique
        running: true
        interval: 1000
        onTriggered: {
            raiz.agora = new Date()
            interval = 60000 - (raiz.agora.getSeconds() * 1000 + raiz.agora.getMilliseconds()) + 50
            start()
        }
    }
    readonly property string hora: Qt.formatTime(agora, Qt.locale().timeFormat(Locale.ShortFormat).indexOf("AP") >= 0 ? "h:mm AP" : "HH:mm")
    readonly property string dataTexto: {
        const t = agora.toLocaleDateString(Qt.locale(), "dddd, d 'de' MMMM 'de' yyyy")
        return t.charAt(0).toUpperCase() + t.slice(1)
    }

    compactRepresentation: Item {
        id: compacto

        readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)
        readonly property string tinta: fundo.opaco ? "tema" : regiao.tinta
        // centro da tela nas coordenadas deste item
        property real centro: width / 2

        Layout.fillWidth: true
        Layout.fillHeight: true
        Layout.minimumWidth: area.width

        function recentrar() {
            const j = Window.window
            if (!j) {
                return
            }
            const p = compacto.mapToItem(null, 0, 0)
            centro = (Screen.virtualX + Screen.width / 2) - (j.x + p.x)
        }
        Timer {
            id: esperaCentro
            interval: 0
            onTriggered: compacto.recentrar()
        }
        property var ligados: []
        Component.onCompleted: {
            let p = compacto
            for (let i = 0; p && i < 6; ++i, p = p.parent) {
                p.xChanged.connect(esperaCentro.restart)
                p.widthChanged.connect(esperaCentro.restart)
            }
            esperaCentro.restart()
        }
        readonly property var janela: Window.window
        Connections {
            target: compacto.janela
            ignoreUnknownSignals: true
            function onWidthChanged() { esperaCentro.restart() }
            function onXChanged() { esperaCentro.restart() }
        }

        MouseArea {
            id: area
            x: Math.round(compacto.centro - width / 2)
            anchors.verticalCenter: parent.verticalCenter
            width: Math.round(texto.implicitWidth + 22 * compacto.escala)
            height: Math.min(compacto.height, Math.round(30 * compacto.escala))
            hoverEnabled: true
            activeFocusOnTab: true
            Accessible.role: Accessible.Button
            Accessible.name: "Hora: " + raiz.hora + ". " + raiz.dataTexto
            onClicked: raiz.expanded = !raiz.expanded
            Keys.onPressed: (e) => {
                if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                    raiz.expanded = !raiz.expanded
                    e.accepted = true
                }
            }

            Rectangle {
                anchors.fill: parent
                radius: 8
                color: compacto.tinta === "branco" ? Qt.rgba(21 / 255, 30 / 255, 50 / 255, 0.21)
                     : compacto.tinta === "grafite" ? Qt.rgba(1, 1, 1, 0.25)
                     : Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.12)
                visible: area.containsMouse || raiz.expanded
            }
            TextoTopo {
                id: texto
                anchors.centerIn: parent
                texto: raiz.hora
                tinta: compacto.tinta
                guarda: regiao.guarda
            }
            PlasmaCore.ToolTipArea {
                anchors.fill: parent
                mainText: raiz.dataTexto
                active: !raiz.expanded
            }
            Foco {
                alvo: area
                cor: compacto.tinta === "branco" ? "white" : compacto.tinta === "grafite" ? "#1C1D20" : Kirigami.Theme.focusColor
            }
        }

        Regiao {
            id: regiao
            alvo: texto
            recuo: 0
        }
    }

    fullRepresentation: PlasmaExtras.Representation {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 20
        Layout.preferredHeight: Kirigami.Units.gridUnit * 20
        Layout.minimumWidth: Layout.preferredWidth
        Layout.minimumHeight: Layout.preferredHeight
        header: PlasmaExtras.PlasmoidHeading {
            PlasmaExtras.Heading {
                anchors.centerIn: parent
                level: 3
                text: raiz.dataTexto
            }
        }
        PlasmaCalendar.MonthView {
            anchors.fill: parent
            anchors.margins: Kirigami.Units.smallSpacing
            today: raiz.agora
            showWeekNumbers: false
        }
    }
}
