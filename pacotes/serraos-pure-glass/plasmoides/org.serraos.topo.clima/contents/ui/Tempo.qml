// SerraOS — Pure Glass: o painel do Tempo, opção B · Serra (Piloto 07, aprovada por Fernando em 02/01/2027). Mostra só o que a fonte
// trouxe: sem as horas, o cartão fica sozinho; sem leitura, nada de número no lugar. Não consulta nada por conta própria: os dados são os
// do símbolo do topo, e a busca de cidade só sai quando a pessoa pede.
import QtQuick
import QtQuick.Shapes
import org.serraos.painel
import org.serraos.controles as Controles
import "lugares.js" as Lugares

Item {
    id: raiz

    property var clima: null                 // o Clima do topo
    property string lugar: ""                // o guardado: "nome||latitude||longitude"
    property string unidade: "°C"
    property bool escuro: false
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    property bool peloTeclado: false         // o anel de foco só aparece para quem usa o teclado
    property bool aVista: false
    readonly property real raio: 20 * escala
    signal pedirFechar(string motivo)
    signal escolheu(string lugar, string nome)

    readonly property Controles.CoresDaBandeja cores: Controles.CoresDaBandeja { escuro: raiz.escuro }
    // direto no vidro, sem cartão por baixo, a letra miúda e os botões precisam de um pouco mais para manter 4,5:1 com uma janela preta ou branca atrás
    readonly property color miuda: Qt.rgba(cores.texto.r, cores.texto.g, cores.texto.b, cores.lidas.legendaNoVidro)
    readonly property color miudaDaBusca: Qt.rgba(miuda.r, miuda.g, miuda.b, Math.min(1, miuda.a + 0.06))      // a segunda linha dos resultados, menor
    readonly property color acaoNoVidro: escuro ? cores.acaoNoBotao : Qt.darker(cores.acaoNoVidro, 1.25)

    // ---------------------------------------------------------------- o que há para mostrar
    readonly property int estado: clima ? clima.estado : 0       // 0 sem cidade, 1 carregando, 2 pronto, 3 indisponível
    readonly property bool temLeitura: clima !== null && clima.temperatura !== undefined && clima.temperatura !== null
    readonly property bool pronto: estado === 2 && temLeitura
    property var horas: []
    function reler() { horas = aVista && clima ? clima.proximas() : [] }
    Connections { target: raiz.clima ?? null; function onMudou() { raiz.reler() } }
    // com o painel aberto, a hora que passou sai da faixa. Fechado, nada roda
    Timer {
        id: virada
        onTriggered: { raiz.clima.conferirValidade(); raiz.reler(); raiz.marcarVirada() }
    }
    function marcarVirada() { virada.interval = 3600000 - Date.now() % 3600000 + 500; virada.restart() }
    onAVistaChanged: { if (aVista) { clima.conferirValidade(); marcarVirada() } else virada.stop(); reler() }

    function maiuscula(t) { t = String(t || ""); return t.charAt(0).toUpperCase() + t.slice(1) }
    function grau(v) { return Math.round(v) + "°" }
    function quando(d) {                     // "às 19:20", "ontem às 19:20" ou "em 31/12 às 19:20"
        const h = Qt.formatTime(d, Qt.locale().timeFormat(Locale.ShortFormat).indexOf("AP") >= 0 ? "h:mm AP" : "HH:mm"), dia = (x) => new Date(x.getFullYear(), x.getMonth(), x.getDate(), 12).getTime()
        const n = Math.round((dia(new Date()) - dia(d)) / 86400000)
        return (n === 0 ? "" : n === 1 ? "ontem " : "em " + Qt.formatDate(d, "dd/MM") + " ") + "às " + h
    }
    readonly property bool temExtremos: pronto && clima.maxima !== undefined && clima.maxima !== null && clima.minima !== undefined && clima.minima !== null
    readonly property bool dados: pronto && !escolhendo

    // ---------------------------------------------------------------- escolher a cidade
    property bool escolhendo: false
    property var achados: []
    property string recado: ""
    property bool buscando: false
    function abrirBusca() { achados = []; recado = ""; buscando = false; campo.text = ""; escolhendo = true; campo.forceActiveFocus() }
    function fecharBusca() { escolhendo = false; focar() }
    function buscar() {
        if (campo.text.trim().length < 2) { recado = "Escreva pelo menos duas letras."; return }
        achados = []; recado = "Buscando…"; buscando = true
        clima.buscar(campo.text)
    }
    Connections {
        target: raiz.clima ?? null          // indefinido, o alvo seria este próprio item
        function onLocais(lista, falhou) {
            if (!raiz.buscando) return
            raiz.buscando = false
            raiz.achados = lista
            raiz.recado = lista.length ? "" : !falhou ? "Nenhuma cidade encontrada." : raiz.clima.semRede ? "Sem conexão. Tente de novo quando a rede voltar." : "Não foi possível buscar agora. Tente de novo."
        }
    }
    function escolher(i) {
        const a = achados[i]
        if (!a) return
        escolhendo = false
        raiz.escolheu(a.lugar, a.nome)
        focar()
    }
    function mesmoLugar(a, b) {              // o texto das coordenadas muda de uma busca para outra; o lugar não
        const p = String(a).split("||"), q = String(b).split("||")
        return p.length === 3 && q.length === 3 && Math.abs(p[1] - q[1]) < 0.05 && Math.abs(p[2] - q[2]) < 0.05
    }

    // ---------------------------------------------------------------- foco e teclado
    function focar() { Qt.callLater(() => { const b = vazio.visible ? acaoVazio : mudar; if (b.visible) b.forceActiveFocus(); else raiz.forceActiveFocus() }) }
    function abrir(comTeclado) { escolhendo = false; peloTeclado = comTeclado; aVista = true; focar() }
    Keys.onPressed: (ev) => {
        peloTeclado = true
        if (ev.key === Qt.Key_Escape) { ev.accepted = true; if (escolhendo) fecharBusca(); else pedirFechar("Esc") }
    }

    // ---------------------------------------------------------------- medidas da prévia, a 100%
    readonly property real margem: 12 * escala
    readonly property real dentro: width - 2 * margem
    implicitWidth: 368 * escala
    implicitHeight: pilha.y + pilha.height + margem
    Accessible.role: Accessible.Pane
    Accessible.name: "Tempo"

    Material { anchors.fill: parent; raio: raiz.raio; cores: raiz.cores; comVidro: raiz.comVidro; transparencia: raiz.transparencia }
    MouseArea { anchors.fill: parent; onPressed: raiz.peloTeclado = false }      // cliques no vão não chegam ao que está atrás

    component Letra: Text {
        property real corpo: 13
        color: raiz.cores.texto
        font.pixelSize: Math.round(corpo * raiz.escala)
        wrapMode: Text.Wrap
        Accessible.role: Accessible.StaticText
        Accessible.name: text
    }
    component Risco: Shape {                 // os sinais de linha: lugar, sem conexão
        property string caminho
        property real lado: 18
        property color cor: raiz.cores.texto
        width: lado * raiz.escala; height: width
        preferredRendererType: Shape.CurveRenderer
        ShapePath {
            scale: Qt.size(lado * raiz.escala / 24, lado * raiz.escala / 24)
            strokeColor: cor; strokeWidth: 1.8 * lado * raiz.escala / 24; fillColor: "transparent"; capStyle: ShapePath.RoundCap; joinStyle: ShapePath.RoundJoin
            PathSvg { path: caminho }
        }
    }
    component Cartao: Item {
        property real curva: 14 * raiz.escala
        Rectangle { anchors.fill: parent; radius: parent.curva; color: raiz.cores.veu; visible: raiz.cores.lidas.veu > 0 }
        Rectangle { anchors.fill: parent; radius: parent.curva; color: raiz.cores.cartao; border.width: 1; border.color: raiz.cores.cartaoBorda }
    }
    readonly property string alfinete: "M19.5 10c0 4-7.5 11.5-7.5 11.5S4.5 14 4.5 10a7.5 7.5 0 1 1 15 0ZM15 10a3 3 0 1 1-6 0 3 3 0 0 1 6 0"
    readonly property string cortada: "M3 3l18 18M2 9q1.4-1.4 3.6-2.2M10 5.2Q17 4.4 22 9M5 13q2.2-2 4.4-2.4M16 11q1.4.6 3 2M8.6 16.5Q12 14 15.4 16.5M12 20h.01"

    Column {
        id: pilha
        x: raiz.margem
        y: 13 * raiz.escala
        width: raiz.dentro

        // ---- cabeçalho
        Item {
            width: parent.width
            height: Math.max(26 * raiz.escala, nome.implicitHeight) + 11 * raiz.escala
            Acao {
                id: voltar
                visible: raiz.escolhendo
                x: -1 * raiz.escala; y: (26 * raiz.escala - height) / 2
                painel: raiz
                desenho: "M15 5l-7 7 7 7"
                nome: "Voltar sem mudar a cidade"
                onAcionado: raiz.fecharBusca()
            }
            Risco { visible: !raiz.escolhendo; x: 5 * raiz.escala; y: 4 * raiz.escala; caminho: raiz.alfinete }
            Letra {
                id: nome
                x: 31 * raiz.escala
                y: Math.max(0, (26 * raiz.escala - implicitHeight) / 2)
                width: parent.width - x - 5 * raiz.escala
                corpo: 17
                font.weight: 630
                font.letterSpacing: -0.3 * raiz.escala
                maximumLineCount: 3
                elide: Text.ElideRight
                text: raiz.escolhendo ? (raiz.lugar === "" ? "Escolher local" : "Mudar local") : raiz.lugar === "" ? "Tempo" : Lugares.curto(raiz.lugar)
                Accessible.role: Accessible.Heading
            }
        }

        // ---- agora, com a serra
        Item {
            id: agora
            visible: raiz.dados
            width: parent.width
            height: linhas.y + linhas.height + 38 * raiz.escala
            Serra {
                anchors.fill: parent
                escuro: raiz.escuro
                raio: 14 * raiz.escala
                texto: String(raiz.cores.texto)
                base: raiz.escuro ? "#21303E" : "#F0F4F7"
                fio: raiz.escuro ? Qt.rgba(220 / 255, 239 / 255, 1, 0.196) : Qt.rgba(38 / 255, 58 / 255, 75 / 255, 0.2)
            }
            Column {
                id: linhas
                x: 16 * raiz.escala
                y: 14 * raiz.escala
                width: ceu.x - x - 6 * raiz.escala
                Row {
                    Accessible.role: Accessible.StaticText
                    Accessible.name: raiz.pronto ? "Agora: " + graus.text + " " + raiz.unidade : ""
                    Letra { id: graus; corpo: 51; lineHeight: 51 * raiz.escala; lineHeightMode: Text.FixedHeight; font.letterSpacing: -2.2 * raiz.escala; font.features: { "tnum": 1 }; text: raiz.pronto ? Math.round(raiz.clima.temperatura) : ""; Accessible.ignored: true }
                    Letra { corpo: 26; y: 5 * raiz.escala; font.letterSpacing: -raiz.escala; text: " " + raiz.unidade; Accessible.ignored: true }
                }
                Item { width: 1; height: raiz.escala }
                Letra { width: parent.width; corpo: 15; font.weight: 600; text: raiz.pronto ? raiz.maiuscula(raiz.clima.condicao) : "" }
                Item { width: 1; height: 5 * raiz.escala }
                Letra {
                    visible: raiz.temExtremos
                    width: parent.width
                    corpo: 12.5; font.weight: 520
                    text: raiz.temExtremos ? "Máx. " + raiz.grau(raiz.clima.maxima) + "\u2002·\u2002Mín. " + raiz.grau(raiz.clima.minima) : ""
                    Accessible.name: raiz.temExtremos ? "Máxima de " + raiz.grau(raiz.clima.maxima) + ", mínima de " + raiz.grau(raiz.clima.minima) : ""
                }
            }
            Ceu {
                id: ceu
                x: parent.width - width - 23 * raiz.escala
                y: 25 * raiz.escala
                tamanho: 80 * raiz.escala
                escuro: raiz.escuro
                icone: raiz.pronto ? raiz.clima.icone : ""
            }
        }

        // ---- as próximas horas
        Item { visible: faixa.visible; width: 1; height: 9 * raiz.escala }
        Cartao {
            id: faixa
            visible: raiz.dados && raiz.horas.length === 4
            width: parent.width
            height: celulas.height + 14 * raiz.escala
            Accessible.role: Accessible.List
            Accessible.name: "Próximas horas"
            Row {
                id: celulas
                x: 7 * raiz.escala; y: 7 * raiz.escala
                Repeater {
                    model: faixa.visible ? [{ hora: "Agora", temperatura: raiz.clima.temperatura, icone: raiz.clima.icone, condicao: raiz.clima.condicao }].concat(raiz.horas) : []
                    Item {
                        id: celula
                        required property var modelData
                        required property int index
                        width: (raiz.dentro - 14 * raiz.escala) / 5
                        height: coluna.height + 12 * raiz.escala
                        Accessible.role: Accessible.ListItem
                        Accessible.name: modelData.hora + ": " + raiz.grau(modelData.temperatura) + ", " + modelData.condicao
                        Rectangle { visible: celula.index === 0 && raiz.cores.lidas.veu > 0; anchors.fill: parent; radius: 10 * raiz.escala; color: raiz.cores.veu }
                        Rectangle { visible: celula.index === 0; anchors.fill: parent; radius: 10 * raiz.escala; color: raiz.cores.sobre }
                        Column {
                            id: coluna
                            y: 6 * raiz.escala
                            width: parent.width
                            spacing: 6 * raiz.escala
                            Letra { width: parent.width; horizontalAlignment: Text.AlignHCenter; corpo: 12; font.weight: 520; text: celula.modelData.hora; color: celula.index === 0 || raiz.cores.lidas.veu > 0 ? raiz.cores.texto : raiz.cores.apoioLido; Accessible.ignored: true }
                            Ceu { anchors.horizontalCenter: parent.horizontalCenter; tamanho: 29 * raiz.escala; escuro: raiz.escuro; icone: celula.modelData.icone }
                            Letra { width: parent.width; horizontalAlignment: Text.AlignHCenter; corpo: 14; font.weight: 620; text: raiz.grau(celula.modelData.temperatura); Accessible.ignored: true }
                        }
                    }
                }
            }
        }

        // ---- sem atualizar, mas com a última leitura ainda válida
        Item { visible: aviso.visible; width: 1; height: 9 * raiz.escala }
        Cartao {
            id: aviso
            visible: raiz.dados && raiz.clima.atrasado
            curva: 11 * raiz.escala
            width: parent.width
            height: dizer.implicitHeight + 18 * raiz.escala
            Risco { x: 10 * raiz.escala; anchors.verticalCenter: parent.verticalCenter; caminho: raiz.cortada }
            Letra { id: dizer; x: 36 * raiz.escala; anchors.verticalCenter: parent.verticalCenter; width: parent.width - x - 10 * raiz.escala; corpo: 12.5; text: (raiz.clima && raiz.clima.semRede ? "Sem conexão" : "Não foi possível atualizar") + " · Últimos dados disponíveis" }
        }

        // ---- rodapé
        Item {
            visible: raiz.dados
            width: parent.width
            height: Math.max(credito.implicitHeight, mudar.height) + 14 * raiz.escala
            Letra {
                id: credito
                x: 4 * raiz.escala
                y: 12 * raiz.escala + (parent.height - 14 * raiz.escala - implicitHeight) / 2
                width: mudar.x - x - 8 * raiz.escala
                corpo: 12
                color: raiz.miuda
                text: raiz.pronto ? "Atualizado " + raiz.quando(raiz.clima.atualizado) + (raiz.clima.credito ? "\n" + raiz.clima.credito : "") : ""
            }
            Acao {
                id: mudar
                x: parent.width - width - 4 * raiz.escala
                y: 12 * raiz.escala + (parent.height - 14 * raiz.escala - height) / 2
                painel: raiz
                texto: "Mudar local"
                nome: "Mudar local. Agora: " + Lugares.curto(raiz.lugar)
                onAcionado: raiz.abrirBusca()
            }
        }

        // ---- sem nada para mostrar: sem cidade, carregando ou sem dados atuais
        Cartao {
            id: vazio
            visible: !raiz.escolhendo && !raiz.pronto
            width: parent.width
            height: miolo.height + 36 * raiz.escala
            Column {
                id: miolo
                x: 12 * raiz.escala; y: 18 * raiz.escala
                width: parent.width - 2 * x
                Risco { anchors.horizontalCenter: parent.horizontalCenter; lado: 35; caminho: raiz.estado === 3 ? raiz.cortada : "M7 18a5 5 0 0 1-1-10 6 6 0 0 1 11 1 4.5 4.5 0 1 1 .5 9Z" }
                Item { width: 1; height: 10 * raiz.escala }
                Letra { width: parent.width; horizontalAlignment: Text.AlignHCenter; corpo: 16; font.weight: 620; text: ["Escolha uma cidade", "Buscando o tempo…", "", "Tempo indisponível"][raiz.estado] }
                Item { width: 1; height: 4 * raiz.escala }
                Letra {
                    width: parent.width; horizontalAlignment: Text.AlignHCenter
                    corpo: 13; color: raiz.cores.apoioLido
                    text: raiz.estado === 0 ? "Ela vale para todo o sistema: o tempo, a previsão e o nascer e o pôr do sol."
                        : raiz.estado === 1 ? "Os dados chegam em instantes."
                        : raiz.estado === 3 && raiz.temLeitura ? "Última leitura " + raiz.quando(raiz.clima.atualizado) + ": " + raiz.grau(raiz.clima.temperatura) + (raiz.clima.condicao ? ", " + raiz.clima.condicao : "") + "."
                        : (raiz.clima && raiz.clima.semRede ? "Sem conexão. " : "") + "Ainda não há dados desta cidade."
                }
                Item { width: 1; height: 12 * raiz.escala }
                Acao { id: acaoVazio; anchors.horizontalCenter: parent.horizontalCenter; painel: raiz; texto: raiz.estado === 0 ? "Escolher local" : "Mudar local"; onAcionado: raiz.abrirBusca() }
            }
        }

        // ---- a busca
        Item {
            visible: raiz.escolhendo
            width: parent.width
            height: 36 * raiz.escala
            Rectangle {
                width: parent.width - botaoBuscar.width - 8 * raiz.escala
                height: parent.height
                radius: 10 * raiz.escala
                color: raiz.cores.fundoDoCampo
                border.width: campo.activeFocus ? 2 : 0
                border.color: raiz.cores.destaque
                TextInput {
                    id: campo
                    anchors.fill: parent
                    anchors.leftMargin: 11 * raiz.escala; anchors.rightMargin: 11 * raiz.escala
                    verticalAlignment: TextInput.AlignVCenter
                    clip: true
                    maximumLength: 80
                    activeFocusOnTab: true
                    selectByMouse: true
                    color: raiz.cores.texto
                    selectionColor: raiz.cores.destaque
                    selectedTextColor: raiz.cores.sobreAcao
                    font.pixelSize: Math.round(14 * raiz.escala)
                    Accessible.role: Accessible.EditableText
                    Accessible.name: "Cidade"
                    onAccepted: raiz.buscar()
                    Keys.onDownPressed: if (raiz.achados.length) { raiz.peloTeclado = true; lista.forceActiveFocus() }
                    Letra { anchors.fill: parent; verticalAlignment: Text.AlignVCenter; visible: campo.text === ""; corpo: 14; color: raiz.miuda; text: "Cidade"; Accessible.ignored: true }
                }
            }
            Acao { id: botaoBuscar; anchors.right: parent.right; height: parent.height; painel: raiz; texto: "Buscar"; enabled: !raiz.buscando; onAcionado: raiz.buscar() }
        }
        Letra { visible: raiz.escolhendo && raiz.recado !== ""; x: 5 * raiz.escala; width: parent.width - 2 * x; topPadding: 12 * raiz.escala; bottomPadding: 4 * raiz.escala; color: raiz.miuda; text: raiz.recado }
        Item { visible: lista.visible; width: 1; height: 8 * raiz.escala }
        ListView {
            id: lista
            visible: raiz.escolhendo && raiz.achados.length > 0
            width: parent.width
            height: Math.min(contentHeight, 300 * raiz.escala)
            clip: true
            boundsBehavior: Flickable.StopAtBounds
            activeFocusOnTab: true
            keyNavigationEnabled: true
            model: raiz.achados
            Accessible.role: Accessible.List
            Accessible.name: "Cidades encontradas"
            Keys.onPressed: (ev) => {
                raiz.peloTeclado = true
                if (ev.key === Qt.Key_Return || ev.key === Qt.Key_Enter || ev.key === Qt.Key_Space) { ev.accepted = true; if (!ev.isAutoRepeat) raiz.escolher(currentIndex) }
            }
            delegate: Item {
                id: achado
                required property var modelData
                required property int index
                readonly property bool atual: raiz.mesmoLugar(modelData.lugar, raiz.lugar)
                width: ListView.view.width
                height: textos.height + 16 * raiz.escala
                Accessible.role: Accessible.ListItem
                Accessible.name: modelData.nome + (atual ? ", cidade atual" : "")
                Accessible.onPressAction: raiz.escolher(index)
                Rectangle { visible: (sob.containsMouse || achado.atual) && raiz.cores.lidas.veu > 0; anchors.fill: parent; anchors.margins: 1; radius: 9 * raiz.escala; color: raiz.cores.veu }
                Rectangle {
                    anchors.fill: parent; anchors.margins: 1; radius: 9 * raiz.escala
                    color: sob.containsMouse || achado.atual ? raiz.cores.sobre : "transparent"
                    border.width: 2
                    border.color: lista.activeFocus && raiz.peloTeclado && lista.currentIndex === achado.index ? raiz.cores.destaque : "transparent"
                }
                Column {
                    id: textos
                    x: 11 * raiz.escala; y: 8 * raiz.escala
                    width: parent.width - x - (achado.atual ? 36 : 11) * raiz.escala
                    spacing: raiz.escala
                    Letra { width: parent.width; corpo: 14; text: Lugares.curto(achado.modelData.nome); Accessible.ignored: true }
                    Letra { visible: text !== ""; width: parent.width; corpo: 12; color: sob.containsMouse || achado.atual ? raiz.cores.texto : raiz.miudaDaBusca; text: Lugares.onde(achado.modelData.nome); Accessible.ignored: true }
                }
                Risco { visible: achado.atual; anchors.right: parent.right; anchors.rightMargin: 11 * raiz.escala; anchors.verticalCenter: parent.verticalCenter; lado: 16; caminho: "M5 12l4 4L19 6" }
                MouseArea { id: sob; anchors.fill: parent; hoverEnabled: true; onPressed: raiz.peloTeclado = false; onClicked: raiz.escolher(achado.index) }
            }
        }
    }
}
