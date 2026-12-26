// SerraOS — prova 0.7 · etapa 2: conteúdo da Central de Controle (desenho aprovado na r2a; saída, na r4).
// Mostra estados reais, navega entre as páginas e pede as mudanças: volume e brilho a Estados; Não
// perturbe, sessão e ajustes do sistema por sinais, que o miniaplicativo atende.
// Com dados de teste (cenário) nada sai daqui: o título só avisa que é simulação.
import QtQuick
import QtQuick.Window
import org.serraos.controle

FocusScope {
    id: raiz
    property bool escuro: false
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    property real alturaMaxima: 1000
    property string motivoNaoPerturbe    // curto; "" quando não há causa conhecida
    property string motivoCompleto       // com a causa inteira, só quando conhecida
    // por ação: { pode, motivo } — o que o sistema informa
    property var acoes: ({ bloquear: { pode: true, motivo: "" }, encerrar: { pode: true, motivo: "" },
                           suspender: { pode: true, motivo: "" }, reiniciar: { pode: true, motivo: "" },
                           desligar: { pode: true, motivo: "" } })
    readonly property bool simulado: Estados.cenario !== ""
    // uma saída em andamento ocupa o lugar das ações de Energia (estados em Saida.qml)
    property string saidaFase: ""
    property alias saidaAcao: avisoSaida.acao
    property alias saidaAplicativo: avisoSaida.aplicativo
    property alias saidaHaAplicativo: avisoSaida.haAplicativo
    property alias saidaCancelavel: avisoSaida.cancelavel
    property alias saidaJaOfereceu: avisoSaida.jaOfereceu
    readonly property bool emSaida: pagina === "energia" && saidaFase !== ""
    readonly property alias leituraDaSaida: avisoSaida.leitura
    signal cancelamentoPedido()
    function anunciarSaida() { if (emSaida) avisoSaida.titulo.Accessible.announce(avisoSaida.leitura, Accessible.Assertive) }
    onSaidaFaseChanged: {
        mudouEm = Date.now()                     // o mesmo lugar mudou de sentido
        if (!emSaida) return
        if (Window.visibility !== Window.Hidden) anunciarSaida()     // já estava à vista: atualiza no lugar
        if (!(avisoSaida.principal.visible && avisoSaida.principal.activeFocus)) focar("")
    }
    signal naoPerturbePedido()
    signal sessaoPedida(string acao)
    signal ajustesPedidos(string modulo)
    signal assistentePedido()            // parear um aparelho novo
    property string pagina: "principal"  // principal | rede | bluetooth | energia
    readonly property alias raio: material.raio
    signal pedirFechar(string motivo)

    implicitWidth: 374
    implicitHeight: Math.min(alturaMaxima, conteudo.height)

    Cores { id: paleta; escuro: raiz.escuro }
    Material {
        id: material
        anchors.fill: parent
        cores: paleta
        comVidro: raiz.comVidro
        transparencia: raiz.transparencia
    }

    // ---- aviso (só com dados de teste)
    property string aviso: ""
    Timer { id: tempoDoAviso; interval: 1900; onTriggered: raiz.aviso = "" }
    function avisar(texto) {
        aviso = texto
        tempoDoAviso.restart()
        console.info("serraos-controle: simulação, sem comando ·", texto)
        titulo.Accessible.announce(texto)
    }

    // ---- navegação
    // o segundo clique de um clique duplo pode cair num item que acabou de aparecer: não vale
    property real mudouEm: 0
    function cedo(peloTeclado) { return !peloTeclado && Date.now() - mudouEm < Qt.styleHints.mouseDoubleClickInterval + 100 }
    function mostrar(p, foco) {
        if (p !== pagina) mudouEm = Date.now()
        if (p === "bluetooth" && p !== pagina) Estados.esquecerFalhasBluetooth()
        pagina = p
        aviso = ""
        rolagem.contentY = 0
        focar(foco)
    }
    function focar(foco) {
        const alvo = ({ rede: blocoRede, bluetooth: blocoBluetooth, energia: botaoEnergia })[foco]
        if (alvo && alvo.visible) {
            alvo.forceActiveFocus(Qt.TabFocusReason)
        } else {
            (emSaida ? avisoSaida.titulo : titulo).forceActiveFocus(Qt.OtherFocusReason)
        }
    }
    function voltar(peloTeclado) {
        if (emSaida) {
            pedirFechar("recolhida")             // recolher não cancela
        } else if (pagina === "principal") {
            pedirFechar("Esc")
        } else {
            const de = pagina
            mostrar("principal", peloTeclado ? de : "")
        }
    }
    Keys.onEscapePressed: (e) => {
        e.accepted = true
        if (!e.isAutoRepeat) voltar(true)
    }

    Flickable {
        id: rolagem
        anchors.fill: parent
        contentHeight: conteudo.height
        interactive: contentHeight > height
        boundsBehavior: Flickable.StopAtBounds
        clip: interactive
        // o item com o foco do teclado fica à vista quando há rolagem
        Connections {
            target: raiz.Window.window
            enabled: rolagem.interactive
            function onActiveFocusItemChanged() {
                const i = raiz.Window.window.activeFocusItem
                if (!i || i === titulo || i === avisoSaida.titulo) return
                const p = i.mapToItem(conteudo, 0, 0)
                if (p.y < rolagem.contentY + 8) rolagem.contentY = Math.max(0, p.y - 12)
                else if (p.y + i.height > rolagem.contentY + rolagem.height - 8)
                    rolagem.contentY = Math.min(rolagem.contentHeight - rolagem.height, p.y + i.height + 12 - rolagem.height)
            }
        }

        Column {
            id: conteudo
            width: rolagem.width
            topPadding: raiz.emSaida ? 16 : 14
            leftPadding: 16
            rightPadding: 16
            bottomPadding: raiz.emSaida ? 16 : raiz.pagina === "principal" ? 12 : 17
            readonly property real util: width - 32

            // ---- saída em andamento (r4)
            AvisoSaida {
                id: avisoSaida
                visible: raiz.emSaida
                width: conteudo.util
                cores: paleta
                escala: raiz.escala
                fase: raiz.saidaFase
                onRecolherAcionado: raiz.pedirFechar(pronta ? "concluída" : "recolhida")
                onConcluirAcionado: (t) => { if (!raiz.cedo(t)) raiz.pedirFechar("concluída") }
                onCancelarAcionado: (t) => {
                    if (raiz.cedo(t)) return
                    if (raiz.simulado) raiz.avisar("Simulação: cancelar saída")
                    else raiz.cancelamentoPedido()
                }
            }

            // cabeçalho
            Item {
                visible: !raiz.emSaida
                width: conteudo.util
                height: Math.max(34, titulo.implicitHeight) + 13
                BotaoIcone {
                    id: botaoVoltar
                    visible: raiz.pagina !== "principal"
                    ligado: visible
                    cores: paleta
                    glifo: "voltar"
                    nome: "Voltar"
                    onAcionado: (t) => raiz.voltar(t)
                }
                Text {
                    id: titulo
                    x: botaoVoltar.visible ? 41 : 4
                    width: botaoFechar.x - x - 5
                    height: Math.max(34, implicitHeight)
                    verticalAlignment: Text.AlignVCenter
                    wrapMode: Text.WordWrap
                    text: raiz.aviso || ({ principal: "Central de Controle", rede: "Rede", bluetooth: "Bluetooth",
                                           energia: "Energia e sessão" })[raiz.pagina]
                    textFormat: Text.PlainText
                    color: raiz.aviso ? paleta.apoio : paleta.texto
                    font.pixelSize: (raiz.aviso ? 14 : 18) * raiz.escala
                    font.weight: raiz.aviso ? 500 : 630
                    font.letterSpacing: raiz.aviso ? 0 : -0.45
                    Accessible.role: Accessible.Heading
                    Accessible.name: text
                    Accessible.focusable: true
                    // foco inicial sem escolher nada: Enter e Espaço aqui não fazem coisa alguma
                    Keys.onPressed: (e) => {
                        if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) e.accepted = true
                    }
                }
                BotaoIcone {
                    id: botaoFechar
                    x: parent.width - width
                    cores: paleta
                    glifo: "fechar"
                    nome: "Fechar"
                    onAcionado: raiz.pedirFechar("botão fechar")
                }
            }

            // ---- principal
            Column {
                visible: raiz.pagina === "principal"
                width: conteudo.util
                readonly property bool temBluetooth: Estados.bluetooth === "ligado" || Estados.bluetooth === "desligado"
                    || Estados.bluetooth === "carregando"
                id: principal

                Flow {
                    width: parent.width
                    spacing: 8
                    readonly property real metade: (width - 8) / 2
                    Bloco {
                        id: blocoRede
                        cores: paleta
                        escala: raiz.escala
                        width: parent.metade
                        height: Math.max(implicitHeight, principal.temBluetooth ? blocoBluetooth.implicitHeight : quieto.implicitHeight)
                        glifo: Estados.rede === "wifi" ? "wifi" : Estados.rede === "sem" || Estados.rede === "indisponivel" ? "semRede" : "ethernet"
                        titulo: Estados.rede === "ethernet" ? "Ethernet" : Estados.rede === "wifi" ? "Wi-Fi" : "Rede"
                        estado: ({ ethernet: "Conectado", wifi: Estados.redeNome, outra: "Conectado", sem: "Sem conexão",
                                   carregando: "Verificando…", indisponivel: "Indisponível" })[Estados.rede] || ""
                        ativo: Estados.rede === "ethernet" || Estados.rede === "wifi" || Estados.rede === "outra"
                        onAcionado: raiz.mostrar("rede", "")
                    }
                    Bloco {
                        id: blocoBluetooth
                        visible: principal.temBluetooth
                        ligado: visible
                        cores: paleta
                        escala: raiz.escala
                        width: parent.metade
                        height: blocoRede.height
                        glifo: "bluetooth"
                        titulo: "Bluetooth"
                        estado: Estados.bluetooth === "carregando" ? "Verificando…" : Estados.bluetooth === "desligado" ? "Desativado"
                            : Estados.bluetoothConectados === 0 ? "Ativado"
                            : Estados.bluetoothConectados === 1 ? "1 conectado" : Estados.bluetoothConectados + " conectados"
                        ativo: Estados.bluetooth === "ligado"
                        onAcionado: raiz.mostrar("bluetooth", "")
                    }
                    Chave {
                        id: quieto
                        cores: paleta
                        escala: raiz.escala
                        compacta: !principal.temBluetooth
                        width: compacta ? parent.metade : parent.width
                        height: compacta ? blocoRede.height : implicitHeight
                        glifo: "naoPerturbe"
                        titulo: "Não perturbe"
                        ligado: Estados.notificacoes
                        marcado: Estados.naoPerturbe
                        estado: !Estados.notificacoes ? "Indisponível" : Estados.naoPerturbe ? raiz.motivoNaoPerturbe : ""
                        estadoCompleto: Estados.notificacoes && Estados.naoPerturbe && raiz.motivoCompleto !== "" ? raiz.motivoCompleto : estado
                        onAcionado: raiz.simulado ? raiz.avisar("Simulação: Não perturbe") : raiz.naoPerturbePedido()
                    }
                }
                Item { width: 1; height: 10; visible: ajustes.visible }
                Cartao {
                    id: ajustes
                    cores: paleta
                    visible: Estados.temBrilho || Estados.temVolume
                    width: parent.width
                    height: reguas.height + 25
                    Column {
                        id: reguas
                        x: 13; y: 12
                        width: parent.width - 26
                        spacing: 14
                        Regua {
                            visible: Estados.temBrilho
                            width: parent.width
                            cores: paleta
                            escala: raiz.escala
                            titulo: "Brilho"
                            glifo: "brilho"
                            valor: Estados.brilho
                            onPedido: (v) => raiz.simulado ? raiz.avisar("Simulação: brilho " + v + "%") : Estados.pedirBrilho(v)
                        }
                        Regua {
                            visible: Estados.temVolume
                            width: parent.width
                            cores: paleta
                            escala: raiz.escala
                            titulo: "Volume"
                            glifo: Estados.mudo || Estados.volume === 0 ? "mudo" : "som"
                            valor: Estados.volume
                            mudo: Estados.mudo
                            botaoNoGlifo: true
                            onPedido: (v) => raiz.simulado ? raiz.avisar("Simulação: volume " + v + "%") : Estados.pedirVolume(v)
                            onMudoAcionado: raiz.simulado ? raiz.avisar("Simulação: mudo") : Estados.pedirMudo(!Estados.mudo)
                        }
                    }
                }
                Item { width: 1; height: 14 }
                Rectangle { width: parent.width; height: 1; color: paleta.linha }
                Item { width: 1; height: 9 }
                Item {
                    width: parent.width
                    height: Math.max(34, textoBloquear.implicitHeight + 16)
                    Acionavel {
                        cores: paleta
                        raio: 11
                        width: textoBloquear.x + textoBloquear.width + 10
                        height: parent.height
                        nome: "Bloquear"
                        ligado: raiz.acoes.bloquear.pode
                        opacity: ligado ? 1 : 0.68
                        onAcionado: raiz.simulado ? raiz.avisar("Simulação: Bloquear") : raiz.sessaoPedida("bloquear")
                        Rectangle { anchors.fill: parent; radius: 11; color: paleta.sobre; visible: parent.sobre }
                        Glifo7 { x: 10; anchors.verticalCenter: parent.verticalCenter; nome: "bloquear"; tamanho: 17; cor: paleta.texto }
                        Text {
                            id: textoBloquear
                            x: 35
                            anchors.verticalCenter: parent.verticalCenter
                            text: "Bloquear"
                            color: paleta.texto
                            font.pixelSize: 13 * raiz.escala; font.weight: 550
                        }
                    }
                    Acionavel {
                        id: botaoEnergia
                        cores: paleta
                        raio: 11
                        x: parent.width - width
                        width: textoEnergia.x + textoEnergia.width + 35
                        height: parent.height
                        nome: "Energia e sessão"
                        onAcionado: raiz.mostrar("energia", "")
                        Rectangle { anchors.fill: parent; radius: 11; color: paleta.sobre; visible: parent.sobre }
                        Glifo7 { x: 10; anchors.verticalCenter: parent.verticalCenter; nome: "energia"; tamanho: 17; cor: paleta.texto }
                        Text {
                            id: textoEnergia
                            x: 35
                            anchors.verticalCenter: parent.verticalCenter
                            text: "Energia"
                            color: paleta.texto
                            font.pixelSize: 13 * raiz.escala; font.weight: 550
                        }
                        Glifo7 { x: parent.width - 27; anchors.verticalCenter: parent.verticalCenter; nome: "avancar"; tamanho: 17; cor: paleta.texto }
                    }
                }
            }

            // ---- rede
            Column {
                visible: raiz.pagina === "rede"
                width: conteudo.util
                spacing: 6
                Linha { cores: paleta; escala: raiz.escala; width: parent.width; minimo: 45; ligado: false; papel: Accessible.StaticText; titulo: "Ethernet"; valor: Estados.ethernetLigada ? "Conectado" : "Desconectado" }
                Linha { cores: paleta; escala: raiz.escala; width: parent.width; minimo: 45; ligado: false; papel: Accessible.StaticText; titulo: "Wi-Fi"; valor: Estados.redeNome || "Desconectado" }
                Linha {
                    cores: paleta; escala: raiz.escala; width: parent.width; minimo: 45; ligado: false; papel: Accessible.StaticText
                    titulo: "Estado"
                    valor: Estados.rede === "sem" ? "Sem conexão" : Estados.rede === "indisponivel" ? "Indisponível"
                        : Estados.rede === "carregando" ? "Verificando…" : "Conectado"
                }
                Linha {
                    width: parent.width
                    cores: paleta
                    escala: raiz.escala
                    minimo: 43
                    titulo: "Configurações de rede"
                    seta: true
                    onAcionado: (t) => {
                        if (raiz.cedo(t)) return
                        if (raiz.simulado) raiz.avisar("Simulação: Configurações de rede")
                        else raiz.ajustesPedidos("kcm_networkmanagement")
                    }
                }
            }

            // ---- Bluetooth: o rádio e os aparelhos já pareados. Parear é com o assistente do Plasma
            Column {
                id: paginaBluetooth
                visible: raiz.pagina === "bluetooth"
                width: conteudo.util
                spacing: 6
                Chave {
                    readonly property bool mudando: Estados.bluetoothPedido === "ligando" || Estados.bluetoothPedido === "desligando"
                    width: parent.width
                    cores: paleta
                    escala: raiz.escala
                    glifo: "bluetooth"
                    titulo: "Bluetooth"
                    ligado: !mudando
                    marcado: Estados.bluetooth === "ligado"
                    estado: ({ ligando: "Ativando…", desligando: "Desativando…",
                               falha: marcado ? "Não foi possível desativar" : "Não foi possível ativar" })[Estados.bluetoothPedido] || ""
                    onAcionado: (t) => {
                        if (raiz.cedo(t)) return
                        if (raiz.simulado) raiz.avisar("Simulação: Bluetooth")
                        else Estados.pedirBluetooth(!marcado)
                    }
                }
                Repeater {
                    // pela quantidade: a linha continua a mesma, com o foco, quando só o estado muda
                    model: Estados.bluetoothAparelhos.length
                    delegate: Linha {
                        required property int index
                        readonly property var aparelho: Estados.bluetoothAparelhos[index] || ({ ubi: "", nome: "", conectado: false, bateria: -1, pedido: "" })
                        readonly property string pedido: aparelho.pedido || ""
                        readonly property bool mudando: pedido === "conectando" || pedido === "desconectando"
                        width: parent.width
                        cores: paleta
                        escala: raiz.escala
                        minimo: 60
                        glifo: "bluetooth"
                        ligado: !mudando
                        titulo: aparelho.nome
                        apoio: ({ conectando: "Conectando…", desconectando: "Desconectando…", "falha-conectar": "Não foi possível conectar",
                                  "falha-desconectar": "Não foi possível desconectar" })[pedido]
                            || (aparelho.conectado ? "Conectado" : "Desconectado") + (aparelho.bateria >= 0 ? " · bateria " + aparelho.bateria + "%" : "")
                        valor: mudando ? "" : aparelho.conectado ? "Desconectar" : "Conectar"
                        nome: titulo + (valor ? ", " + valor : "")
                        destaqueNoValor: true
                        onApoioChanged: if (visible && activeFocus && raiz.pagina === "bluetooth") Accessible.announce(titulo + ": " + apoio)
                        onAcionado: (t) => {
                            if (raiz.cedo(t)) return
                            if (raiz.simulado) raiz.avisar("Simulação: " + valor)
                            else Estados.pedirAparelho(aparelho.ubi, !aparelho.conectado)
                        }
                    }
                }
                Linha {
                    visible: Estados.bluetooth === "ligado"
                    ligado: visible
                    width: parent.width
                    cores: paleta
                    escala: raiz.escala
                    minimo: 43
                    titulo: "Adicionar dispositivo"
                    seta: true
                    onAcionado: (t) => {
                        if (raiz.cedo(t)) return
                        if (raiz.simulado) raiz.avisar("Simulação: Adicionar dispositivo")
                        else raiz.assistentePedido()
                    }
                }
                Nota { cores: paleta; escala: raiz.escala; visible: Estados.bluetooth !== "ligado"; text: "Bluetooth desativado" }
            }

            // ---- energia e sessão (ordem pedida por Fernando na r2a)
            Column {
                visible: raiz.pagina === "energia" && !raiz.emSaida
                width: conteudo.util
                spacing: 6
                Repeater {
                    model: [
                        { id: "encerrar", titulo: "Encerrar sessão" },
                        { id: "suspender", titulo: "Suspender" },
                        { id: "reiniciar", titulo: "Reiniciar" },
                        { id: "desligar", titulo: "Desligar" }
                    ]
                    delegate: Linha {
                        required property var modelData
                        width: parent.width
                        cores: paleta
                        escala: raiz.escala
                        glifo: modelData.id === "desligar" ? "energia" : modelData.id
                        readonly property var acao: raiz.acoes[modelData.id]
                        titulo: modelData.titulo
                        apoio: raiz.simulado ? (modelData.id === "desligar" ? Estados.impedimento : "") : acao.motivo
                        ligado: raiz.simulado ? apoio === "" : acao.pode
                        onAcionado: (t) => {
                            if (raiz.cedo(t)) return
                            if (raiz.simulado) raiz.avisar("Simulação: " + modelData.titulo)
                            else raiz.sessaoPedida(modelData.id)
                        }
                    }
                }
                Nota { cores: paleta; escala: raiz.escala; visible: raiz.simulado; text: "Dados de teste: as ações são simuladas." }
            }
        }
    }

    // a causa inteira do Não perturbe automático, quando não coube no controle
    Dica {
        cores: paleta
        escala: raiz.escala
        alvo: quieto
        texto: quieto.cortado ? quieto.estadoCompleto : ""
        pedida: raiz.pagina === "principal" && quieto.visible && quieto.cortado && (quieto.sobre || quieto.focoVisivel)
    }
}
