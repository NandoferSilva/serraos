import QtQuick
import org.serraos.controle

Acionavel {
    id: b
    property real escala: 1
    property bool principal: false
    property real maximo: 0
    width: Math.ceil(maximo > 0 ? Math.min(maximo, rotulo.implicitWidth + 24 * escala) : rotulo.implicitWidth + 24 * escala)
    height: Math.round(30 * escala)
    raio: 9 * escala
    opacity: ligado ? 1 : 0.45
    Rectangle { anchors.fill: parent; radius: b.raio; color: !b.cores ? "transparent" : b.principal ? b.cores.acao : b.cores.sobre }
    Rectangle { anchors.fill: parent; radius: b.raio; color: !b.cores ? "transparent" : b.principal ? Qt.rgba(1, 1, 1, 0.14) : b.cores.sobre; visible: b.sobre }
    Text {
        id: rotulo
        anchors.centerIn: parent
        width: Math.min(implicitWidth, b.width - 16 * b.escala)
        text: b.nome
        textFormat: Text.PlainText
        elide: Text.ElideRight
        color: !b.cores ? "transparent" : b.principal ? b.cores.sobreAcao : b.cores.texto
        font.pixelSize: Math.round(13 * b.escala)
        font.weight: 600
        Accessible.ignored: true
    }
}
