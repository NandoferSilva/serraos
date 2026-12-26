// SerraOS — prova do calendário: cópia do Material da Central, com o raio ajustável (na consolidação, um só).
// Material do painel, no mesmo princípio da Dock aprovada na 0.6 (sombra só do
// lado de fora, uma base de vidro, luz discreta, borda de 1 px). O desfoque é o do KWin, pedido só
// para o contorno do cartão. Sem desfoque ou com a transparência desativada: base sólida.
import QtQuick
import QtQuick.Effects
import org.serraos.controle

Item {
    id: raiz
    property Cores cores
    property bool comVidro: false
    property real transparencia: 0
    property real raio: 20
    readonly property int sobra: 60

    Item {
        id: sombra
        anchors.fill: parent
        anchors.margins: -raiz.sobra
        visible: false
        layer.enabled: true
        RectangularShadow {
            anchors.fill: parent
            anchors.margins: raiz.sobra
            radius: raiz.raio
            blur: 32
            offset.y: 12
            color: Qt.rgba(2 / 255, 16 / 255, 35 / 255, 0.22)
        }
        RectangularShadow {
            anchors.fill: parent
            anchors.margins: raiz.sobra
            radius: raiz.raio
            blur: 5
            offset.y: 2
            color: Qt.rgba(0, 0, 0, 0.067)
        }
    }
    Item {
        id: miolo
        anchors.fill: sombra
        visible: false
        layer.enabled: true
        Rectangle {
            anchors.fill: parent
            anchors.margins: raiz.sobra
            radius: raiz.raio
            color: "white"
        }
    }
    MultiEffect {
        anchors.fill: sombra
        source: sombra
        maskEnabled: true
        maskInverted: true
        maskSource: miolo
        maskThresholdMin: 0.5
        maskSpreadAtMin: 1
    }
    Rectangle {
        anchors.fill: parent
        radius: raiz.raio
        color: raiz.comVidro ? Qt.rgba(raiz.cores.solido.r, raiz.cores.solido.g, raiz.cores.solido.b, 1 - 0.65 * raiz.transparencia)
                             : raiz.cores.solido
    }
    Rectangle {
        anchors.fill: parent
        radius: raiz.raio
        visible: raiz.comVidro
        gradient: Gradient {
            GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.05) }
            GradientStop { position: 0.6; color: Qt.rgba(1, 1, 1, 0) }
        }
    }
    Rectangle {
        anchors.fill: parent
        radius: raiz.raio
        color: "transparent"
        border.width: 1
        border.color: raiz.cores.moldura
    }
}
