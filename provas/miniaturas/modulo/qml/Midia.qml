// SerraOS — prova das miniaturas, rodada 2: de quem é cada som e cada reprodução. Não procura nada de tempos em
// tempos: só reage aos avisos dos modelos do Plasma (tocadores, janelas e fluxos de som).
//
// A REGRA. O sistema não diz a que JANELA pertence uma sessão de reprodução ou um som; diz a que PROCESSO. O destino só
// é conhecido quando o processo tem uma única janela, contando as de outras áreas de trabalho. O Firefox com duas
// janelas é um processo só: não há como saber qual delas toca, e as miniaturas dele ficam sem comandos (a reprodução
// continua no topo e no próprio navegador). Sessão e som são conferidos cada um por si. Título, nome do aplicativo,
// capa, foco e ordem nunca entram na conta.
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
    // o que uma janela deste processo pode comandar com certeza
    function doProcesso(pid) {
        versao
        const v = { sessao: null, fluxos: [], ambiguo: false }
        if (!(pid > 0)) return v
        const s = sessoesDe(pid), f = som.item ? som.item.streamsForPid(pid) : []
        const unica = quantasJanelas(pid) === 1
        if (unica && s.length === 1) v.sessao = s[0]
        if (unica) v.fluxos = f
        v.ambiguo = !unica && (s.length > 0 || f.length > 0) || s.length > 1
        return v
    }
    // "nenhuma" · "janela" (alguma janela do grupo tem comandos certos) · "compacto" (há mídia, sem destino conhecido)
    function situacao(delegado) {
        versao
        const t = delegado ? delegado.parentTask : null
        if (!t || t.tooltipControlsEnabled !== true) return "nenhuma"
        const v = Array.from(delegado.windows).map(j => doProcesso(pidDe(j)))
        if (v.some(x => x.sessao || x.fluxos.length > 0)) return "janela"
        return v.some(x => x.ambiguo) ? "compacto" : "nenhuma"
    }
    readonly property int volumeCheio: som.item ? som.item.normalVolume : 65536
}
