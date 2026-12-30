// Sonda da Dock: só na VM, à parte da prova. Lê o progresso, o desenho e quantas vezes a janela da Dock se redesenha; não muda nada.
import QtQuick
import QtQuick.Window
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
PlasmoidItem {
    id: raiz
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    Plasmoid.status: PlasmaCore.Types.HiddenStatus
    property Item lista: null
    property int quadros: 0
    property bool contar: false
    function descer(i, n) { if (!i || n > 16) return null; if (("animationsRunning" in i) && ("animating" in i)) return i; for (const f of i.children) { const r = descer(f, n + 1); if (r) return r } return null }
    function achar() { let p = raiz.parent; while (p && !(p.plasmoid && p.plasmoid.isContainment)) p = p.parent; lista = p ? descer(p, 0) : null; return lista }
    Connections { target: raiz.contar && raiz.lista ? raiz.lista.Window.window : null; function onFrameSwapped() { ++raiz.quadros } }
    Timer { id: conta; property string n: ""; onTriggered: { raiz.contar = false; console.warn("SONDA4 #" + n + " → " + raiz.quadros) } }
    function ret(i) { const a = i.mapToGlobal(0, 0); return [a.x, a.y, i.width, i.height].map((v) => +v.toFixed(1)) }
    readonly property string comando: Plasmoid.configuration.comando
    onComandoChanged: {
        const c = comando.split(";"); if (c.length < 2) return
        try { const r = executar(c); if (r !== "") console.warn("SONDA4 #" + c[0] + " → " + r) } catch (e) { console.warn("SONDA4 #" + c[0] + " → ERRO", e) }
    }
    function executar(c) {
        if (!lista) achar()
        if (c[1] === "quadros") { quadros = 0; contar = true; conta.n = c[0]; conta.interval = Number(c[2]) * 1000; conta.restart(); return "" }
        if (c[1] === "duracao") return String(Kirigami.Units.longDuration)
        const l = []
        for (const t of lista.children) {
            if (!("tasksRoot" in t) || !t.smartLauncherItem) continue
            const s = t.smartLauncherItem, o = { app: t.appId, r: ret(t), valor: s.progress, mostra: s.progressVisible, conta: s.count, ve: s.countVisible, nativa: -1, dica: t.toolTipOpen, mare: null }
            for (const f of t.children) if (("sourceComponent" in f) && String(f.source).endsWith("TaskProgressOverlay.qml")) {
                if (f.item) o.nativa = f.item.opacity * f.opacity
                for (const m of f.children) if (("nivel" in m) && ("sumico" in m)) o.mare = { estado: m.estado, nivel: +m.nivel.toFixed(3), situacao: m.situacao, brilho: +m.brilho.toFixed(2), onda: +m.onda.toFixed(2), oculta: m.oculta, sereno: m.sereno, serve: m.serve, r: m.children.length && m.children[0].item ? ret(m.children[0]) : null }
            }
            l.push(o)
        }
        return JSON.stringify(l)
    }
}
