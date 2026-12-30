// SerraOS — PROVA da Maré: um miniaplicativo sem desenho, dentro da Dock, que entrega ao módulo as tarefas do Plasma.
// O lançador do Pure Glass já procura estas mesmas tarefas: numa integração, esta procura sai daqui e o módulo recebe as dele.
import QtQuick
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.serraos.mare

PlasmoidItem {
    id: raiz
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    Plasmoid.status: PlasmaCore.Types.HiddenStatus
    property Item lista: null
    readonly property var tarefas: { const l = []; for (const f of lista ? lista.children : []) if (("tasksRoot" in f) && ("model" in f)) l.push(f); return l }
    function descer(i, n) { if (!i || n > 16) return null; if (("animationsRunning" in i) && ("animating" in i)) return i; for (const f of i.children) { const r = descer(f, n + 1); if (r) return r } return null }
    Timer {
        property int vezes: 0
        interval: 500; repeat: true; triggeredOnStart: true; running: raiz.lista === null && vezes < 60
        onTriggered: { ++vezes; let p = raiz.parent; while (p && !(p.plasmoid && p.plasmoid.isContainment)) p = p.parent; raiz.lista = p ? raiz.descer(p, 0) : null; if (raiz.lista) console.info("serraos-mare: tarefas da Dock:", raiz.tarefas.length) }
    }
    Mares {
        tarefas: raiz.tarefas
        escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
        parada: Plasmoid.configuration.modo === "parada"
        passo: Plasmoid.configuration.passo
        calmo: Plasmoid.configuration.calmo
    }
}
