// SerraOS — prova 0.7 · etapa 1: conteúdo da Central de Controle (desenho aprovado na r2a).
// Mostra estados reais e navega entre as páginas. NENHUM item manda comando ao sistema: os
// acionamentos chamam só avisar(), que troca o título por um instante.
import QtQuick
import org.serraos.controle

FocusScope {
    id: raiz
    property bool escuro: false
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    property real alturaMaxima: 1000
    property string motivoNaoPerturbe    // só quando conhecido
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

    // ---- aviso da prova
    property string aviso: ""
    Timer { id: tempoDoAviso; interval: 1900; onTriggered: raiz.aviso = "" }
    function avisar(texto) {
        aviso = texto
        tempoDoAviso.restart()
        console.info("serraos-controle: acionado (sem comando) ·", texto)
        titulo.Accessible.announce(texto)
    }

    // ---- navegação
    function mostrar(p, foco) {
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
            titulo.forceActiveFocus(Qt.OtherFocusReason)
        }
    }
    function voltar(peloTeclado) {
        if (pagina === "principal") {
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
                if (!i || i === titulo) return
                const p = i.mapToItem(conteudo, 0, 0)
                if (p.y < rolagem.contentY + 8) rolagem.contentY = Math.max(0, p.y - 12)
                else if (p.y + i.height > rolagem.contentY + rolagem.height - 8)
                    rolagem.contentY = Math.min(rolagem.contentHeight - rolagem.height, p.y + i.height + 12 - rolagem.height)
            }
        }

        Column {
            id: conteudo
            width: rolagem.width
            topPadding: 14
            leftPadding: 16
            rightPadding: 16
            bottomPadding: raiz.pagina === "principal" ? 12 : 17
            readonly property real util: width - 32

            // cabeçalho
            Item {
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
                        onAcionado: raiz.avisar("Só leitura nesta prova")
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
                            onTentativa: raiz.avisar("Só leitura nesta prova")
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
                            onTentativa: raiz.avisar("Só leitura nesta prova")
                            onMudoAcionado: raiz.avisar("Só leitura nesta prova")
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
                        onAcionado: raiz.avisar("Simulação: Bloquear")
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
                Nota { cores: paleta; escala: raiz.escala; text: "As redes continuam sendo gerenciadas pelo Plasma." }
            }

            // ---- Bluetooth
            Column {
                visible: raiz.pagina === "bluetooth"
                width: conteudo.util
                spacing: 6
                Chave {
                    width: parent.width
                    cores: paleta
                    escala: raiz.escala
                    glifo: "bluetooth"
                    titulo: "Bluetooth"
                    marcado: Estados.bluetooth === "ligado"
                    onAcionado: raiz.avisar("Só leitura nesta prova")
                }
                Repeater {
                    model: Estados.bluetoothAparelhos
                    delegate: Linha {
                        required property var modelData
                        width: parent.width
                        cores: paleta
                        escala: raiz.escala
                        minimo: 60
                        glifo: "bluetooth"
                        titulo: modelData.nome
                        apoio: (modelData.conectado ? "Conectado" : "Desconectado") + (modelData.bateria >= 0 ? " · bateria " + modelData.bateria + "%" : "")
                        valor: modelData.conectado ? "Desconectar" : "Conectar"
                        destaqueNoValor: true
                        onAcionado: raiz.avisar("Só leitura nesta prova")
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
                    onAcionado: raiz.avisar("Simulação: assistente de Bluetooth")
                }
                Nota { cores: paleta; escala: raiz.escala; visible: Estados.bluetooth !== "ligado"; text: "Bluetooth desativado" }
            }

            // ---- energia e sessão (ordem pedida por Fernando na r2a)
            Column {
                visible: raiz.pagina === "energia"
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
                        titulo: modelData.titulo
                        apoio: modelData.id === "desligar" ? Estados.impedimento : ""
                        ligado: apoio === ""
                        onAcionado: raiz.avisar("Simulação: " + modelData.titulo)
                    }
                }
                Nota { cores: paleta; escala: raiz.escala; text: "Prova: as ações são simuladas." }
            }
        }
    }
}
