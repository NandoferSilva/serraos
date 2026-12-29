// SerraOS — miniaturas da Dock: os controles embaixo de uma janela (Estudo 03). A sessão e os fluxos já
// chegam com o dono certo (Midia.qml). O pedido vai ao objeto da sessão, preso ao nome dela no sistema: se ela
// some, o objeto some junto, e o pedido não tem como ir parar em outra janela.
// Uma linha só: anterior, reproduzir ou pausar (no centro) e próximo; à direita, o alto-falante, que abre a coluna do
// volume sobre a imagem (Volume.qml, posta pelo Seletor). O botão do meio nele silencia; a roda abre a coluna e ajusta.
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
    property string escolhida: ""                    // pelo teclado: ant, toca, prox, som (e, com a coluna aberta, vol e mudo)
    property bool volumeAberto: false
    signal volumePedido()                            // abrir ou fechar a coluna
    signal rodada(real angulo)                       // a roda sobre o alto-falante

    readonly property bool tocando: !!sessao && sessao.playbackStatus === Mpris.PlaybackStatus.Playing
    readonly property bool comSom: fluxos.length > 0
    readonly property var partes: {
        const l = []
        if (sessao) {
            if (sessao.canGoPrevious) l.push("ant")
            if (tocando ? sessao.canPause : sessao.canPlay) l.push("toca")
            if (sessao.canGoNext) l.push("prox")
        }
        if (comSom) l.push("som")
        return l
    }
    // cada botão tem o seu lugar, haja ou não os outros: pausar pode encerrar o som, e nada anda sob o ponteiro
    implicitHeight: (sessao || comSom ? 40 : 0) * escala

    function acionar(p) {
        if (partes.concat(comSom ? ["vol", "mudo"] : []).indexOf(p) < 0) return false
        if (p === "ant") sessao.Previous()
        else if (p === "prox") sessao.Next()
        else if (p === "toca") tocando ? sessao.Pause() : sessao.Play()
        else if (p === "som") volumePedido()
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
    // só o nível: quem está mudo continua mudo até reativar, e zero não é mudo. Acima de 100%, que outro programa pode ter
    // posto, o valor aparece como é e daqui só desce
    function por(v) {
        v = Math.max(0, Math.min(Math.max(100, volume), Math.round(v)))
        if (!comSom || v === mostrado) return
        ensaio = v
        assentar.restart()
        const novo = Math.round(v / 100 * cheio), m = maior
        for (const f of fluxos) f.model.Volume = m > 0 && novo > 0 ? Math.round(f.volume / m * novo) : novo
    }
    // um gesto vale para quem estava ali quando ele começou. Se a sessão ou o som mudou no meio, o gesto morre: nunca
    // passa para outra janela nem para outra mídia
    function dono(p) { return p === "som" || p === "mudo" || p === "vol" ? fluxos.slice() : sessao }
    function aindaVale(p, d) {
        if (p === "som" || p === "mudo" || p === "vol") return !!d && d.length > 0 && d.every(f => fluxos.indexOf(f) >= 0)
        return !!d && d === sessao
    }
    function ajustar(d) { if (d < 0 || mostrado < 100) por(d > 0 ? Math.min(100, mostrado + d) : mostrado + d); return true }
    property real resto: 0                           // a roda fina de um touchpad soma até dar um passo
    function rodar(angulo) {
        resto += angulo / 60                         // 2% por estalo
        const n = Math.trunc(resto)
        if (n !== 0) { resto -= n; ajustar(n) }
    }

    component Desenho: Shape {
        id: desenho
        property string nome
        property color cor
        property real tamanho: 19
        readonly property bool linha: nome === "som" || nome === "som1" || nome === "som0" || nome === "mudo"
        readonly property var formas: ({
            toca: "M7 4.8a1 1 0 0 1 1.53-.85l11 7.2a1 1 0 0 1 0 1.7l-11 7.2A1 1 0 0 1 7 19.2Z",
            pausa: "M6.9 4.5h2.3a1.1 1.1 0 0 1 1.1 1.1v12.8a1.1 1.1 0 0 1-1.1 1.1h-2.3a1.1 1.1 0 0 1-1.1-1.1v-12.8a1.1 1.1 0 0 1 1.1-1.1Z M14.8 4.5h2.3a1.1 1.1 0 0 1 1.1 1.1v12.8a1.1 1.1 0 0 1-1.1 1.1h-2.3a1.1 1.1 0 0 1-1.1-1.1v-12.8a1.1 1.1 0 0 1 1.1-1.1Z",
            prox: "M18.6 5h.8a.9.9 0 0 1 .9.9v12.2a.9.9 0 0 1-.9.9h-.8a.9.9 0 0 1-.9-.9v-12.2a.9.9 0 0 1 .9-.9Z M4 6a1 1 0 0 1 1.5-.86l10 6a1 1 0 0 1 0 1.72l-10 6A1 1 0 0 1 4 18Z",
            som: "M3 9v6h4l5 4V5L7 9Z M15.6 9q3 3 0 6 M18 6q6 6 0 12",
            som0: "M3 9v6h4l5 4V5L7 9Z",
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
        property bool aberta: false
        readonly property bool vale: raiz.partes.indexOf(parte) >= 0
        visible: vale                                // sem botões inativos; o lugar dos outros não muda
        hoverEnabled: true
        property var doGesto: null
        onPressed: doGesto = raiz.dono(parte)
        acceptedButtons: parte === "som" ? Qt.LeftButton | Qt.MiddleButton : Qt.LeftButton
        onClicked: (m) => { if (raiz.aindaVale(parte, doGesto)) raiz.acionar(m.button === Qt.MiddleButton ? "mudo" : parte); doGesto = null }
        onWheel: (w) => { if (parte === "som") raiz.rodada(w.angleDelta.y); else w.accepted = false }
        Accessible.role: Accessible.Button
        Accessible.name: rotulo + " · " + raiz.nome
        Accessible.onPressAction: raiz.acionar(parte)
        Rectangle {
            anchors.fill: parent
            radius: height / 2
            color: botao.cheia ? raiz.cores.acao : raiz.cores.trilho
            visible: botao.cheia || botao.aberta || botao.containsMouse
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
        width: parent.width
        height: 37 * raiz.escala
        Botao {
            anchors.verticalCenter: parent.verticalCenter
            anchors.right: principal.left
            anchors.rightMargin: 3 * raiz.escala
            width: 32 * raiz.escala; height: width
            parte: "ant"; rotulo: "Anterior"; desenho: "ant"
        }
        Botao {
            id: principal
            anchors.centerIn: parent
            width: 33 * raiz.escala; height: width
            cheia: true
            parte: "toca"; rotulo: raiz.tocando ? "Pausar" : "Reproduzir"
            desenho: raiz.tocando ? "pausa" : "toca"
            tamanhoDoDesenho: 20
        }
        Botao {
            anchors.verticalCenter: parent.verticalCenter
            anchors.left: principal.right
            anchors.leftMargin: 3 * raiz.escala
            width: 32 * raiz.escala; height: width
            parte: "prox"; rotulo: "Próximo"; desenho: "prox"
        }
        Botao {
            id: som
            anchors.verticalCenter: parent.verticalCenter
            anchors.right: parent.right
            anchors.rightMargin: 22 * raiz.escala    // no eixo da coluna que abre acima dele
            width: 32 * raiz.escala; height: width
            aberta: raiz.volumeAberto
            parte: "som"; rotulo: (raiz.mudo ? "Mudo" : "Volume") + " · " + raiz.mostrado + "%"
            desenho: raiz.mudo ? "mudo" : raiz.mostrado === 0 ? "som0" : raiz.mostrado > 45 ? "som" : "som1"
            tamanhoDoDesenho: 17
            Accessible.description: raiz.volumeAberto ? "Ajuste de volume aberto" : "Abre o ajuste de volume"
        }
    }
    function noSom(x, y) { return som.visible && som.contains(raiz.mapToItem(som, x, y)) }
}
