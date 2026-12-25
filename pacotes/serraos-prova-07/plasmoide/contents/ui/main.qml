// SerraOS — prova 0.7 · etapa 2: botão da Central de Controle no topo, entre a bandeja e o traço de
// "mostrar área de trabalho". Atende os pedidos do painel pelos caminhos do próprio Plasma: Não
// perturbe (como o miniaplicativo de notificações) e sessão (SessionManagement, sem confirmação e
// sem tocar na preferência do KDE).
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
import org.kde.plasma.private.sessions as Sessoes
import org.kde.kcmutils as KCMUtils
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
    readonly property bool automaticoDaTela: (avisos.inhibitNotificationsWhenFullscreen && avisos.fullscreenFocused)
        || (avisos.inhibitNotificationsWhenScreensMirrored && avisos.screensMirrored)
    // { curto, completo }; vazio quando ligado à mão ou sem causa conhecida
    readonly property var motivo: {
        const ate = avisos.notificationsInhibitedUntil
        if (ate && !isNaN(ate.getTime()) && ate.getTime() > Date.now()) return { curto: "", completo: "" }   // ligado à mão
        const auto = (c) => ({ curto: "Automático", completo: "Automático" + (c ? " · " + c : "") })
        if (avisos.notificationsInhibitedByApplication) {
            const quem = avisos.notificationInhibitionApplications
            const porque = avisos.notificationInhibitionReasons
            return auto([quem && quem.length > 0 ? quem[0] : "", porque && porque.length > 0 ? porque[0] : ""].filter((x) => x).join(": "))
        }
        if (avisos.inhibitNotificationsWhenFullscreen && avisos.fullscreenFocused) return auto("tela cheia")
        if (avisos.inhibitNotificationsWhenScreensMirrored && avisos.screensMirrored) return auto("telas espelhadas")
        return { curto: "", completo: "" }
    }

    // ---- Não perturbe: o mesmo que a chave do miniaplicativo de notificações faz
    Timer { id: umaVez; interval: 350 }      // um pedido por gesto, até o estado voltar por sinal
    function alternarNaoPerturbe() {
        if (Estados.cenario !== "" || !Estados.notificacoes || umaVez.running) return
        umaVez.restart()
        const ligar = !Estados.naoPerturbeReal
        console.info("serraos-controle: ordem · não perturbe", ligar ? "sim" : "não")
        if (ligar) {
            const ate = new Date()
            ate.setFullYear(ate.getFullYear() + 1)          // para o Plasma, "até desligar"
            avisos.notificationsInhibitedUntil = ate
            avisos.save()
        } else if (automaticoDaTela) {
            Estados.alternarPeloPlasma()
        } else {
            avisos.notificationsInhibitedUntil = undefined
            avisos.revokeApplicationInhibitions()
            avisos.save()
        }
    }

    // ---- cancelar uma saída em andamento
    // Cancelar a pergunta de um aplicativo NÃO cancela a saída no Plasma 6.8: 10 s depois o KWin mostra
    // um aviso com "Cancelar encerramento de sessão" e, passados 2 minutos, sai mesmo assim. Com o Não
    // perturbe ligado esse aviso não aparece na tela. A Central oferece o mesmo cancelamento: fecha
    // o aviso do KWin, que é o jeito nativo de desistir. O modelo só existe enquanto a saída corre.
    property QtObject saida: null
    Component {
        id: modeloDaSaida
        Notificacoes.Notifications {
            id: modelo
            showExpired: true
            showDismissed: true
            showJobs: false
            urgencies: Notificacoes.Notifications.LowUrgency | Notificacoes.Notifications.NormalUrgency | Notificacoes.Notifications.CriticalUrgency
            property bool cancelavel: false
            function aviso() {
                for (let i = 0; i < modelo.rowCount(); ++i) {
                    const x = modelo.index(i, 0)
                    const dicas = modelo.data(x, Notificacoes.Notifications.HintsRole)
                    if (dicas && dicas["x-kde-eventId"] === "cancellogout" && !modelo.data(x, Notificacoes.Notifications.ExpiredRole)) return x
                }
                return null
            }
            function rever() {
                const antes = cancelavel
                cancelavel = modelo.aviso() !== null
                if (cancelavel !== antes) console.info("serraos-controle: saída", cancelavel ? "ainda pode ser cancelada" : "não pode mais ser cancelada")
            }
            function cancelar() { const x = modelo.aviso(); if (x !== null) modelo.close(x) }
            // "count" muda antes de as linhas chegarem a este modelo: valem os sinais das próprias linhas
            onRowsInserted: modelo.rever()
            onRowsRemoved: modelo.rever()
            onDataChanged: modelo.rever()
            onModelReset: modelo.rever()
        }
    }
    Connections {
        target: Estados
        function onSaindoMudou() {
            if (raiz.saida) raiz.saida.destroy()
            raiz.saida = Estados.saindo ? modeloDaSaida.createObject(raiz) : null
            if (raiz.saida) raiz.saida.rever()
        }
    }
    readonly property bool saidaCancelavel: Estados.saindo && saida !== null && saida.cancelavel

    // ---- sessão e energia, pelo caminho nativo de cada ação
    Sessoes.SessionManagement { id: sessao }
    readonly property var acoes: {
        const pronto = sessao.state !== Sessoes.SessionManagement.Loading
        const acao = (pode, quem, sai) => ({
            pode: pronto && pode && quem === "" && !(sai && Estados.saindo),
            motivo: quem !== "" ? "Impedido por " + quem : sai && Estados.saindo ? "Saída em andamento"
                  : !pronto ? "Verificando…" : pode ? "" : "Indisponível"
        })
        return { bloquear: acao(sessao.canLock, "", false),
                 encerrar: saidaCancelavel ? { pode: true, motivo: "Um aplicativo não fechou", cancelar: true }
                                           : acao(sessao.canLogout, "", true),
                 suspender: acao(sessao.canSuspend, Estados.impedeSuspender, false),
                 reiniciar: acao(sessao.canReboot, Estados.impedeDesligar, true),
                 desligar: acao(sessao.canShutdown, Estados.impedeDesligar, true) }
    }
    property string acaoPendente: ""
    function pedirSessao(id) {
        if (Estados.cenario !== "" || acaoPendente !== "" || !(id === "cancelar" ? saidaCancelavel : acoes[id].pode)) return
        acaoPendente = id
        console.info("serraos-controle: ordem · sessão ·", id)
        if (id === "cancelar") {              // o painel fica aberto e volta ao normal por sinal
            saida.cancelar()
            liberar.restart()
            return
        }
        janela.fechar("ação de sessão")
        executar.restart()
    }
    Timer {
        id: executar
        interval: 150                         // o painel some antes e o foco volta ao aplicativo
        onTriggered: {
            const id = raiz.acaoPendente
            const semPerguntar = Sessoes.SessionManagement.Skip
            if (id === "bloquear") sessao.lock()
            else if (id === "encerrar") sessao.requestLogout(semPerguntar)
            else if (id === "suspender") sessao.suspend()
            else if (id === "reiniciar") sessao.requestReboot(semPerguntar)
            else if (id === "desligar") sessao.requestShutdown(semPerguntar)
            liberar.restart()
        }
    }
    Timer { id: liberar; interval: 1000; onTriggered: raiz.acaoPendente = "" }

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
            motivoNaoPerturbe: Estados.cenario === "nao-perturbe" ? "Automático" : raiz.motivo.curto
            motivoCompleto: Estados.cenario === "nao-perturbe" ? "Automático · tela cheia" : raiz.motivo.completo
            acoes: raiz.acoes
            alturaMaxima: raiz.Screen.height - janela.topo - 14
            onPedirFechar: (m) => janela.fechar(m)
            onNaoPerturbePedido: raiz.alternarNaoPerturbe()
            onSessaoPedida: (id) => raiz.pedirSessao(id)
            onAjustesPedidos: (modulo) => {
                console.info("serraos-controle: ordem · abrir", modulo)
                janela.fechar("ajustes do sistema")
                KCMUtils.KCMLauncher.openSystemSettings(modulo)
            }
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
            Estados.lerImpedimentos()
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
