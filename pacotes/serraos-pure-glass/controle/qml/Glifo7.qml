// SerraOS — Central de Controle (0.7): um símbolo da Central de Controle, na cor pedida.
import QtQuick
import QtQuick.Window
import "desenhos.js" as Desenhos

Image {
    id: raiz
    property string nome
    property color cor: "white"
    property real tamanho: 19
    property real traco: 1.85
    function hex(c) {
        const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2)
        return "#" + h(c.r) + h(c.g) + h(c.b)
    }
    width: tamanho
    height: tamanho
    source: nome ? "data:image/svg+xml;utf8," + encodeURIComponent(Desenhos.svg(nome, hex(cor), traco)) : ""
    sourceSize: Qt.size(Math.ceil(tamanho * Screen.devicePixelRatio), Math.ceil(tamanho * Screen.devicePixelRatio))
    smooth: true
    Accessible.ignored: true
}
