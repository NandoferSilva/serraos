// SerraOS — miniaturas da Dock: os controles embaixo de uma janela (Estudo 03). A sessão e os fluxos já
// chegam com o dono certo (Midia.qml). O pedido vai ao objeto da sessão, preso ao nome dela no sistema: se ela
// some, o objeto some junto, e o pedido não tem como ir parar em outra janela.
import QtQuick
import QtQuick.Shapes
import org.kde.plasma.private.mpris as Mpris
import org.serraos.painel

Item {
    id: raiz
    property Cores cores
    property real escala: 1
    property string nome                             // o título da janela, para o leitor de tela
    property var sessao: null
    property var fluxos: []
    property int cheio: 65536
    property string escolhida: ""                    // pelo teclado: ant, toca, prox, mudo, vol

    readonly property bool tocando: !!sessao && sessao.playbackStatus === Mpris.PlaybackStatus.Playing
    readonly property bool comSom: fluxos.length > 0
    readonly property var partes: {
        const l = []
        if (sessao) {
            if (sessao.canGoPrevious && (!numaLinha || comFaixas)) l.push("ant")
            if (tocando ? sessao.canPause : sessao.canPlay) l.push("toca")
            if (sessao.canGoNext && (!numaLinha || comFaixas)) l.push("prox")
        }
        if (comSom) l.push("mudo", "vol")
        return l
    }
    // com sessão, a linha do volume tem lugar guardado: pausar pode encerrar o som, e os botões não devem andar
    implicitHeight: (numaLinha ? (sessao || comSom ? 40 : 0) : sessao ? 75 : comSom ? 33 : 0) * escala
    // numa linha só: anterior, tocar, próximo e volume. O lugar de anterior e próximo existe se a sessão os oferece, e fica
    // guardado depois: um clique não muda o lugar do seguinte. Se chegarem com o ponteiro nos controles, esperam ele sair
    property bool numaLinha: false
    readonly property bool temFaixas: !!sessao && (sessao.canGoPrevious || sessao.canGoNext)
    property bool comFaixas: false
    function reservar() { if (temFaixas && !naLinha.hovered) comFaixas = true }
    onTemFaixasChanged: reservar()
    onSessaoChanged: { comFaixas = false; reservar() }
    Component.onCompleted: reservar()
    HoverHandler { id: naLinha; onHoveredChanged: raiz.reservar() }
    readonly property real fimDoTransporte: (!sessao ? 9 : comFaixas ? 110 : 42) * escala

    function acionar(p) {
        if (partes.indexOf(p) < 0) return false
        if (p === "ant") sessao.Previous()
        else if (p === "prox") sessao.Next()
        else if (p === "toca") tocando ? sessao.Pause() : sessao.Play()
        else if (p === "mudo") { const m = mudo; for (const f of fluxos) m ? f.unmute() : f.mute() }
        return true
    }
    // ---- volume: o dos fluxos deste processo, com a mesma conta do Plasma (proporcional ao mais alto)
    readonly property bool mudo: comSom && fluxos.every(f => f.muted)
    readonly property int maior: fluxos.reduce((m, f) => Math.max(m, f.volume), 0)
    readonly property int volume: Math.round(maior / cheio * 100)
    property int ensaio: -1                          // sob o dedo; -1 = o valor real
    readonly property int mostrado: ensaio >= 0 ? ensaio : volume
    onVolumeChanged: if (assentar.running && volume === ensaio) { assentar.stop(); ensaio = -1 }
    Timer { id: assentar; interval: 900; onTriggered: raiz.ensaio = -1 }
    function por(v) {
        v = Math.max(0, Math.min(100, Math.round(v)))
        if (!comSom || v === mostrado) return
        ensaio = v
        assentar.restart()
        const novo = Math.round(v / 100 * cheio), m = maior
        for (const f of fluxos) {
            f.model.Volume = m > 0 && novo > 0 ? Math.min(cheio, Math.round(f.volume / m * novo)) : novo
            f.model.Muted = v === 0
        }
    }
    // um gesto vale para quem estava ali quando ele começou. Se a sessão ou o som mudou no meio, o gesto morre: nunca
    // passa para outra janela nem para outra mídia
    function dono(p) { return p === "mudo" || p === "vol" ? fluxos.slice() : sessao }
    function aindaVale(p, d) {
        if (p === "mudo" || p === "vol") return !!d && d.length > 0 && d.every(f => fluxos.indexOf(f) >= 0)
        return !!d && d === sessao
    }
    function ajustar(d) { por(Math.min(100, mostrado) + d); return true }

    component Desenho: Shape {
        id: desenho
        property string nome
        property color cor
        property real tamanho: 19
        readonly property bool linha: nome === "som" || nome === "som1" || nome === "mudo"
        readonly property var formas: ({
            toca: "M7 4.8a1 1 0 0 1 1.53-.85l11 7.2a1 1 0 0 1 0 1.7l-11 7.2A1 1 0 0 1 7 19.2Z",
            pausa: "M6.9 4.5h2.3a1.1 1.1 0 0 1 1.1 1.1v12.8a1.1 1.1 0 0 1-1.1 1.1h-2.3a1.1 1.1 0 0 1-1.1-1.1v-12.8a1.1 1.1 0 0 1 1.1-1.1Z M14.8 4.5h2.3a1.1 1.1 0 0 1 1.1 1.1v12.8a1.1 1.1 0 0 1-1.1 1.1h-2.3a1.1 1.1 0 0 1-1.1-1.1v-12.8a1.1 1.1 0 0 1 1.1-1.1Z",
            prox: "M18.6 5h.8a.9.9 0 0 1 .9.9v12.2a.9.9 0 0 1-.9.9h-.8a.9.9 0 0 1-.9-.9v-12.2a.9.9 0 0 1 .9-.9Z M4 6a1 1 0 0 1 1.5-.86l10 6a1 1 0 0 1 0 1.72l-10 6A1 1 0 0 1 4 18Z",
            som: "M3 9v6h4l5 4V5L7 9Z M15.6 9q3 3 0 6 M18 6q6 6 0 12",
            som1: "M3 9v6h4l5 4V5L7 9Z M15.6 9q3 3 0 6",
            mudo: "M3 9v6h4l5 4V5L7 9Z M16 10l5 5 M21 10l-5 5"
        })
        width: 24; height: 24
        scale: tamanho / 24 * raiz.escala
        preferredRendererType: Shape.CurveRenderer
        transform: Scale { origin.x: 12; xScale: desenho.nome === "ant" ? -1 : 1 }
        ShapePath {
            strokeColor: desenho.linha ? desenho.cor : "transparent"
            strokeWidth: desenho.linha ? 1.85 : 0
            fillColor: desenho.linha ? "transparent" : desenho.cor
            capStyle: ShapePath.RoundCap
            joinStyle: ShapePath.RoundJoin
            PathSvg { path: desenho.formas[desenho.nome === "ant" ? "prox" : desenho.nome] || "" }
        }
    }
    component Botao: MouseArea {
        id: botao
        property string parte
        property string rotulo
        property string desenho
        property real tamanhoDoDesenho: 19
        property bool cheia: false                   // a ação principal, destacada
        readonly property bool vale: raiz.partes.indexOf(parte) >= 0
        visible: vale                                // sem botões inativos; o lugar dos outros não muda
        hoverEnabled: true
        property var doGesto: null
        onPressed: doGesto = raiz.dono(parte)
        onClicked: { if (raiz.aindaVale(parte, doGesto)) raiz.acionar(parte); doGesto = null }
        Accessible.role: Accessible.Button
        Accessible.name: rotulo + " · " + raiz.nome
        Accessible.onPressAction: raiz.acionar(parte)
        Rectangle {
            anchors.fill: parent
            radius: height / 2
            color: botao.cheia ? raiz.cores.acao : raiz.cores.trilho
            visible: botao.cheia || botao.containsMouse
            opacity: botao.pressed ? 0.8 : 1
        }
        Rectangle {
            anchors.fill: parent
            anchors.margins: -3
            radius: height / 2
            color: "transparent"
            border.width: 2
            border.color: raiz.cores.destaque
            visible: raiz.escolhida === botao.parte
        }
        Desenho {
            anchors.centerIn: parent
            nome: botao.desenho
            cor: botao.cheia ? raiz.cores.sobreAcao : raiz.cores.texto
            tamanho: botao.tamanhoDoDesenho
        }
    }
    MouseArea { anchors.fill: parent; acceptedButtons: Qt.LeftButton | Qt.RightButton | Qt.MiddleButton }     // errar um botão não ativa a janela

    Item {
        id: transporte
        visible: raiz.sessao !== null
        width: parent.width
        height: (raiz.numaLinha ? 37 : 39) * raiz.escala
        Botao {
            anchors.verticalCenter: parent.verticalCenter
            anchors.right: principal.left
            anchors.rightMargin: (raiz.numaLinha ? 4 : 8) * raiz.escala
            width: 32 * raiz.escala; height: width
            parte: "ant"; rotulo: "Anterior"; desenho: "ant"
        }
        Botao {
            id: principal
            x: raiz.numaLinha ? (raiz.comFaixas ? 41 : 9) * raiz.escala : (parent.width - width) / 2
            anchors.verticalCenter: parent.verticalCenter
            width: 33 * raiz.escala; height: width
            cheia: true
            parte: "toca"; rotulo: raiz.tocando ? "Pausar" : "Reproduzir"
            desenho: raiz.tocando ? "pausa" : "toca"
            tamanhoDoDesenho: 20
        }
        Botao {
            anchors.verticalCenter: parent.verticalCenter
            anchors.left: principal.right
            anchors.leftMargin: (raiz.numaLinha ? 4 : 8) * raiz.escala
            width: 32 * raiz.escala; height: width
            parte: "prox"; rotulo: "Próximo"; desenho: "prox"
        }
    }
    Item {
        id: som
        visible: raiz.comSom
        x: raiz.numaLinha ? raiz.fimDoTransporte + (raiz.sessao ? 8 * raiz.escala : 0) : 9 * raiz.escala
        y: !raiz.numaLinha && raiz.sessao ? 42 * raiz.escala : 0
        width: parent.width - x - 9 * raiz.escala
        height: (raiz.numaLinha ? 37 : 28) * raiz.escala
        Botao {
            id: alto
            x: -4 * raiz.escala
            anchors.verticalCenter: parent.verticalCenter
            width: 27 * raiz.escala; height: width
            parte: "mudo"; rotulo: raiz.mudo ? "Restaurar som" : "Silenciar"
            desenho: raiz.mudo || raiz.mostrado === 0 ? "mudo" : raiz.mostrado > 45 ? "som" : "som1"
            tamanhoDoDesenho: 17
        }
        Text {
            id: numero
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            width: (raiz.numaLinha ? 31 : 34) * raiz.escala
            horizontalAlignment: Text.AlignRight
            text: raiz.mostrado + "%"
            textFormat: Text.PlainText
            color: raiz.cores.apoio
            font.pixelSize: Math.round(11 * raiz.escala)
            font.weight: 500
            font.features: { "tnum": 1 }
        }
        Item {
            id: pista
            anchors.left: alto.right
            anchors.leftMargin: 5 * raiz.escala
            anchors.right: numero.left
            anchors.rightMargin: 5 * raiz.escala
            height: parent.height
            opacity: raiz.mudo ? 0.5 : 1
            readonly property real fracao: Math.max(0, Math.min(100, raiz.mostrado)) / 100
            readonly property int value: raiz.mostrado
            readonly property int minimumValue: 0
            readonly property int maximumValue: 100
            Accessible.role: Accessible.Slider
            Accessible.name: "Volume · " + raiz.nome
            Accessible.description: (raiz.mudo ? "Mudo, " : "") + raiz.mostrado + "%"
            Rectangle {
                anchors.verticalCenter: parent.verticalCenter
                width: parent.width; height: 4 * raiz.escala; radius: height / 2
                color: raiz.cores.trilhoBarra
            }
            Rectangle {
                anchors.verticalCenter: parent.verticalCenter
                width: cursor.x + cursor.width / 2; height: 4 * raiz.escala; radius: height / 2
                color: raiz.cores.destaqueBarra
            }
            Rectangle {
                id: cursor
                x: pista.fracao * (parent.width - width)
                anchors.verticalCenter: parent.verticalCenter
                width: 13 * raiz.escala; height: width; radius: width / 2
                color: "#F7FBFF"
                border.width: 1
                border.color: Qt.rgba(24 / 255, 55 / 255, 80 / 255, 0.16)
            }
            Rectangle {
                anchors.fill: parent
                anchors.topMargin: 4 * raiz.escala
                anchors.bottomMargin: 4 * raiz.escala
                anchors.leftMargin: -4
                anchors.rightMargin: -4
                radius: 8
                color: "transparent"
                border.width: 2
                border.color: raiz.cores.destaque
                visible: raiz.escolhida === "vol"
            }
            MouseArea {
                anchors.fill: parent
                preventStealing: true
                property real folga: 0
                function valor(x) { return 100 * (x - folga - cursor.width / 2) / (pista.width - cursor.width) }
                property var doGesto: null
                onPressed: (m) => {
                    doGesto = raiz.dono("vol")
                    const d = m.x - (cursor.x + cursor.width / 2)
                    folga = Math.abs(d) <= cursor.width / 2 + 2 ? d : 0
                    if (folga === 0 && d !== 0) raiz.por(valor(m.x))
                }
                onPositionChanged: (m) => {
                    if (!doGesto) return
                    if (raiz.aindaVale("vol", doGesto)) raiz.por(valor(m.x))
                    else { doGesto = null; raiz.ensaio = -1 }
                }
                onReleased: doGesto = null
                onCanceled: doGesto = null
            }
        }
    }
}
