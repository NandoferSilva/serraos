// SerraOS — a Maré em cada tarefa da Dock. Recebe os itens do gerenciador de tarefas do Plasma, sem alterar nenhum arquivo dele.
import QtQuick
import QtQml
import QtQuick.Window
import org.kde.taskmanager as Janelas

Item {
    id: raiz
    visible: false
    property var tarefas: []
    property bool escuro: false
    property bool parada: false
    property int passo: 33
    property int calmo: 50
    readonly property bool alguma: { for (const t of tarefas) if (t && t.smartLauncherItem && t.smartLauncherItem.progressVisible) return true; return false }
    // a lista de tarefas do Plasma só é lida enquanto algum progresso está à vista
    Loader { id: estados; active: raiz.alguma || espera.running; source: "Tarefas.qml"
        onStatusChanged: if (status === Loader.Error) console.warn("serraos-mare: sem a lista de tarefas do Plasma: não se sabe da pausa") }
    onAlgumaChanged: if (!alguma) espera.restart()
    Timer { id: espera; interval: 800 }
    // a janela ativa em tela cheia, na mesma tela da Dock: um jogo, um vídeo. Vem da lista de janelas da própria Dock
    readonly property bool coberta: {
        for (const t of tarefas) {
            const m = t ? t.model : null
            if (!m || !m.IsActive) continue
            if (m.IsFullScreen) return naTela(m.ScreenGeometry, t)
            const j = m.IsGroupParent && t.tasksRoot ? t.tasksRoot.tasksModel : null           // num grupo, a resposta só é "sim" se todas estiverem
            for (let i = 0; j && i < j.rowCount(t.modelIndex()); ++i) {
                const d = j.makeModelIndex(t.index, i)
                if (j.data(d, Janelas.AbstractTasksModel.IsActive) && j.data(d, Janelas.AbstractTasksModel.IsFullScreen)) return naTela(j.data(d, Janelas.AbstractTasksModel.ScreenGeometry), t)
            }
        }
        return false
    }
    function naTela(g, t) { return !g || g.width === undefined || g.width <= 0 || (g.x === t.Screen.virtualX && g.y === t.Screen.virtualY) }
    function carregador(t) {
        for (const f of t.children) if (("sourceComponent" in f) && ("status" in f) && String(f.source).endsWith("TaskProgressOverlay.qml")) return f
        return null
    }
    Component { id: feitio; Mare { } }
    Instantiator {
        model: raiz.tarefas
        delegate: QtObject {
            id: vaga
            required property var modelData
            property Item mare: null
            property Binding b1: Binding { target: vaga.mare; property: "escuro"; value: raiz.escuro; when: vaga.mare !== null }
            property Binding b2: Binding { target: vaga.mare; property: "parada"; value: raiz.parada; when: vaga.mare !== null }
            property Binding b3: Binding { target: vaga.mare; property: "passo"; value: raiz.passo; when: vaga.mare !== null }
            property Binding b5: Binding { target: vaga.mare; property: "calmo"; value: raiz.calmo; when: vaga.mare !== null }
            property Binding b6: Binding { target: vaga.mare; property: "coberta"; value: raiz.coberta; when: vaga.mare !== null }
            property Binding b4: Binding { target: vaga.mare; property: "tarefas"; value: estados.item; when: vaga.mare !== null }
            Component.onCompleted: {
                const t = modelData
                if (!t) return
                const falta = ["smartLauncherItem", "appId"].find(p => !(p in t)), c = raiz.carregador(t)
                if (falta || !c) { console.warn("serraos-mare: a tarefa deste Plasma não tem", falta || "a barra de progresso", "- fica a nativa"); return }
                mare = feitio.createObject(t, { tarefa: t, carregador: c })
            }
            Component.onDestruction: if (mare) mare.destroy()
        }
    }
}
