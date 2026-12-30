// Sonda do Piloto 03: só na VM, à parte da prova. Lê onde cada coisa está nos avisos e no histórico; não muda nenhum desenho.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import org.kde.plasma.plasmoid
PlasmoidItem {
    id: raiz
    Layout.preferredWidth: 1
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    property Item bandeja: null
    Timer {
        interval: 100; repeat: true; running: raiz.bandeja === null
        onTriggered: { let p = raiz.parent; while (p && !(p instanceof GridLayout)) p = p.parent
            for (const f of p ? p.children : []) if (f.applet && f.applet.plasmoid && f.applet.plasmoid.pluginName === "org.kde.plasma.systemtray") raiz.bandeja = f.applet }
    }
    Instantiator { id: modelo; active: raiz.bandeja !== null; model: raiz.bandeja ? raiz.bandeja.plasmoid.systemTrayModel : null; delegate: QtObject { required property var model } }
    function achar(id) { for (let i = 0; i < modelo.count; ++i) { const m = modelo.objectAt(i).model; if (m.itemId === id && m.applet) return m.applet } return null }
    Loader { id: gl; active: raiz.bandeja !== null; source: "Globais.qml" }
    readonly property string comando: Plasmoid.configuration.comando
    onComandoChanged: {
        const c = comando.split(";"); if (c.length < 2) return
        try { console.warn("SONDA3 #" + c[0] + " → " + executar(c[1], c[2], c[3])) } catch (e) { console.warn("SONDA3 #" + c[0] + " → ERRO", e) }
    }
    function anda(i, f, n) { if (!i || n > 50 || !i.visible) return; f(i); for (const c of i.children) anda(c, f, n + 1) }
    function ret(w, i) { const a = i.mapToItem(null, 0, 0); return [Math.round(w.x + a.x), Math.round(w.y + a.y), Math.round(i.width), Math.round(i.height)] }
    function ler(w, r) {
        const o = { botoes: [], textos: [], imagens: [], vestidos: 0, arrasta: [], principais: [], graficos: 0 }
        anda(r, (x) => {
            if (x.objectName === "serraos-aviso") ++o.vestidos
            if (("nome" in x) && ("acionado" in x)) o.botoes.push([x.nome, ...ret(w, x)])
            else if (typeof x.text === "string" && x.text && (x.text.indexOf("<style>") < 0 || typeof x.getText === "function") && x.opacity > 0 && x.width > 1) o.textos.push([(typeof x.getText === "function" ? x.getText(0, 200) : x.text.indexOf("<") >= 0 ? x.text.replace(/<style>.*?<\/style>|<[^>]*>/g, "") : x.text).slice(0, 200), ...ret(w, x), !!x.truncated])
            if (x.principal === true && ("nome" in x)) o.principais.push(x.nome)
            if (("averageSpeed" in x) && x.expanded) ++o.graficos
            if ("dragUrl" in x) o.arrasta.push([String(x.dragUrl), ...ret(w, x)])
            if (("temImagem" in x) && x.temImagem) { const i = [...x.children].find((k) => "nativeWidth" in k); o.imagens.push([i.nativeWidth, i.nativeHeight, ...ret(w, x)]) }
        }, 0)
        return o
    }
    function executar(v, a, b) {
        const w = bandeja.hiddenLayout.Window.window, s = bandeja.systemTrayState
        if (gl.status === Loader.Null || !gl.item) gl.active = true
        const g = gl.item ? gl.item.g : null
        switch (v) {
        case "avisos": {
            const l = []
            for (let i = 0; g && i < g.popupInstantiator.count; ++i) {
                const p = g.popupInstantiator.objectAt(i), m = p.modelInterface
                l.push(Object.assign({ x: p.x, y: p.y, w: p.width, h: p.height, vis: p.visible, ativa: p.active, app: m.applicationName, titulo: m.summary, falta: Math.round(m.remainingTime), tempo: m.timeout, foco: p.activeFocusItem ? String(p.activeFocusItem).split("(")[0] : "" }, ler(p, p.contentItem)))
            }
            return JSON.stringify(l)
        }
        case "medidas": return JSON.stringify(g ? [g.popupWidth, g.popupSpacing, g.popupEdgeDistance, g.inhibited] : null)
        case "abrir": { const p = achar(a); p.expanded = true; return p.expanded }
        case "fechar": s.expanded = false; return "ok"
        case "painel": return JSON.stringify(Object.assign({ x: w.x, y: w.y, w: w.width, h: w.height, vis: w.visible, util: [w.mainItem.width, w.mainItem.height], qual: s.activeApplet ? s.activeApplet.plasmoid.pluginName : "" }, ler(w, w.mainItem)))
        case "foco": {
            const jan = a === "aviso" ? g.popupInstantiator.objectAt(Number(b || 0)) : w, i = jan ? jan.activeFocusItem : null
            if (!i) return JSON.stringify(["nenhum", "", false, jan ? jan.active : false])
            return JSON.stringify([String(i).split("(")[0].replace(/_QML.*/, ""), i.nome || i.Accessible.name || i.text || "", !!(i.focoVisivel ?? i.visualFocus ?? false), jan.active, i.Accessible.description || "", ...ret(jan, i)])
        }
        case "icone": { const l = []; anda(bandeja, (x) => { if (x.itemId === a) l.push(ret(x.Window.window, x)) }, 0); return JSON.stringify(l) }
        case "moldura": { let p = raiz.parent, m = null; while (p && !(p instanceof GridLayout)) p = p.parent
            for (const f of p.children) if (f.applet && f.applet.plasmoid && f.applet.plasmoid.pluginName === "org.serraos.bandeja") for (const o of f.applet.children) if ("comLista" in o) m = o
            return m ? JSON.stringify([m.qual, m.comLista, m.aplicada, m.limite, m.natural(), m.lista ? [String(m.lista), m.lista.contentHeight, m.lista.count] : null]) : "sem moldura" }
        case "topo": { const c = achar("org.kde.plasma.notifications").compactRepresentationItem, o = { copias: c.jobsCount, porcento: c.jobsPercentage, silencio: c.inhibited, novos: c.unreadCount, icones: [], desenho: "" }
            for (const x of c.children) { if (("isMask" in x) && ("source" in x)) { const a = x.mapToItem(null, 0, 0), b = x.mapToItem(null, x.width, 0); o.icones.push([String(x.source), +x.scale.toFixed(2), +x.opacity.toFixed(2), Math.round(b.x - a.x)]) } else if ("nomeNativo" in x && x.usado && x.visible && x.opacity > 0) o.desenho = x.desenho
                else if (("ativo" in x) && ("icone" in x)) o.circulo = [x.ativo, x.visible, +x.opacity.toFixed(2)] }
            return JSON.stringify(o) }
        case "sinal": { const p = achar("org.kde.plasma.notifications"); return JSON.stringify([p.plasmoid.icon, p.toolTipMainText, p.toolTipSubText, p.plasmoid.status]) }
        }
        return "?"
    }
}
