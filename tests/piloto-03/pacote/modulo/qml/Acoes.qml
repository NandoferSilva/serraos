// SerraOS — avisos: os botões que o aplicativo ofereceu, à direita e quebrando linha se não couberem. A resposta abre no mesmo lugar.
// Cada botão leva o nome da ação dada pelo aplicativo; quem sabe de qual aviso se trata é o Plasma.
import QtQuick
import org.serraos.painel

Item {
    id: r
    property var mi
    property Cores cores
    property real escala: 1
    property bool historico: false
    property Component extra: null               // o "…" dos arquivos, no fim da linha
    readonly property var botoes: {
        const l = [], n = mi.actionNames || [], t = mi.actionLabels || []
        if (historico && mi.addDefaultAction) l.push({ acao: "default", rotulo: mi.defaultActionLabel })
        if (mi.hasReplyAction) l.push({ acao: "inline-reply", rotulo: mi.replyActionLabel || i18nc("Reply to message", "Reply") })
        for (let i = 0; i < n.length; ++i) l.push({ acao: n[i], rotulo: t[i] || n[i] })
        return l
    }
    readonly property bool soResposta: mi.hasReplyAction && botoes.length === 1
    readonly property bool respondendo: mi.hasReplyAction && (soResposta || mi.replying)
    implicitHeight: respondendo ? resposta.height : fila.height
    height: implicitHeight

    Flow {
        id: fila
        visible: !r.respondendo
        width: parent.width
        spacing: 6 * r.escala
        layoutDirection: Qt.RightToLeft          // o último fica à direita; por isso a lista entra ao contrário
        Loader { sourceComponent: r.extra; visible: r.extra !== null }
        Repeater {
            model: [...r.botoes].reverse()
            BotaoTexto {
                required property var modelData
                cores: r.cores
                escala: r.escala
                maximo: r.width
                nome: modelData.rotulo || ""
                principal: r.botoes.length === 1 || modelData.acao === "inline-reply"
                onAcionado: if (modelData.acao === "inline-reply") resposta.item.comecar(); else r.mi.actionInvoked(modelData.acao)
            }
        }
    }
    Loader {
        id: resposta
        width: parent.width
        active: r.mi.hasReplyAction
        visible: r.respondendo
        sourceComponent: Resposta { mi: r.mi; cores: r.cores; escala: r.escala; podeVoltar: !r.soResposta }
    }
}
