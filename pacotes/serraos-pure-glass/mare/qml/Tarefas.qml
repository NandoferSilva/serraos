// SerraOS — o estado das tarefas, para a pausa e o fim. É a lista de tarefas que o Plasma já mantém para os avisos, a mesma de onde ele tira
// o número da Dock: aqui só se lê, por outro filtro, sem consulta periódica e só enquanto há progresso na tela.
import QtQuick
import org.kde.notificationmanager as Gerente

Item {
    id: raiz
    signal mudou()
    Instantiator {
        id: lista
        model: Gerente.Notifications {
            showNotifications: false
            showJobs: true
            showExpired: true
            showDismissed: true
            showAddedDuringInhibition: true
            groupMode: Gerente.Notifications.GroupDisabled
            urgencies: Gerente.Notifications.LowUrgency | Gerente.Notifications.NormalUrgency | Gerente.Notifications.CriticalUrgency
        }
        delegate: QtObject {
            required property var model             // lido na hora em cada conta: o aviso de mudança pode chegar um pouco depois
            readonly property var aviso: [model.jobState, model.percentage]
            onAvisoChanged: raiz.mudou()
        }
        onObjectAdded: Qt.callLater(raiz.mudou)
        onObjectRemoved: Qt.callLater(raiz.mudou)
    }
    // O vínculo é o identificador com que o próprio Plasma soma as tarefas de cada aplicativo, nunca o nome escrito.
    // Só há resposta quando a conta feita aqui dá o mesmo número que o Plasma mandou para a Dock; senão, "?"
    function de(quem, parada) {
        const l = []
        for (let i = 0; i < lista.count; ++i) {
            const t = lista.objectAt(i), m = t ? t.model : null
            if (m && m.desktopEntry === quem && (m.jobState === Gerente.Notifications.JobStateStopped) === parada) l.push(m)
        }
        return l
    }
    function situacao(quem, valor) {
        const l = quem ? de(quem, false) : []
        if (l.length === 0) return "?"
        if (l.some(m => m.jobState !== Gerente.Notifications.JobStateSuspended)) return "andando"
        return Math.trunc(l.reduce((s, m) => s + m.percentage, 0) / l.length) === valor ? "pausada" : "?"
    }
    // como acabou a última: só "concluída" quando ela parou sem erro
    function fim(quem) {
        const quando = m => (m.updated || m.created || new Date(0)).getTime()
        let u = null
        for (const m of quem ? de(quem, true) : []) if (u === null || quando(m) >= quando(u)) u = m
        return u === null ? "?" : u.jobError === 0 ? "concluída" : "interrompida"
    }
}
