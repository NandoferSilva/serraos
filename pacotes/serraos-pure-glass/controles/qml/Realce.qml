// SerraOS — controles: a marca do item da lista sob o ponteiro ou com o teclado. Mora na marca nativa, que já sabe onde e quando estar.
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    property Item lista: null
    readonly property Item fundo: { for (const f of alvo.children) if (f !== raiz && ("imagePath" in f)) return f; return null }
    Encobre { de: raiz; target: raiz.fundo }
    // na grade não há cartão por baixo: o véu dos cartões entra só sob a marca, para o nome manter 4,5:1 com uma janela clara atrás
    Rectangle { anchors.fill: marca; radius: 10; color: raiz.cores.veu; visible: raiz.grade && raiz.cores.lidas.veu > 0 }
    Rectangle {
        id: marca
        anchors.fill: parent
        anchors.leftMargin: 4; anchors.rightMargin: 4; anchors.topMargin: 2; anchors.bottomMargin: 1
        radius: 10
        color: raiz.cores.sobre
        border.width: raiz.teclado ? 2 : 0
        border.color: raiz.cores.destaque
    }
    // o Plasma leva o foco junto com o ponteiro: o anel só aparece quando o ponteiro não está no item. Sem lista, é a marca de foco dos detalhes
    HoverHandler { id: mouse; parent: raiz.lista ? raiz.lista.contentItem : raiz; enabled: raiz.lista !== null }
    readonly property bool grade: lista !== null && ("cellWidth" in lista)
    readonly property bool sobre: mouse.hovered && mouse.point.position.y >= alvo.y && mouse.point.position.y < alvo.y + alvo.height
                                  && (!grade || (mouse.point.position.x >= alvo.x && mouse.point.position.x < alvo.x + alvo.width))
    // a grade já abre com o primeiro item marcado, também pelo mouse: ali o anel espera a primeira seta do teclado
    property bool andou: false
    property int antes: grade ? lista.currentIndex : -1
    Connections {
        target: raiz.grade ? raiz.lista : null
        function onCurrentIndexChanged() {
            const i = raiz.lista.currentIndex, p = mouse.point.position
            raiz.andou = i >= 0 && raiz.antes >= 0 && !(mouse.hovered && raiz.lista.indexAt(p.x, p.y) === i)
            raiz.antes = i
        }
    }
    readonly property bool teclado: lista === null || (lista.activeFocus && !sobre && (!grade || andou))
}
