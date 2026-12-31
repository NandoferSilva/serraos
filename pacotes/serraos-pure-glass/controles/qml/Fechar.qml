// SerraOS — controles: o × do aviso. No estilo que o Kirigami usa ali, o símbolo faz parte do fundo do botão: ao encobrir um, o outro sai junto, e
// por isso é redesenhado aqui. O botão continua o nativo, com o nome, a dica, o clique e o teclado dele.
import QtQuick
import QtQuick.Window

Traje {
    id: raiz
    anchors.fill: parent
    Encobre { de: raiz; target: raiz.alvo.background }
    Rectangle {
        anchors.fill: parent
        radius: 9
        color: raiz.cores.sobre
        visible: raiz.alvo.enabled && (raiz.alvo.hovered || raiz.alvo.down)
    }
    Image {
        anchors.centerIn: parent
        width: 16; height: 16
        sourceSize: Qt.size(Math.ceil(16 * Screen.devicePixelRatio), Math.ceil(16 * Screen.devicePixelRatio))
        source: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='" + raiz.hex(raiz.cores.avisoTexto)
            + "' stroke-width='2.4' stroke-linecap='round'><path d='M5 5l14 14m0-14L5 19'/></svg>"
    }
    Anel { cores: raiz.cores; anchors.fill: parent; radius: 9; visible: raiz.alvo.visualFocus }
}
