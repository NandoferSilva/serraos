// SerraOS — controles: uma unidade de Discos e dispositivos: o nome, a barra de espaço usado (com os mesmos números que o Plasma escreve) e o lugar
// da ação. Ao lado do nome quando ele cabe numa linha; embaixo quando ele seria cortado ou quando há um motivo de recusa para ler.
import QtQuick
import QtQuick.Layouts
import QtQuick.Templates as T

Traje {
    id: raiz
    anchors.fill: parent
    z: -1                                     // a caixa da recusa fica atrás do texto
    readonly property Item icone: roupa.achar(alvo, (x) => ("isMask" in x) && ("source" in x), 4)
    readonly property Item linha: icone ? icone.parent : null
    readonly property Item titulo: linha ? roupa.texto(linha) : null
    readonly property Item coluna: titulo ? titulo.parent : null
    readonly property Item escrito: coluna && coluna.children.length > 1 ? coluna.children[1] : null      // o espaço livre, o andamento ou a mensagem do sistema
    readonly property var botoes: linha ? [...linha.children].filter((x) => x instanceof T.Button) : []
    readonly property Item acao: botoes.length > 1 ? botoes[0] : null
    readonly property Item seta: botoes.length > 1 ? botoes[1] : null
    readonly property bool recado: alvo.isOperationFinished && alvo.hasMessage
    readonly property bool mostra: coluna !== null && !alvo.deviceIsBusy && !recado && alvo.deviceSize > 0 && alvo.deviceFreeSpace > 0
    readonly property real usado: mostra ? Math.max(0, Math.min(1, 1 - alvo.deviceFreeSpace / alvo.deviceSize)) : 0

    // a conta é feita com o lugar que o nome teria ao lado do botão, e não com o que ele tem agora: assim o resultado não muda o próprio motivo
    TextMetrics { id: medida; font: raiz.titulo ? raiz.titulo.font : Qt.font({}); text: raiz.titulo ? raiz.titulo.text : "" }
    readonly property real aoLado: acao ? linha.width - icone.width - acao.implicitWidth - daSeta - 2 * vao : 0
    readonly property bool cabe: medida.advanceWidth <= aoLado
    readonly property bool quer: acao !== null && acao.visible && (!cabe || recado)
    readonly property bool parado: alvo.deviceIsBusy || (acao !== null && acao.down)       // montando, removendo ou com o botão apertado, nada muda de lugar
    property bool empilha: false
    function decidir() { if (!parado) empilha = quer }
    onQuerChanged: Qt.callLater(decidir)
    onParadoChanged: Qt.callLater(decidir)
    Component.onCompleted: decidir()
    readonly property real alturaDaAcao: acao ? acao.height : 0
    // o que fica à direita da coluna do texto, pelas medidas das peças, e não pelas posições: lê-las faria a conta depender do próprio resultado
    readonly property real vao: linha ? linha.spacing : 0
    readonly property real daSeta: seta && seta.visible ? seta.width + vao : 0
    readonly property real alem: acao && acao.visible ? acao.implicitWidth + vao + (empilha ? 0 : daSeta) : daSeta
    readonly property real sobra: Math.max(0, alem - daSeta)
    readonly property bool solta: mostra || empilha
    readonly property bool caixa: empilha && recado && escrito !== null && escrito.visible

    // um nome comprido ganha a segunda linha antes de ser cortado
    Troca { de: raiz; target: raiz.titulo; property: "maximumLineCount"; value: raiz.empilha && raiz.escala >= 1.3 ? 3 : 2 }
    Troca { de: raiz; target: raiz.titulo; property: "wrapMode"; value: Text.Wrap }
    Troca { de: raiz; target: raiz.solta && raiz.titulo ? raiz.titulo.Layout : null; property: "minimumHeight"; value: raiz.acao && !raiz.empilha ? raiz.alturaDaAcao : 32 }
    Troca { de: raiz; target: raiz.solta ? raiz.titulo : null; property: "verticalAlignment"; value: Text.AlignVCenter }
    Troca { de: raiz; target: raiz.empilha && raiz.titulo ? raiz.titulo.Layout : null; property: "rightMargin"; value: -raiz.sobra }
    Troca { de: raiz; target: raiz.empilha && raiz.titulo && raiz.escrito && !raiz.escrito.visible ? raiz.titulo.Layout : null; property: "bottomMargin"; value: raiz.alturaDaAcao + 2 }
    Troca { de: raiz; target: raiz.solta && raiz.escrito ? raiz.escrito.Layout : null; property: "rightMargin"; value: raiz.caixa ? 8 - raiz.alem : -raiz.alem }
    Troca { de: raiz; target: raiz.caixa ? raiz.escrito.Layout : null; property: "leftMargin"; value: 9 }
    Troca { de: raiz; target: raiz.caixa ? raiz.escrito.Layout : null; property: "topMargin"; value: 9 }
    Troca { de: raiz; target: raiz.empilha && raiz.escrito ? raiz.escrito.Layout : null; property: "bottomMargin"; value: raiz.alturaDaAcao + (raiz.mostra ? 14 : raiz.caixa ? 12 : 2) }
    Troca { de: raiz; target: raiz.empilha && raiz.acao ? raiz.acao.Layout : null; property: "rightMargin"; value: -raiz.daSeta }
    Repeater {
        model: raiz.linha ? [...raiz.linha.children].filter((x) => x !== raiz.coluna) : []
        Item {
            id: peca
            required property var modelData
            Troca { de: raiz; target: raiz.solta && peca.modelData ? peca.modelData.Layout : null; property: "alignment"; value: raiz.empilha && peca.modelData === raiz.acao ? Qt.AlignBottom : Qt.AlignTop }
        }
    }
    Troca { de: raiz; target: raiz.mostra ? raiz.linha.Layout : null; property: "bottomMargin"; value: raiz.empilha ? 4 : 15 }
    function legendar() { for (const x of escrito ? escrito.children : []) if ("cheia" in x) x.cheia = caixa }      // a legenda do texto, que é outro traje
    onCaixaChanged: Qt.callLater(legendar)
    Rectangle {                               // o motivo da recusa, na largura toda
        visible: raiz.caixa
        x: raiz.caixa ? raiz.linha.x + raiz.coluna.x : 0
        y: raiz.caixa ? raiz.linha.y + raiz.coluna.y + raiz.escrito.y - 6 : 0
        width: raiz.caixa ? raiz.linha.width - raiz.coluna.x - 2 : 0
        height: raiz.caixa ? raiz.escrito.height + 12 : 0
        radius: 8
        color: raiz.cores.fundoDoBotao
    }
    Rectangle {
        objectName: "serraos-espaco"
        visible: raiz.mostra
        x: raiz.mostra ? raiz.linha.x + raiz.coluna.x : 0
        y: raiz.mostra && raiz.escrito ? raiz.linha.y + raiz.coluna.y + raiz.escrito.y + raiz.escrito.height + 3 : 0
        width: raiz.mostra ? raiz.linha.width - raiz.coluna.x - 6 : 0
        height: 5; radius: 2.5
        color: raiz.cores.trilhoBarra
        Rectangle { x: raiz.LayoutMirroring.enabled ? parent.width - width : 0; width: Math.max(5, parent.width * raiz.usado); height: 5; radius: 2.5; color: raiz.usado >= 0.95 ? raiz.alvo.subtitleColor : raiz.cores.destaqueBarra }
    }
}
