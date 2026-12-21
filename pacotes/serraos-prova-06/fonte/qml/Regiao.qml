// SerraOS — prova 0.6 r6: escolhe branco ou grafite para um grupo do topo lendo, no próprio
// arquivo do papel de parede, a faixa de 20 px atrás dele (percentis 5 e 95, como a prévia).
// Recalcula só quando o papel de parede, o tema, a tela ou a largura do grupo mudam.
import QtQuick
import QtQuick.Window
import org.serraos.topo

Item {
    id: raiz

    property Item alvo
    property Item extra: null      // outro item que entra na mesma faixa (a bandeja, no "mostrar")
    property real recuo: 6
    property real limite: 4.5
    visible: false
    readonly property var janela: Window.window

    property var resultado: ({ tinta: Paisagem.modo === "grafite" ? "grafite" : "branco", guarda: "normal", disponivel: false })
    readonly property string tinta: resultado.tinta || "branco"
    readonly property string guarda: resultado.guarda || "normal"

    function naTela(item) {
        const j = Window.window
        if (!j || !item) {
            return null
        }
        const p = item.mapToItem(null, 0, 0)
        return Qt.rect(p.x + j.x - Screen.virtualX, p.y + j.y - Screen.virtualY, item.width, item.height)
    }

    function medir() {
        if (!alvo || alvo.width <= 0) {
            return
        }
        let r = naTela(alvo)
        if (!r) {
            return
        }
        if (extra && extra.visible && extra.width > 0) {
            const e = naTela(extra)
            const x0 = Math.min(r.x, e.x), x1 = Math.max(r.x + r.width, e.x + e.width)
            r = Qt.rect(x0, r.y, x1 - x0, r.height)
        }
        const centro = r.y + r.height / 2
        resultado = Paisagem.analisar(r.x + recuo, centro - 10, Math.max(1, r.width - 2 * recuo), 20, Screen.width, Screen.height, limite)
    }

    Timer {
        id: espera
        interval: 150
        onTriggered: raiz.medir()
    }
    function agendar() {
        espera.restart()
    }

    // posição: o grupo e até quatro níveis acima dele (a fileira do painel move os grupos)
    property var ligados: []
    function ligar() {
        for (const o of ligados) {
            try { o.xChanged.disconnect(agendar); o.widthChanged.disconnect(agendar) } catch (e) {}
        }
        const lista = []
        for (const base of [alvo, extra]) {
            let p = base
            for (let i = 0; p && i < 5; ++i, p = p.parent) {
                p.xChanged.connect(agendar)
                p.widthChanged.connect(agendar)
                lista.push(p)
            }
        }
        ligados = lista
        agendar()
    }
    onAlvoChanged: ligar()
    onExtraChanged: ligar()
    Connections {
        target: Paisagem
        function onMudou() { raiz.agendar() }
    }
    Connections {
        target: raiz.janela
        ignoreUnknownSignals: true
        function onWidthChanged() { raiz.agendar() }
        function onScreenChanged() { raiz.agendar() }
    }
    Component.onCompleted: ligar()
}
