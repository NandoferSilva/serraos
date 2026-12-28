// Sonda do Piloto 01: só na VM, à parte da prova. Abre painéis pelo nome e conta medidas; não muda nenhum desenho.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import org.kde.plasma.plasmoid
import org.serraos.olheiro
import org.kde.kirigami as Kirigami
PlasmoidItem {
    id: raiz
    Layout.preferredWidth: 1
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    function diz(...a) { console.warn("SONDA", ...a) }
    property Item bandeja: null
    Timer {
        interval: 100; repeat: true; running: raiz.bandeja === null
        onTriggered: { let p = raiz.parent; while (p && !(p instanceof GridLayout)) p = p.parent
            for (const f of p ? p.children : []) if (f.applet && f.applet.plasmoid && f.applet.plasmoid.pluginName === "org.kde.plasma.systemtray") raiz.bandeja = f.applet }
    }
    Instantiator { id: modelo; active: raiz.bandeja !== null; model: raiz.bandeja ? raiz.bandeja.plasmoid.systemTrayModel : null; delegate: QtObject { required property var model } }
    function itens() { const l = []; for (let i = 0; i < modelo.count; ++i) { const m = modelo.objectAt(i).model; l.push({ itemId: m.itemId, applet: m.applet ?? null }) } return l }
    function achar(id) { for (const i of itens()) if (i.itemId === id && i.applet) return i.applet; return null }
    function popup() { return bandeja ? bandeja.hiddenLayout.Window.window : null }
    function busca(i, f, n) { if (!i || n > 45) return null; if (f(i)) return i; for (const c of i.children) { const r = busca(c, f, n + 1); if (r) return r } return null }
    function centro(i) { const w = i.Window.window, g = i.mapToItem(null, i.width / 2, i.height / 2); return Math.round(w.x + g.x) + "," + Math.round(w.y + g.y) + "," + Math.round(i.width) + "," + Math.round(i.height) }
    readonly property string comando: Plasmoid.configuration.comando
    onComandoChanged: {
        const c = comando.split(";"); if (c.length < 2) return
        try { diz("#" + c[0], c.slice(1).join(";"), "→", executar(c[1], c[2], c[3])) } catch (e) { diz("#" + c[0], "→ ERRO", e) }
    }
    function executar(v, a, b) {
        const w = popup(), e = w.mainItem, s = bandeja.systemTrayState, ap = s.activeApplet
        switch (v) {
        case "abrir": { const p = achar(a); if (!p) return "não achei"; p.expanded = true; return p.expanded }
        case "grade": s.setActiveApplet(null); s.expanded = true; return "ok"
        case "fechar": s.expanded = false; return true
        case "medida": return JSON.stringify({ x: w.x, y: w.y, w: w.width, h: w.height, uw: e.width, uh: e.height, vis: w.visible, qual: ap ? ap.plasmoid.pluginName : "grade", pads: [w.leftPadding, w.topPadding, w.rightPadding, w.bottomPadding] })
        case "quem": { const m = achar(a); return !m ? "sem miniaplicativo" : m.fullRepresentationItem ? "[" + m.fullRepresentationItem.objectName + "] " + m.fullRepresentationItem : "sem painel" }
        case "onde": { const i = busca(e, (x) => x.visible && x.nome === a && ("ligado" in x), 0); return i ? centro(i) : "não achei" }
        case "regua": { const i = busca(e, (x) => x.visible && ("fracao" in x) && ("duracao" in x), 0); return i ? centro(i) : "não achei" }
        case "nomes": { const l = []; busca(e, (x) => { if (x.visible && ("ligado" in x) && x.nome) l.push(x.nome + (x.ligado ? "" : " (apagado)")); return false }, 0); return l.join(" | ") }
        case "nativo": { const i = busca(e, (x) => x.visible && x.text === a && ("down" in x), 0); return i ? centro(i) : "não achei" }
        case "textos": { const l = []; busca(e, (x) => { if (x.visible && x.opacity > 0 && x.width > 0 && typeof x.text === "string" && x.text && ("elide" in x)) l.push(x.text + (x.truncated ? "…" : "")); return false }, 0); return l.join(" | ") }
        case "paleta": return "destaque " + raiz.Kirigami.Theme.focusColor + " passagem " + raiz.Kirigami.Theme.hoverColor + " seleção " + raiz.Kirigami.Theme.highlightColor + " fundo " + raiz.Kirigami.Theme.backgroundColor
        case "cortados": { const l = []; busca(e, (x) => { if (x.visible && x.opacity > 0 && x.width > 0 && typeof x.text === "string" && x.truncated) { let p = x.parent, a = ""; for (let n = 0; p && n < 12 && !a; ++n, p = p.parent) for (const q of [p, ...p.children]) if (!a && q !== x && q.Accessible.name && !("elide" in q)) a = q.Accessible.name + " · " + q.Accessible.description; l.push(x.text + " @" + centro(x) + " → " + (a || "sem nome acessível")) } return false }, 0); return l.join(" | ") || "nenhum" }
        case "icone": { const i = busca(bandeja, (x) => x.visible && x.itemId === a, 0); return i ? centro(i) : "não achei" }
        case "foco": { const i = w.activeFocusItem; return i ? (i.nome || i.text || i.objectName || String(i)) + " | anel " + (i.focoVisivel ?? i.visualFocus ?? "?") : "nenhum" }
        case "tocador": { const m = achar("org.kde.plasma.mediacontroller"), j = m.fullRepresentationItem.jog; return j.identity + " | " + j.desktopEntry + " | " + j.iconName }
        case "itens": return itens().map((i) => i.itemId + (i.applet ? "" : "*")).join(" ")
        case "janelas": return "\n" + Olheiro.janelas().filter((j) => j.visible).map((j) => Olheiro.classes(j).split("<").slice(0, 3).join("<") + " | " + j.width + "×" + j.height + " em " + j.x + "," + j.y).join("\n")
        }
        return "?"
    }
}
