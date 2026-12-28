// SerraOS — Piloto 01: o material dos painéis (as contas de org.serraos.painel, usadas no calendário e na Central),
// sem a sombra, que aqui é a do estilo do Plasma. Uma camada só de vidro.
import QtQuick
import org.serraos.painel

Item {
    id: vidro
    property Cores cores
    property bool comVidro: false
    property real transparencia: 0
    property real raio: 20
    anchors.fill: parent
    z: -1000
    Rectangle {
        anchors.fill: parent
        radius: vidro.raio
        color: vidro.comVidro ? Qt.rgba(vidro.cores.solido.r, vidro.cores.solido.g, vidro.cores.solido.b, 1 - 0.65 * vidro.transparencia) : vidro.cores.solido
    }
    Rectangle {
        anchors.fill: parent
        radius: vidro.raio
        visible: vidro.comVidro
        gradient: Gradient {
            GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.05) }
            GradientStop { position: 0.6; color: Qt.rgba(1, 1, 1, 0) }
        }
    }
    Rectangle {
        anchors.fill: parent
        radius: vidro.raio
        color: "transparent"
        border.width: 1
        border.color: vidro.cores.moldura
    }
}
