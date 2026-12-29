// SerraOS — avisos: o material dos painéis, um pouco mais opaco, porque o aviso cai em cima de qualquer janela. Sólido sem vidro. A sombra é a nativa.
import QtQuick
import org.serraos.topo
import org.serraos.painel

Item {
    id: fundo
    property Cores cores
    property real raio: 18
    readonly property bool comVidro: Vidro.desfoque && cores !== null && cores.opacidade < 1
    anchors.fill: parent
    z: -1000
    Rectangle { anchors.fill: parent; radius: fundo.raio; color: fundo.cores ? Qt.alpha(fundo.cores.solido, fundo.comVidro ? 0.18 + 0.82 * fundo.cores.opacidade : 1) : "transparent" }
    Rectangle {
        anchors.fill: parent
        radius: fundo.raio
        visible: fundo.comVidro
        gradient: Gradient { GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.05) } GradientStop { position: 0.6; color: Qt.rgba(1, 1, 1, 0) } }
    }
    Rectangle { anchors.fill: parent; radius: fundo.raio; color: "transparent"; border.width: 1; border.color: fundo.cores ? fundo.cores.moldura : "transparent" }
}
