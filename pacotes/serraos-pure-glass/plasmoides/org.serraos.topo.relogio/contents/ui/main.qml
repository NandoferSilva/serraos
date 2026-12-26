// SerraOS — Pure Glass: hora em uma linha, no centro do painel (espaçadores nativos dos dois lados). Só o botão
// da hora responde ao mouse. Data ao apontar; ao clicar, o calendário do SerraOS (org.serraos.calendario),
// numa janela própria igual à da Central de Controle, centralizada sob a hora. Atualiza no virar do minuto.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.serraos.topo
import org.serraos.painel
import org.serraos.calendario

PlasmoidItem {
    id: raiz

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    // sem popup do Plasma: o próprio botão é a representação no painel, como na Central de Controle
    preferredRepresentation: fullRepresentation
    activationTogglesExpanded: false
    Plasmoid.onActivated: raiz.alternar(true)       // atalho global, se a pessoa tiver posto um
    toolTipMainText: ""
    toolTipSubText: ""
    FundoDoPainel {
        id: fundo
        plasmoide: raiz.plasmoid
    }

    LoggingCategory { id: diario; name: "serraos.calendario"; defaultLogLevel: LoggingCategory.Warning }

    property date agora: new Date()
    // o relógio do Plasma ou, se ele faltar numa versão futura, o nosso cronômetro
    Loader {
        id: minuto
        source: "MinutoDoPlasma.qml"
        onStatusChanged: if (status === Loader.Error && String(source).indexOf("MinutoProprio") < 0) {
            console.warn("serraos-calendario: sem o relógio do Plasma; a hora usa o cronômetro próprio")
            Qt.callLater(() => { minuto.source = "MinutoProprio.qml" })
        }
    }
    Connections {
        target: minuto.item
        function onVirou() {
            raiz.agora = new Date()
            console.debug(diario, "serraos-calendario: minuto ·", raiz.hora, "·", raiz.dataTexto)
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
    fullRepresentation: MouseArea {
        id: compacto

        readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
        readonly property string tinta: fundo.opaco ? "tema" : regiao.tinta

        // Os espaçadores centralizam o botão no painel com arredondamento de 1 px; o conteúdo
        // (realce e hora) corrige até ±4 px para cair no centro físico da tela.
        property real ajuste: 0
        function reajustar() {
            const j = Window.window
            if (!j) {
                return
            }
            const p = compacto.mapToItem(null, compacto.width / 2, 0)
            const d = Math.round((Screen.virtualX + Screen.width / 2) - (j.x + p.x))
            ajuste = Math.max(-4, Math.min(4, d))
        }
        Timer {
            id: esperaAjuste
            interval: 0
            onTriggered: compacto.reajustar()
        }
        // Ao ser criado, o botão ainda não está no painel: quem o contém só é conhecido quando ele entra na
        // janela. Sem refazer isto ali, em alguns logins a hora ficava 1 px à esquerda.
        property var vigiados: []
        function vigiar() {
            for (const v of vigiados) {
                try {
                    v.xChanged.disconnect(esperaAjuste.restart)
                    v.widthChanged.disconnect(esperaAjuste.restart)
                } catch (e) { }                      // já não existe
            }
            const novos = []
            for (let p = compacto; p; p = p.parent) {
                p.xChanged.connect(esperaAjuste.restart)
                p.widthChanged.connect(esperaAjuste.restart)
                novos.push(p)
            }
            vigiados = novos
            esperaAjuste.restart()
        }
        onPainelChanged: vigiar()
        Component.onCompleted: {
            vigiar()
            raiz.botao = compacto
        }
        readonly property var painel: Window.window
        Connections {
            target: compacto.painel
            ignoreUnknownSignals: true
            function onWidthChanged() { esperaAjuste.restart() }
            function onXChanged() { esperaAjuste.restart() }
        }

        Layout.minimumWidth: Math.round(texto.implicitWidth + 22 * escala)
        Layout.preferredWidth: Layout.minimumWidth
        Layout.maximumWidth: Layout.minimumWidth
        Layout.fillHeight: true

        hoverEnabled: true
        property bool jaAbriu: false
        Connections {
            target: janela
            function onAbertaMudou() {
                compacto.jaAbriu = janela.aberta && ponteiro.hovered
                if (janela.aberta) dica.hideImmediately()   // o Plasma a deixaria 0,2 s por cima do calendário
            }
        }
        activeFocusOnTab: true
        Accessible.role: Accessible.Button
        Accessible.name: "Hora: " + raiz.horaMostrada + ". " + raiz.dataTexto
        Accessible.description: janela.aberta ? "Calendário aberto" : "Calendário fechado"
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
            anchors.horizontalCenterOffset: compacto.ajuste
            width: parent.width
            height: Math.min(parent.height, Math.round(30 * compacto.escala))
            radius: 8
            color: compacto.tinta === "branco" ? Qt.rgba(21 / 255, 30 / 255, 50 / 255, 0.21)
                 : compacto.tinta === "grafite" ? Qt.rgba(1, 1, 1, 0.25)
                 : Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.12)
            // resposta ao apontar e ao apertar. Com o calendário aberto não fica realce na hora (decisão da direção de
            // design, 26/12/2026): o ponteiro que o abriu não conta até sair e voltar
            visible: compacto.containsPress || (ponteiro.hovered && !compacto.jaAbriu)
        }
        TextoTopo {
            id: texto
            anchors.centerIn: parent
            anchors.horizontalCenterOffset: compacto.ajuste
            texto: raiz.horaMostrada
            modelo: raiz.usaAmPm ? "88:88 AM" : "88:88"
            tinta: compacto.tinta
            cor: regiao.cor
            acabamento: regiao.acabamento
            corBorda: regiao.corBorda
            opacidadeBorda: regiao.opacidadeBorda
        }
        PlasmaCore.ToolTipArea {
            id: dica
            anchors.fill: parent
            mainText: raiz.dataTexto
            active: !janela.aberta
            // a área da dica fica por cima e retém o ponteiro: é nela que se sabe se ele está na hora (até a
            // 0.7.1, por isso, a hora não respondia ao apontar)
            HoverHandler {
                id: ponteiro
                onHoveredChanged: compacto.jaAbriu = false
            }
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
        onAjusteChanged: regiao.agendar()
        Component.onDestruction: if (raiz.botao === compacto) raiz.botao = null
    }

    // ---- tema, vidro e escala: os mesmos valores da Central de Controle
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property var tabela: ({ claro: { off: 0, low: 24, medium: 38, high: 44 },
                                     escuro: { off: 0, low: 24, medium: 32, high: 40 } })
    readonly property real transparencia: (tabela[escuro ? "escuro" : "claro"][Vidro.nivel] || 0) / 100
    readonly property bool comVidro: Vidro.desfoque && transparencia > 0

    // ---- o calendário
    property Item botao: null
    function alternar(peloTeclado) {
        if (janela.aberta) {
            janela.fechar("botão")
        } else if (botao && (peloTeclado || !janela.acabouDeFechar())) {
            agora = new Date()
            janela.medir()
            painel.abrir(peloTeclado)
            janela.abrir(botao)
        }
    }
    JanelaPainel {
        id: janela
        nome: "calendario"
        title: "Calendário"
        // sobra em volta do cartão, só para a sombra (fora da área de clique)
        readonly property int sobraL: 40
        readonly property int sobraC: 20
        readonly property int sobraB: 52
        property real larguraDaTela: 1920
        property real alturaDaTela: 1080
        // o meio da hora e a base do painel de verdade, na tela em que o clique aconteceu
        function medir() {
            const j = raiz.botao.Window.window
            const p = raiz.botao.mapToItem(null, raiz.botao.width / 2 + raiz.botao.ajuste, 0)
            larguraDaTela = raiz.botao.Screen.width
            alturaDaTela = raiz.botao.Screen.height
            centro = j.x - raiz.botao.Screen.virtualX + p.x
            topo = Math.round(j.y - raiz.botao.Screen.virtualY + j.height + 4)
        }
        width: painel.width + 2 * sobraL
        height: painel.height + sobraC + sobraB
        cartao: Qt.rect(sobraL, sobraC, painel.width, painel.height)

        Calendario {
            id: painel
            x: janela.sobraL
            y: janela.sobraC
            width: Math.ceil(implicitWidth)
            height: Math.ceil(implicitHeight)
            focus: true
            escuro: raiz.escuro
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
            // a do texto do sistema, sem passar da área útil da tela
            escala: Math.min(Math.max(1, Paisagem.tamanhoTexto / 10), (janela.larguraDaTela - 2 * janela.folga) / 352,
                             (janela.alturaDaTela - janela.topo - 14) / 372)
            dataDeHoje: raiz.agora
            onPedirFechar: (m) => janela.fechar(m)
            onRodapeChanged: anotar.restart()
            onCabecalhoChanged: anotar.restart()
        }
        onAbriu: { raiz.pedirDesfoque(); anotar.restart() }
        onCartaoChanged: raiz.pedirDesfoque()
        onActiveFocusItemChanged: if (aberta) anotar.restart()
    }
    function pedirDesfoque() {
        if (janela.aberta) Ajustes.desfoque(painel, janela.cartao, painel.raio, raiz.comVidro)
    }
    onComVidroChanged: pedirDesfoque()
    // diário de diagnóstico, desligado por padrão: o que está à mostra
    Timer {
        id: anotar
        interval: 60
        onTriggered: if (janela.aberta) console.debug(diario, "serraos-calendario: à mostra ·", painel.cabecalho, "·", painel.rodape, "· foco:", painel.nomeDoFoco())
    }
}
