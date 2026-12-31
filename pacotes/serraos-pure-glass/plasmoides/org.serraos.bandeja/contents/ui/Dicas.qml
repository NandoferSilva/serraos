// SerraOS — dicas da bandeja (0.7.15): com o painel ou a grade desta bandeja aberta, os ícones do topo não mostram dica, que cairia sobre o
// cabeçalho. Só a dica de mouse: clique, teclado, nome acessível, dicas de dentro dos painéis, a Dock e outras bandejas seguem como estão.
import QtQuick
import QtQuick.Window
import org.serraos.controles as Serra

Item {
    id: raiz
    visible: false
    property Item bandeja: null
    readonly property var janela: bandeja && bandeja.hiddenLayout ? bandeja.hiddenLayout.Window.window : null
    readonly property bool calar: janela !== null && janela.visible && !Serra.Preferencia.dicasDoPlasma
    property var presos: []
    Component { id: preso; Binding { property: "active"; value: false; restoreMode: Binding.RestoreBindingOrValue } }

    // os ícones à vista e a seta: com a bandeja aberta, o Plasma não muda essa lista
    function icones() {
        const g = bandeja ? bandeja.visibleLayout : null, l = []
        const serve = (i) => i && ("hideImmediately" in i) && ("containsMouse" in i) && ("active" in i)
        const olhar = (i, n) => { if (serve(i)) l.push(i); if (i && n < 8) for (const c of i.children) olhar(c, n + 1) }      // cada ícone tem duas: a da célula e a do miniaplicativo
        if (g && g.contentItem) for (const c of g.contentItem.children) olhar(c, 0)
        if (g && g.parent) for (const c of g.parent.children) if (c !== g && serve(c)) l.push(c)
        return l
    }
    // a janela da dica é uma só para o Plasma inteiro: só mexe nela o ícone que está sob o ponteiro
    function esquecer(i) { if (i && i.containsMouse) i.hideImmediately() }
    function soltar() {
        for (const p of presos) { esquecer(p.target); p.when = false; p.destroy() }      // antes de voltar: nenhuma espera começada com o painel aberto vence depois
        presos = []
    }
    onCalarChanged: {
        soltar()
        if (calar) presos = icones().map((i) => { esquecer(i); return preso.createObject(raiz, { target: i }) })
    }
    function sair() { soltar() }
    Component.onDestruction: sair()
}
