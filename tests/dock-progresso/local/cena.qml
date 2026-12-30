import QtQuick
import org.kde.kirigami as Kirigami
import org.kde.notificationmanager
import org.serraos.mare
Rectangle {
    id: cena
    width: 160; height: 64; color: escuro ? "#2c3a43" : "#d8d4b8"
    property bool escuro: false
    property alias mares: mares
    property alias t1: t1
    property var banco: Banco
    property var unidades: Kirigami.Units
    component Tarefa: Item {
        id: task
        property var model: ({ IsActive: false, IsFullScreen: false }); property Item tasksRoot: null
        property string appId; property bool comBarra: true
        property QtObject smartLauncherItem: QtObject { property int progress: 0; property bool progressVisible: false }
        width: 70; height: 64
        Item { objectName: "outra" } Item { id: frame; anchors.fill: parent }
        Loader { anchors.fill: frame; asynchronous: true; active: task.smartLauncherItem.progressVisible; source: task.comBarra ? "TaskProgressOverlay.qml" : "Outra.qml" }
        Loader { id: iconBox; anchors.centerIn: parent; width: 44; height: 44 }
    }
    Tarefa { id: t1; appId: "org.kde.dolphin" }
    Tarefa { id: t2; x: 80; appId: "firefox"; comBarra: false }
    Tarefa { id: t3; x: 160; appId: "outro.app" }
    Component { id: nova; Tarefa { x: 240; appId: "org.kde.haruna" } }
    property Item t4: null
    function quantas() { let n = 0; for (const l of t1.children) for (const f of l.children) if ("nivel" in f && "sumico" in f) ++n; return n }
    function nascer() { t4 = nova.createObject(cena); t4.smartLauncherItem.progress = 60; t4.smartLauncherItem.progressVisible = true; mares.tarefas = [t1, t4, t2, t3] }
    function morrer() { t4.destroy(); t4 = null; mares.tarefas = [t1, t2, t3] }
    function mensagem(p, v) { t1.smartLauncherItem.progress = p; t1.smartLauncherItem.progressVisible = v }
    function nada(p, v) { t2.smartLauncherItem.progress = p; t2.smartLauncherItem.progressVisible = v }
    function mare() { for (const l of t1.children) for (const f of l.children) if ("nivel" in f && "sumico" in f) return f; return null }
    function nativa(t) { for (const l of t.children) if (l.item && l.item.objectName === "nativa") return l.item.opacity; return -1 }
    function tarefa(q, e, p, r) { const o = { desktopEntry: q, jobState: e, percentage: p, jobError: r || 0, updated: new Date(), created: new Date() }; if (Banco.lista) Banco.lista.append(o); else Banco.guardadas = [...Banco.guardadas, o] }
    function janela(a, c) { t2.model = { IsActive: a, IsFullScreen: c, ScreenGeometry: Qt.rect(0, 0, 0, 0) } }
    function muda(i, n, v) { Banco.lista.setProperty(i, n, v) }
    Mares { id: mares; tarefas: [t1, t2]; escuro: cena.escuro }
}
