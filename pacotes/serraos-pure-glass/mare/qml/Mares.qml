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
    // Uma água por tarefa, e a mesma enquanto a tarefa existir. A lista chega inteira de novo sempre que um ícone entra, sai ou muda de lugar: refazer
    // todas (como um Instantiator faz) recomeçava a onda, e a água antiga, ao sair, devolvia a barra do Plasma por cima da nova (0.7.12)
    property var vagas: []
    Component {
        id: vaga
        QtObject {
            id: esta
            property Item tarefa: null            // vira null sozinha se o Plasma destruir o item
            property Item mare: null
            property Binding b1: Binding { target: esta.mare; property: "escuro"; value: raiz.escuro; when: esta.mare !== null }
            property Binding b2: Binding { target: esta.mare; property: "coberta"; value: raiz.coberta; when: esta.mare !== null }
            property Binding b3: Binding { target: esta.mare; property: "tarefas"; value: estados.item; when: esta.mare !== null }
            function sair() { if (mare) { mare.soltar(); mare.destroy(); mare = null } }
            Component.onDestruction: sair()
        }
    }
    onTarefasChanged: arrumar()
    Component.onCompleted: arrumar()
    function arrumar() {
        const novas = []
        for (const t of tarefas) {
            if (!t) continue
            const ja = vagas.find((v) => v.tarefa === t)
            if (ja) { if (!novas.includes(ja)) novas.push(ja); continue }
            const falta = ["smartLauncherItem", "appId"].find(p => !(p in t)), c = carregador(t), v = vaga.createObject(raiz, { tarefa: t })
            novas.push(v)
            if (falta || !c) { console.warn("serraos-mare: a tarefa deste Plasma não tem", falta || "a barra de progresso", "- fica a nativa"); continue }
            v.mare = feitio.createObject(t, { tarefa: t, carregador: c })
        }
        const velhas = vagas.filter((v) => !novas.includes(v))
        vagas = novas
        for (const v of velhas) { v.sair(); v.destroy() }
    }
}
