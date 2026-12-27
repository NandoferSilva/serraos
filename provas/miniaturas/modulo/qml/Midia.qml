// SerraOS — prova das miniaturas, rodada 2: de quem é cada som e cada reprodução. Não procura nada de tempos em
// tempos: só reage aos avisos dos modelos do Plasma (tocadores, janelas e fluxos de som).
//
// A REGRA. O sistema não diz a que JANELA pertence uma sessão de reprodução; diz a que PROCESSO. Então o vínculo só é
// dado como certo quando o processo tem uma única janela e uma única sessão: aí não há outra janela a que ela possa
// pertencer. O Firefox com duas janelas é um processo só, com uma sessão só: não há como saber, e o grupo fica com os
// controles do Plasma. Título, nome do aplicativo, foco e ordem nunca entram na conta.
//
// Arquivo à parte porque usa módulos internos do Plasma (mpris e som): se faltarem, a prova segue sem ele.
import QtQuick
import QtQml.Models
import org.kde.plasma.private.mpris as Mpris
import org.kde.taskmanager as TaskManager

Item {
    id: raiz
    property var gerente                             // o gerenciador de tarefas nativo
    readonly property var backend: gerente ? gerente.backend : null      // o componente de som do Plasma o procura por este nome
    readonly property bool pronto: som.item !== null
    property int versao: 0                           // muda quando uma janela, sessão ou fluxo entra ou sai
    function mudou() { ++versao }

    Loader {                                         // o próprio componente de som do gerenciador de tarefas
        id: som
        sourceComponent: raiz.gerente ? raiz.gerente.pulseAudioComponent : null
    }
    Connections { target: som.item; function onStreamsChanged() { raiz.mudou() } }

    Instantiator {
        id: tocadores
        model: Mpris.Mpris2Model {}
        delegate: QtObject {
            required property var model
            readonly property var sessao: model.isMultiplexer ? null : model.container
            readonly property int proxy: model.kdePid || 0          // a extensão do KDE para navegadores fala por outro processo
            readonly property bool controlavel: model.canControl === true
            onProxyChanged: raiz.mudou()
            onControlavelChanged: raiz.mudou()
            onSessaoChanged: raiz.mudou()
        }
        onObjectAdded: raiz.mudou()
        onObjectRemoved: raiz.mudou()
    }
    Instantiator {                                   // todas as janelas, também as de outras áreas de trabalho e telas
        id: janelas
        model: TaskManager.TasksModel { groupMode: TaskManager.TasksModel.GroupDisabled }
        delegate: QtObject {
            required property var model
            readonly property string janela: model.IsWindow && model.WinIdList && model.WinIdList.length > 0 ? String(model.WinIdList[0]) : ""
            readonly property int pid: model.IsWindow ? model.AppPid || 0 : 0
            onPidChanged: raiz.mudou()
            onJanelaChanged: raiz.mudou()
        }
        onObjectAdded: raiz.mudou()
        onObjectRemoved: raiz.mudou()
    }
    function todos(i) { const l = []; for (let k = 0; k < i.count; ++k) { const o = i.objectAt(k); if (o) l.push(o) } return l }

    function pidDe(janela) { const j = todos(janelas).find(o => o.janela === String(janela)); return j ? j.pid : 0 }
    function quantasJanelas(pid) { return todos(janelas).filter(o => o.pid === pid && o.janela !== "").length }
    function sessoesDe(pid) {
        return todos(tocadores).filter(o => o.sessao && o.controlavel && (o.sessao.instancePid === pid || o.proxy === pid)).map(o => o.sessao)
    }
    // o que se sabe de um processo. "certo": tudo o que ele toca é da única janela dele
    function doProcesso(pid) {
        versao
        if (!(pid > 0)) return { certo: false, sessao: null, fluxos: [], toca: false }
        const s = sessoesDe(pid), f = som.item ? som.item.streamsForPid(pid) : []
        const certo = quantasJanelas(pid) === 1 && s.length <= 1
        return { certo: certo, sessao: certo && s.length ? s[0] : null, fluxos: certo ? f : [], toca: s.length > 0 || f.length > 0 }
    }
    function temDono(pid) {                          // o processo (ou o pai dele, como em navegadores) tem janela conhecida?
        return quantasJanelas(pid) > 0 || (backend && quantasJanelas(backend.parentPid(pid)) > 0)
    }
    // "nenhuma" · "janela" (controles por janela) · "plasma" (o grupo fica com os controles do Plasma)
    function situacao(delegado) {
        versao
        const t = delegado ? delegado.parentTask : null
        if (!t || t.tooltipControlsEnabled !== true) return "nenhuma"
        const v = Array.from(delegado.windows).map(j => doProcesso(pidDe(j)))
        if (v.some(x => x.toca && !x.certo)) return "plasma"
        // o que o Plasma mostraria aqui e não tem janela conhecida: não se sabe de quem é
        const p = delegado.playerData
        if (p && p.canControl && !temDono(p.instancePid) && !(p.kdePid > 0 && temDono(p.kdePid))) return "plasma"
        if (t.hasAudioStream === true && t.audioStreams.some(f => !temDono(f.pid))) return "plasma"
        return v.some(x => x.toca) ? "janela" : "nenhuma"
    }
    readonly property int volumeCheio: som.item ? som.item.normalVolume : 65536
}
