// SerraOS — prova 0.6 r7: hora em uma linha, no centro do painel (espaçadores nativos dos dois
// lados). Só o botão da hora responde ao mouse. Data ao apontar, calendário ao clicar, ancorado
// na hora. Atualiza uma vez por minuto, no virar do minuto.
import QtQuick
import QtQuick.Layouts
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

    readonly property bool usaAmPm: Qt.locale().timeFormat(Locale.ShortFormat).indexOf("AP") >= 0
    // [Teste] Hora em serraos-topo-livrerc simula os algarismos sem mexer no relógio do sistema
    readonly property string horaMostrada: Paisagem.horaTeste !== "" ? Paisagem.horaTeste : hora

    // r7: o miniaplicativo tem a largura do botão da hora; os dois espaçadores nativos do painel
    // (modo "ótimo") centralizam o botão no painel. Assim o realce de "aberto", a âncora do
    // calendário e a área de clique ficam só na hora.
    compactRepresentation: MouseArea {
        id: compacto

        readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
        readonly property string tinta: fundo.opaco ? "tema" : regiao.tinta

        Layout.minimumWidth: Math.round(texto.implicitWidth + 22 * escala)
        Layout.preferredWidth: Layout.minimumWidth
        Layout.maximumWidth: Layout.minimumWidth
        Layout.fillHeight: true

        hoverEnabled: true
        activeFocusOnTab: true
        Accessible.role: Accessible.Button
        Accessible.name: "Hora: " + raiz.horaMostrada + ". " + raiz.dataTexto
        onClicked: raiz.expanded = !raiz.expanded
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                raiz.expanded = !raiz.expanded
                e.accepted = true
            }
        }

        Rectangle {
            anchors.centerIn: parent
            width: parent.width
            height: Math.min(parent.height, Math.round(30 * compacto.escala))
            radius: 8
            color: compacto.tinta === "branco" ? Qt.rgba(21 / 255, 30 / 255, 50 / 255, 0.21)
                 : compacto.tinta === "grafite" ? Qt.rgba(1, 1, 1, 0.25)
                 : Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.12)
            visible: compacto.containsMouse || raiz.expanded
        }
        TextoTopo {
            id: texto
            anchors.centerIn: parent
            texto: raiz.horaMostrada
            modelo: raiz.usaAmPm ? "88:88 AM" : "88:88"
            tinta: compacto.tinta
            cor: regiao.cor
            acabamento: regiao.acabamento
            corBorda: regiao.corBorda
            opacidadeBorda: regiao.opacidadeBorda
        }
        PlasmaCore.ToolTipArea {
            anchors.fill: parent
            mainText: raiz.dataTexto
            active: !raiz.expanded
        }
        Foco {
            alvo: compacto
            cor: compacto.tinta === "branco" ? "white" : compacto.tinta === "grafite" ? "#1C1D20" : Kirigami.Theme.focusColor
        }

        Regiao {
            id: regiao
            grupo: "hora"
            alvo: compacto
            celulas: function () { return texto.celulas(4.5, "hora") }
        }
        Connections {
            target: texto
            function onImplicitWidthChanged() { regiao.agendar() }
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
