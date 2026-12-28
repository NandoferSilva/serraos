import QtQuick
import QtQuick.Window
import "desenhos.js" as Desenhos

Image {
    property string nome
    property color cor: "white"
    property real tamanho: 19
    function hex(c) { const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2); return "#" + h(c.r) + h(c.g) + h(c.b) }
    width: tamanho
    height: tamanho
    source: nome ? "data:image/svg+xml;utf8," + encodeURIComponent(Desenhos.svg(nome, hex(cor))) : ""
    sourceSize: Qt.size(Math.ceil(tamanho * Screen.devicePixelRatio), Math.ceil(tamanho * Screen.devicePixelRatio))
    Accessible.ignored: true
}
