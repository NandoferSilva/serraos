// SerraOS — indicadores: um símbolo da família, na cor pedida
import QtQuick
import QtQuick.Window
import "desenhos.js" as Desenhos

Image {
    property string nome
    property color cor: "white"
    property real traco: 1.85
    function hex(c) { const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2); return "#" + h(c.r) + h(c.g) + h(c.b) }
    source: nome ? "data:image/svg+xml;utf8," + encodeURIComponent(Desenhos.svg(nome, hex(cor), traco)) : ""
    sourceSize: Qt.size(Math.ceil(width * Screen.devicePixelRatio), Math.ceil(height * Screen.devicePixelRatio))
    smooth: true
    Accessible.ignored: true
}
