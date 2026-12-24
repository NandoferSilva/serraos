// SerraOS — prova 0.7 · etapa 1: botão da Central de Controle no topo, entre a bandeja e o traço de
// "mostrar área de trabalho". Só leitura: nada aqui muda o sistema.
//  - A cor vem do miniaplicativo do traço (org.serraos.topo.mostrar), que já escolhe branco ou
//    grafite para a região da bandeja: sem outra leitura do papel de parede.
//  - Também desenha o círculo com traço no item nativo de notificações com o Não perturbe ligado.
import QtQuick
import QtQuick.Effects
import QtQuick.Layouts
import QtQuick.Window
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.kde.notificationmanager as Notificacoes
import org.serraos.topo
import org.serraos.controle

PlasmoidItem {
    id: raiz

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    toolTipMainText: janela.aberta ? "" : "Central de Controle"
    toolTipSubText: ""

    readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
    Layout.minimumWidth: Math.round(32 * escala)
    Layout.preferredWidth: Layout.minimumWidth
    Layout.maximumWidth: Layout.minimumWidth
    Layout.fillHeight: true

    // ---- vizinhos no mesmo painel: a bandeja nativa e o traço
    property Item bandeja: null
    property Item vizinho: null
    function acharVizinhos() {
        let p = raiz.parent
        while (p && !(p instanceof GridLayout)) p = p.parent
        if (!p) return
        for (const f of p.children) {
            const nome = f.applet && f.applet.plasmoid ? f.applet.plasmoid.pluginName : ""
            if (nome === "org.kde.plasma.systemtray") bandeja = f.applet
            else if (nome === "org.serraos.topo.mostrar") vizinho = f.applet
        }
    }
    Timer {
        interval: 500
        repeat: true
        property int tentativas: 0
        running: (raiz.bandeja === null || raiz.vizinho === null) && tentativas < 40
        onTriggered: { ++tentativas; raiz.acharVizinhos() }
    }
    readonly property string tinta: vizinho ? vizinho.tinta : "tema"
    readonly property color cor: vizinho ? vizinho.corTinta : Kirigami.Theme.textColor
    readonly property bool corEscura: 0.2126 * cor.r + 0.7152 * cor.g + 0.0722 * cor.b < 0.4

    // ---- tema e vidro: os mesmos níveis da Dock e da Central de Aplicativos
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property var tabela: ({ claro: { off: 0, low: 24, medium: 38, high: 44 },
                                     escuro: { off: 0, low: 24, medium: 32, high: 40 } })
    readonly property real transparencia: (tabela[escuro ? "escuro" : "claro"][Vidro.nivel] || 0) / 100
    readonly property bool comVidro: Vidro.desfoque && transparencia > 0

    // ---- motivo do Não perturbe automático, só quando o Plasma o informa
    Notificacoes.Settings { id: avisos }
    readonly property string motivo: {
        const ate = avisos.notificationsInhibitedUntil
        if (ate && !isNaN(ate.getTime()) && ate.getTime() > Date.now()) return ""      // ligado à mão
        if (avisos.notificationsInhibitedByApplication) {
            const quem = avisos.notificationInhibitionApplications
            return quem && quem.length > 0 && quem[0] ? "Automático · " + quem[0] : "Automático"
        }
        if (avisos.inhibitNotificationsWhenFullscreen && avisos.fullscreenFocused) return "Automático · tela cheia"
        if (avisos.inhibitNotificationsWhenScreensMirrored && avisos.screensMirrored) return "Automático · telas espelhadas"
        return ""
    }

    // ---- a janela
    JanelaControle {
        id: janela
        topo: Math.round((raiz.Window.window ? raiz.Window.window.height : 40) + 4)
        lateral: 15
        // sobra em volta do cartão, só para a sombra (fora da área de clique)
        readonly property int sobraE: 40
        readonly property int sobraC: 20
        readonly property int sobraD: 15
        readonly property int sobraB: 52
        width: Math.ceil(painel.implicitWidth) + sobraE + sobraD
        height: Math.ceil(painel.implicitHeight) + sobraC + sobraB
        cartao: Qt.rect(sobraE, sobraC, Math.ceil(painel.implicitWidth), Math.ceil(painel.implicitHeight))

        Painel {
            id: painel
            x: janela.sobraE
            y: janela.sobraC
            width: Math.ceil(implicitWidth)
            height: Math.ceil(implicitHeight)
            focus: true
            escuro: raiz.escuro
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
            escala: raiz.escala
            motivoNaoPerturbe: Estados.cenario === "nao-perturbe" ? "Automático · tela cheia" : raiz.motivo
            alturaMaxima: raiz.Screen.height - janela.topo - 14
            onPedirFechar: (m) => janela.fechar(m)
        }
        onAbriu: raiz.pedirDesfoque()
        onCartaoChanged: raiz.pedirDesfoque()
    }
    function pedirDesfoque() {
        if (janela.aberta) {
            Ajustes.desfoque(painel, janela.cartao, painel.raio, raiz.comVidro)
        }
    }
    onComVidroChanged: pedirDesfoque()

    property bool abertoPeloTeclado: false
    function alternar(peloTeclado) {
        if (janela.aberta) {
            janela.fechar("botão")
        } else if (peloTeclado || !janela.acabouDeFechar()) {
            Estados.usarTela(raiz.Screen.model)
            abertoPeloTeclado = peloTeclado
            painel.mostrar("principal", peloTeclado ? "rede" : "")
            janela.abrir(raiz)
        }
    }

    // ---- Não perturbe no topo: troca só o desenho do item nativo
    property var sinais: []
    Component {
        id: sinalComponente
        NaoPerturbe {
            ativo: Estados.naoPerturbeReal
            cor: raiz.cor
            corEscura: raiz.corEscura
            escala: raiz.escala
        }
    }
    function procurarSino(item, lista) {
        for (const f of item ? item.children : []) {
            if (("isMask" in f) && ("source" in f) && ("color" in f)) {
                if (String(f.source).indexOf("notifications-disabled") === 0) lista.push(f)
            } else {
                procurarSino(f, lista)
            }
        }
        return lista
    }
    function ligarSinal() {
        sinais = sinais.filter((s) => s && s.icone)
        for (const ic of procurarSino(bandeja, [])) {
            if (!sinais.some((s) => s.icone === ic)) {
                const s = sinalComponente.createObject(ic.parent, { icone: ic })
                if (s) {
                    sinais.push(s)
                    console.info("serraos-controle: símbolo do Não perturbe posto no item nativo")
                }
            }
        }
    }
    // o item nativo pode ser criado só quando o Plasma o mostra: procura quando a bandeja muda
    Timer {
        id: procuraSinal
        interval: 60
        property int tentativas: 0
        onTriggered: {
            raiz.ligarSinal()
            if (raiz.sinais.length === 0 && Estados.naoPerturbeReal && ++tentativas < 30) restart()
        }
    }
    function agendarSinal() { procuraSinal.tentativas = 0; procuraSinal.restart() }
    onBandejaChanged: agendarSinal()
    Connections {
        target: raiz.bandeja
        ignoreUnknownSignals: true
        function onWidthChanged() { raiz.agendarSinal() }
        function onImplicitWidthChanged() { raiz.agendarSinal() }
    }
    Connections {
        target: Estados
        function onMudou() { if (Estados.naoPerturbeReal && raiz.sinais.length === 0) raiz.agendarSinal() }
    }
    Component.onDestruction: {
        janela.fechar("miniaplicativo retirado")
        // no fim da sessão o Plasma já pode ter desmontado o item: aí não há o que retirar
        for (const s of sinais) { try { if (s && s.icone) s.destroy() } catch (e) { } }
    }

    fullRepresentation: MouseArea {
        id: botao
        anchors.fill: parent
        hoverEnabled: true
        activeFocusOnTab: true
        Accessible.role: Accessible.Button
        Accessible.name: "Central de Controle"
        Accessible.description: janela.aberta ? "Aberta" : ""
        Accessible.onPressAction: raiz.alternar(true)
        onClicked: raiz.alternar(false)
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                e.accepted = true
                if (!e.isAutoRepeat) raiz.alternar(true)
            }
        }

        Rectangle {
            anchors.centerIn: parent
            width: parent.width
            height: 30
            radius: 8
            color: janela.aberta ? Qt.rgba(161 / 255, 201 / 255, 246 / 255, 0.22)
                 : botao.containsMouse ? Qt.rgba(raiz.cor.r, raiz.cor.g, raiz.cor.b, 0.12) : "transparent"
            border.width: janela.aberta ? 1 : 0
            border.color: Qt.rgba(224 / 255, 239 / 255, 1, 0.16)
        }
        Foco { alvo: botao; anchors.margins: 1; cor: raiz.cor }
        Glifo7 {
            id: glifo
            anchors.centerIn: parent
            nome: "controle"
            cor: raiz.cor
            tamanho: Math.round(19 * raiz.escala)
            // o mesmo peso na tela dos símbolos da bandeja (1,665 px no branco, 1,935 px no grafite)
            traco: (raiz.corEscura ? 1.935 : 1.665) * 24 / 19
            visible: !sombra.visible
        }
        MultiEffect {
            id: sombra
            anchors.fill: glifo
            source: glifo
            visible: raiz.tinta === "branco" && !Paisagem.semEfeitos
            autoPaddingEnabled: true
            shadowEnabled: true
            blurMax: 4
            shadowBlur: 0.2
            shadowVerticalOffset: 1
            shadowColor: Qt.rgba(2 / 255, 14 / 255, 28 / 255, 0.61)
        }
    }
}
