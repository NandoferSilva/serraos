// SerraOS — prova 0.6 r6: extremo direito do topo.
//  - Traço fino que mostra a área de trabalho (o "Mostrar área de trabalho" do KWin: o
//    segundo clique devolve só as janelas que ele escondeu; as já minimizadas continuam).
//  - Escolhe branco ou grafite para a região da direita (bandeja + traço) e aplica à bandeja do
//    sistema nativa: cor do texto do tema (os ícones simbólicos seguem) e uma sombra curta.
import QtQuick
import QtQuick.Layouts
import QtQuick.Effects
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.serraos.topo

PlasmoidItem {
    id: raiz

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    toolTipMainText: area.mostrando ? "Restaurar janelas" : "Mostrar área de trabalho"
    toolTipSubText: ""

    readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)
    Layout.minimumWidth: Math.round(26 * escala)
    Layout.preferredWidth: Layout.minimumWidth
    Layout.maximumWidth: Layout.minimumWidth
    Layout.fillHeight: true

    FundoDoPainel {
        id: fundo
        plasmoide: raiz.plasmoid
    }
    AreaDeTrabalho {
        id: area
    }

    readonly property string tinta: fundo.opaco ? "tema" : regiao.tinta
    readonly property color corTinta: tinta === "branco" ? "#FFFFFF"
        : tinta === "grafite" ? (regiao.guarda === "funda" ? "#061422" : "#1C1D20") : Kirigami.Theme.textColor

    // a bandeja do sistema neste painel (procura como o espaçador do Plasma procura a fileira)
    property Item bandeja: null
    function acharBandeja() {
        let p = raiz.parent
        while (p && !(p instanceof GridLayout)) {
            p = p.parent
        }
        if (!p) {
            return
        }
        for (const filho of p.children) {
            if (filho.applet && filho.applet.plasmoid && filho.applet.plasmoid.pluginName === "org.kde.plasma.systemtray") {
                bandeja = filho.applet
                return
            }
        }
    }
    Timer {
        id: procurar
        interval: 500
        repeat: true
        running: raiz.bandeja === null
        onTriggered: raiz.acharBandeja()
    }

    Regiao {
        id: regiao
        alvo: raiz
        extra: raiz.bandeja
        recuo: 6
        limite: 3   // símbolos essenciais
    }

    Component {
        id: sombraBranca
        MultiEffect {
            autoPaddingEnabled: true
            shadowEnabled: true
            blurMax: 4
            shadowBlur: 0.2
            shadowVerticalOffset: 1
            shadowColor: Qt.rgba(2 / 255, 14 / 255, 28 / 255, 0.61)
        }
    }
    Component {
        id: sombraGrafite
        MultiEffect {
            autoPaddingEnabled: true
            shadowEnabled: true
            blurMax: 4
            shadowBlur: 0.11
            shadowVerticalOffset: 0.6
            shadowColor: Qt.rgba(1, 1, 1, 0.39)
        }
    }
    // Ícones da bandeja: a cor vai em cada Kirigami.Icon (propriedade "color"). O KDE só
    // recolore os ícones simbólicos (os de folha de estilo, como os do Breeze); os ícones
    // coloridos de terceiros continuam como são.
    function pintar(item, cor, restaurar) {
        if (!item) {
            return
        }
        const filhos = item.children
        for (let i = 0; i < filhos.length; ++i) {
            const f = filhos[i]
            if (("isMask" in f) && ("source" in f) && ("color" in f)) {
                f.color = restaurar ? "transparent" : cor
            }
            pintar(f, cor, restaurar)
        }
    }
    function tingirBandeja() {
        if (!bandeja) {
            return
        }
        if (tinta === "tema") {
            pintar(bandeja, corTinta, true)
            bandeja.layer.enabled = false
            return
        }
        pintar(bandeja, corTinta, false)
        bandeja.layer.effect = tinta === "branco" ? sombraBranca : sombraGrafite
        bandeja.layer.enabled = true
    }
    Timer {
        id: repintar
        interval: 200
        onTriggered: raiz.tingirBandeja()
    }
    Connections {
        target: raiz.bandeja
        ignoreUnknownSignals: true
        function onWidthChanged() { repintar.restart() }
        function onImplicitWidthChanged() { repintar.restart() }
    }
    onCorTintaChanged: tingirBandeja()
    onTintaChanged: tingirBandeja()
    onBandejaChanged: repintar.restart()
    Component.onDestruction: {
        if (bandeja) {
            pintar(bandeja, corTinta, true)
            bandeja.layer.enabled = false
        }
    }

    fullRepresentation: MouseArea {
        id: botao
        anchors.fill: parent
        hoverEnabled: true
        activeFocusOnTab: true
        Accessible.role: Accessible.Button
        Accessible.name: area.mostrando ? "Restaurar janelas" : "Mostrar área de trabalho"
        onClicked: area.alternar()
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                area.alternar()
                e.accepted = true
            }
        }
        readonly property bool aceso: botao.containsMouse || area.mostrando || botao.activeFocus

        Rectangle {
            id: traco
            anchors.centerIn: parent
            width: botao.aceso ? 4 : 2
            height: Math.round((botao.aceso ? 22 : 18) * raiz.escala)
            radius: 4
            color: raiz.corTinta
            opacity: botao.aceso ? 1 : 0.77
            visible: raiz.tinta === "tema"
        }
        MultiEffect {
            anchors.fill: traco
            source: traco
            visible: raiz.tinta !== "tema"
            opacity: traco.opacity
            autoPaddingEnabled: true
            shadowEnabled: true
            blurMax: 4
            shadowBlur: raiz.tinta === "branco" ? 0.2 : 0.11
            shadowVerticalOffset: raiz.tinta === "branco" ? 1 : 0.6
            shadowColor: raiz.tinta === "branco" ? Qt.rgba(2 / 255, 14 / 255, 28 / 255, 0.61) : Qt.rgba(1, 1, 1, 0.39)
        }
    }
}
