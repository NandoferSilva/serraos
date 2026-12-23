// SerraOS — Pure Glass 0.6 · r7: escolhe a cor de um grupo do topo (tempo, hora ou bandeja) com a regra
// única do Paisagem.avaliar. O grupo informa as suas células (cada algarismo numa caixa estável,
// o símbolo do tempo, cada ícone da bandeja) em coordenadas do próprio item; aqui viram
// coordenadas da tela. Recalcula só por evento: papel de parede, tema, tela, tamanho do texto ou
// posição/largura do grupo.
import QtQuick
import QtQuick.Window
import org.serraos.topo

Item {
    id: raiz

    property string grupo: "grupo"
    property Item alvo                 // item que se move com o grupo (para observar a posição)
    property Item extra: null          // outro item observado (a bandeja, no "mostrar")
    // function () → [{ item, x, y, w, h, limite, nome }] (x/y/w/h no sistema do item)
    property var celulas: function () { return [] }
    visible: false
    readonly property var janela: Window.window

    property var resultado: ({ tinta: Paisagem.modo === "grafite" ? "grafite" : "branco", cor: Paisagem.modo === "grafite" ? "#1C1D20" : "#FFFFFF",
                               acabamento: "normal", opacidadeBorda: 0, disponivel: false })
    readonly property string tinta: resultado.tinta || "branco"
    readonly property color cor: resultado.cor || "#FFFFFF"
    readonly property string acabamento: resultado.acabamento || "normal"
    readonly property color corBorda: resultado.corBorda || "transparent"
    readonly property real opacidadeBorda: resultado.opacidadeBorda || 0
    // compatibilidade com o desenho da r6 (guarda "borda" liga o contorno)
    readonly property string guarda: acabamento === "borda" ? "borda" : "normal"

    function naTela(item, x, y, w, h) {
        const j = Window.window
        if (!j || !item) {
            return null
        }
        let p
        try {
            p = item.mapToItem(null, x, y)
        } catch (e) {
            return null   // ícone que saiu da bandeja neste instante
        }
        return { x: p.x + j.x - Screen.virtualX, y: p.y + j.y - Screen.virtualY, w: w, h: h }
    }

    function medir() {
        const lista = []
        for (const c of celulas()) {
            const r = naTela(c.item, c.x, c.y, c.w, c.h)
            if (r && r.w > 0 && r.h > 0) {
                lista.push({ x: r.x, y: r.y, w: r.w, h: r.h, limite: c.limite, nome: c.nome })
            }
        }
        if (lista.length === 0) {
            return
        }
        resultado = Paisagem.avaliar(grupo, lista, Screen.width, Screen.height, Screen.devicePixelRatio)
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
        function onTextoMudou() { raiz.agendar() }
    }
    Connections {
        target: raiz.janela
        ignoreUnknownSignals: true
        function onWidthChanged() { raiz.agendar() }
        function onScreenChanged() { raiz.agendar() }
    }
    Component.onCompleted: ligar()
}
