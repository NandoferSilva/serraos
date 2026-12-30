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
    property string programa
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

    // o destaque é só para uma ação única cuja função se conhece com certeza: a de anotar do Spectacle, que é a primeira e única ação do aviso
    // com um arquivo. O Plasma não diz o que as outras fazem, nem se apagam algo, então ficam neutras. Nunca pelo texto do botão
    readonly property bool conhecida: botoes.length === 1 && programa === "spectacle" && mi.urls.length === 1 && botoes[0].acao === "1"

    Item {                                       // da esquerda para a direita, encostadas à direita, em quantas linhas precisar
        id: fila
        visible: !r.respondendo
        width: parent.width
        onWidthChanged: dispor()
        function dispor() {
            const v = r.escala * 6, linhas = [[]]; let x = 0
            for (const f of children) {
                if (f.width <= 0 || !("largo" in f)) continue      // sem olhar "visible": com o painel fechado ele é falso para todos
                if (x > 0 && x + f.width > width) { linhas.push([]); x = 0 }
                linhas[linhas.length - 1].push(f); x += f.width + v
            }
            let y = 0
            for (const l of linhas) {
                let alto = 0; x = width
                for (const f of [...l].reverse()) { x -= f.width; f.x = Math.round(x); f.y = y; x -= v; alto = Math.max(alto, f.height) }
                y += alto + v
            }
            height = Math.max(0, y - v)
        }
        Repeater {
            model: r.botoes
            onItemAdded: fila.dispor()
            onItemRemoved: Qt.callLater(fila.dispor)
            BotaoTexto {
                required property var modelData
                readonly property bool largo: true
                cores: r.cores
                escala: r.escala
                maximo: r.width
                nome: modelData.rotulo || ""
                principal: r.conhecida
                onWidthChanged: fila.dispor()
                onHeightChanged: fila.dispor()
                onAcionado: if (modelData.acao === "inline-reply") resposta.item.comecar(); else r.mi.actionInvoked(modelData.acao)
            }
        }
        Loader { readonly property bool largo: true; sourceComponent: r.extra; visible: r.extra !== null; onWidthChanged: fila.dispor(); onLoaded: fila.dispor() }
    }
    Loader {
        id: resposta
        width: parent.width
        active: r.mi.hasReplyAction
        visible: r.respondendo
        sourceComponent: Resposta { mi: r.mi; cores: r.cores; escala: r.escala; podeVoltar: !r.soResposta }
    }
}
