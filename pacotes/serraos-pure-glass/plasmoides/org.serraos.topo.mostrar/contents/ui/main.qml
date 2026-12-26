// SerraOS — Pure Glass 0.6 · r7: extremo direito do topo.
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

    readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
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
    readonly property color corTinta: tinta === "tema" ? Kirigami.Theme.textColor : regiao.cor
    readonly property bool comBorda: tinta !== "tema" && regiao.acabamento === "borda" && regiao.opacidadeBorda > 0 && !Paisagem.semEfeitos
    readonly property bool bordaClara: Kirigami.ColorUtils.brightnessForColor(regiao.corBorda) === Kirigami.ColorUtils.Light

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

    // ícones visíveis da bandeja (a medida do grupo); só os simbólicos mudam de cor
    property var simbolos: []
    // r10: símbolos aprovados por cima dos nativos (um por ícone; ver SimboloTopo.qml)
    property var trocas: []
    Component {
        id: trocaComponente
        SimboloTopo {
            cor: raiz.corTinta
            escala: raiz.escala
            onUsadoChanged: repintar.restart()
        }
    }
    function trocaDe(icone) {
        for (const t of trocas) {
            if (t && t.icone === icone) {
                return t
            }
        }
        return null
    }
    function delegadoDe(item) {
        for (let p = item, i = 0; p && i < 8; ++i, p = p.parent) {
            if (("itemId" in p) && ("model" in p)) {
                return p
            }
        }
        return null
    }
    // todos os ícones da bandeja, também os que estão transparentes agora (a seta tem dois
    // desenhos que se alternam)
    function juntarIcones(item, lista) {
        for (const f of item ? item.children : []) {
            if (("isMask" in f) && ("source" in f) && ("color" in f)) {
                lista.push(f)
            } else {
                juntarIcones(f, lista)
            }
        }
        return lista
    }
    function trocar(icones) {
        // os que perderam o ícone já foram destruídos junto com o item da bandeja
        trocas = trocas.filter((t) => t && t.icone)
        for (const ic of icones) {
            const existente = trocaDe(ic)
            if (existente) {
                // o ícone é o mesmo, mas o Plasma refaz o item da bandeja quando ele some e volta (Caps
                // Lock, por exemplo): sem isto o símbolo ficaria sem saber de quem é
                const dono = delegadoDe(ic)
                if (dono && existente.entrega !== dono) existente.entrega = dono
            } else {
                const t = trocaComponente.createObject(ic.parent, { icone: ic, entrega: delegadoDe(ic) })
                if (t) {
                    trocas.push(t)
                }
            }
        }
    }
    function juntarSimbolos(item, lista) {
        if (!item) {
            return lista
        }
        for (const f of item.children) {
            if (("isMask" in f) && ("source" in f) && ("color" in f)) {
                // todos os ícones visíveis da bandeja (o isMask do Kirigami fica falso também nos
                // simbólicos; os coloridos entram na medida, mas continuam com as cores deles)
                if (f.visible && f.width > 0 && f.opacity > 0) {
                    lista.push(f)
                }
            } else if (f.visible) {
                juntarSimbolos(f, lista)
            }
        }
        return lista
    }

    Regiao {
        id: regiao
        grupo: "bandeja"
        alvo: raiz
        extra: raiz.bandeja
        // símbolos essenciais: alvo 3:1 em cada ícone da bandeja e no traço
        celulas: function () {
            const lista = raiz.simbolos.map((ic, i) => {
                const t = raiz.trocaDe(ic)
                const alvo = t && t.usado ? t : ic
                return { item: alvo, x: 0, y: 0, w: alvo.width, h: alvo.height, limite: 3.0, nome: "ícone" + (i + 1) }
            })
            if (raiz.tracoItem) {
                lista.push({ item: raiz.tracoItem, x: -1, y: 0, w: raiz.tracoItem.width + 2, h: raiz.tracoItem.height, limite: 3.0, nome: "traço" })
            }
            return lista
        }
    }
    property Item tracoItem: null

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
    // borda externa fina da bandeja: o próprio desenho dos ícones, achatado na cor da borda e
    // deslocado 1 px em 8 direções, numa camada com a opacidade escolhida; os ícones por cima
    Component {
        id: bordaBandeja
        Item {
            id: efeito
            property var source
            Item {
                anchors.fill: parent
                opacity: raiz.opacidadeBordaBandeja
                layer.enabled: true
                Repeater {
                    model: [[-1, -1], [0, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [0, 1], [1, 1]]
                    delegate: MultiEffect {
                        required property var modelData
                        x: modelData[0]
                        y: modelData[1]
                        width: efeito.width
                        height: efeito.height
                        source: efeito.source
                        saturation: -1
                        brightness: raiz.bordaClara ? 1 : -1
                    }
                }
            }
            MultiEffect {
                anchors.fill: parent
                source: efeito.source
            }
        }
    }
    readonly property real opacidadeBordaBandeja: regiao.opacidadeBorda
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
        const novos = juntarSimbolos(bandeja, [])
        if (novos.length !== simbolos.length || novos.some((x, i) => x !== simbolos[i])) {
            simbolos = novos
            trocar(juntarIcones(bandeja, []))
            regiao.agendar()
        }
        if (tinta === "tema") {
            pintar(bandeja, corTinta, true)
            bandeja.layer.enabled = false
            return
        }
        if (Paisagem.semEfeitos) {
            // diagnóstico r8: só a cor, sem a camada de sombra ou de borda
            pintar(bandeja, corTinta, false)
            bandeja.layer.enabled = false
            return
        }
        pintar(bandeja, corTinta, false)
        if (!comBorda && tinta !== "branco") {
            // r13: grafite sem camada. O reflexo previsto a 39% saía quase branco e duplicava o traço
            bandeja.layer.enabled = false
            return
        }
        bandeja.layer.effect = comBorda ? bordaBandeja : sombraBranca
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
    onComBordaChanged: tingirBandeja()
    Connections {
        target: Paisagem
        function onTesteMudou() { raiz.tingirBandeja() }
    }
    onTintaChanged: tingirBandeja()
    onBandejaChanged: repintar.restart()
    Component.onDestruction: {
        for (const t of trocas) {
            if (t && t.icone) t.destroy()
        }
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
        readonly property bool semReflexo: raiz.tinta === "grafite" && !raiz.comBorda
        readonly property bool aceso: botao.containsMouse || area.mostrando || botao.activeFocus

        Component.onCompleted: raiz.tracoItem = traco
        // r10: em fundo difícil ou sem leitura da imagem, o traço ganha a mesma borda de 1 px
        Rectangle {
            anchors.centerIn: traco
            width: traco.width + 2
            height: traco.height + 2
            radius: 4
            color: regiao.corBorda
            opacity: regiao.opacidadeBorda
            visible: raiz.comBorda
        }
        Rectangle {
            id: traco
            anchors.centerIn: parent
            width: botao.aceso ? 4 : 2
            height: Math.round((botao.aceso ? 22 : 18) * raiz.escala)
            radius: 4
            color: raiz.corTinta
            opacity: botao.aceso ? 1 : 0.77
            visible: raiz.tinta === "tema" || Paisagem.semEfeitos || botao.semReflexo
        }
        MultiEffect {
            anchors.fill: traco
            source: traco
            visible: raiz.tinta !== "tema" && !Paisagem.semEfeitos && !botao.semReflexo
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
