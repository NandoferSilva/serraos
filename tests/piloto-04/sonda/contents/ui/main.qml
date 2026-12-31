// Sonda do Piloto 04: só na VM, à parte da prova. Recebe um trecho de código do ensaio e devolve o que ele leu.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import QtQuick.Templates as T
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami

PlasmoidItem {
    id: raiz
    Layout.preferredWidth: 1
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    Plasmoid.status: PlasmaCore.Types.HiddenStatus
    property Item bandeja: null
    property var guarda: ({})
    Timer {
        interval: 100; repeat: true; running: raiz.bandeja === null
        onTriggered: { let p = raiz.parent; while (p && !(p instanceof GridLayout)) p = p.parent
            for (const f of p ? p.children : []) if (f.applet && f.applet.plasmoid && f.applet.plasmoid.pluginName === "org.kde.plasma.systemtray") raiz.bandeja = f.applet }
    }
    Instantiator { id: modelo; active: raiz.bandeja !== null; model: raiz.bandeja ? raiz.bandeja.plasmoid.systemTrayModel : null; delegate: QtObject { required property var model } }
    function achar(id) { for (let i = 0; i < modelo.count; ++i) { const m = modelo.objectAt(i).model; if (m.itemId === id && m.applet) return m.applet } return null }
    function popup() { return bandeja ? bandeja.hiddenLayout.Window.window : null }
    function painel() { const a = bandeja.systemTrayState.activeApplet; return a ? a.fullRepresentationItem : null }
    function busca(i, f, n) { if (!i || (n || 0) > 60) return null; if (f(i)) return i; for (const c of i.children) { const r = busca(c, f, (n || 0) + 1); if (r) return r } return null }
    function todos(i, f) { const l = []; busca(i, (x) => { if (f(x)) l.push(x); return false }); return l }
    function ret(i) { const w = i.Window.window, g = i.mapToItem(null, 0, 0); return [w.x + g.x, w.y + g.y, i.width, i.height].map((v) => +v.toFixed(1)) }
    function vista(i) { for (let p = i; p; p = p.parent) if (!p.visible || p.opacity === 0) return false; return i.width > 0 && i.height > 0 }
    function classe(i) { return String(i).replace(/_QML(TYPE)?_\d+/g, "").replace(/\(0x[0-9a-f]+.*$/, "") }
    function arvore(i, max, n) {
        n = n || 0; if (!i || n > (max || 60)) return ""
        let s = " ".repeat(n) + classe(i) + " " + ret(i).join(",") + (i.visible ? "" : " INVIS") + (i.opacity < 1 ? " op" + i.opacity.toFixed(2) : "") + (i.z ? " z" + i.z : "")
        for (const p of ["objectName", "text", "checked", "highlighted", "imagePath", "prefix", "elementId", "source", "display", "position", "value", "currentIndex", "contentHeight"]) if (p in i && i[p] !== undefined && i[p] !== "" && typeof i[p] !== "object") s += " " + p + "=" + String(i[p]).slice(0, 60)
        for (const c of i.children) s += "\n" + arvore(c, max, n + 1)
        return n === 0 ? s.split("\n").filter((l) => l).join("\n") : s
    }
    readonly property string comando: Plasmoid.configuration.comando
    onComandoChanged: {
        const k = comando.indexOf(";"); if (k < 0) return
        const n = comando.slice(0, k); let r
        try { r = eval("(function (S, T, Kirigami) {" + decodeURIComponent(comando.slice(k + 1)) + "})")(raiz, T, Kirigami) } catch (e) { r = "ERRO " + e }
        console.warn("SONDA5 #" + n + " → " + (typeof r === "string" ? r : JSON.stringify(r)).replace(/\n/g, "¶"))
    }
}
