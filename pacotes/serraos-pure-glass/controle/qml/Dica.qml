// SerraOS — Central de Controle (0.7): dica curta dentro do cartão, para um texto que não coube no controle. Aparece com
// o ponteiro parado ou com o foco do teclado no controle.
import QtQuick
import org.serraos.painel

Rectangle {
    id: raiz
    property Cores cores
    property real escala: 1
    property Item alvo: null
    property string texto
    property bool pedida: false         // ponteiro ou foco de teclado no alvo
    property bool mostrando: false
    visible: mostrando && pedida && texto !== "" && alvo !== null
    onPedidaChanged: { mostrando = false; if (pedida) espera.restart(); else espera.stop() }
    Timer { id: espera; interval: 500; onTriggered: { raiz.situar(); raiz.mostrando = true } }
    function situar() {
        if (!alvo) return
        const p = alvo.mapToItem(parent, 0, alvo.height + 6)
        x = Math.max(12, Math.min(parent.width - width - 12, p.x + alvo.width - width))
        y = p.y
    }
    onWidthChanged: situar()
    Connections {
        target: raiz.alvo
        function onXChanged() { raiz.situar() }
        function onYChanged() { raiz.situar() }
        function onWidthChanged() { raiz.situar() }
        function onHeightChanged() { raiz.situar() }
    }
    z: 30
    width: Math.min(rotulo.implicitWidth + 20, parent.width - 24)
    height: rotulo.height + 14
    radius: 10
    color: cores.solido
    border.width: 1
    border.color: cores.moldura
    Rectangle { anchors.fill: parent; anchors.margins: -1; z: -1; radius: 11; color: Qt.rgba(0, 0, 0, 0.22) }
    Text {
        id: rotulo
        x: 10; y: 7
        width: Math.min(implicitWidth, raiz.parent.width - 44)
        text: raiz.texto
        textFormat: Text.PlainText
        wrapMode: Text.WordWrap
        color: raiz.cores.texto
        font.pixelSize: 12 * raiz.escala
    }
}
