// SerraOS — prova 0.6 r10: material da Dock (opção 2 aprovada). Camadas, de baixo para cima:
// sombra curta · base de vidro (uma só, com a transparência do nível) · luz vertical muito
// suave que some a 2/3 da altura · borda interna de 1 px. O fio de luz por dentro do alto só existe
// no acabamento 2: somado à borda, deixava uma linha clara e os cantos com degraus (r12, no PC).
// Nada de captura da tela nem animação: o desfoque continua sendo o do KWin.
import QtQuick
import QtQuick.Effects
import QtQuick.Shapes

Item {
    id: raiz

    property bool escuro: false
    property bool comVidro: false
    property real transparencia: 0
    property int acabamento: 3          // 1 = r9 · 2 = r10, com o fio de luz (para comparar) · 3 = r13
    property bool encostada: false
    readonly property bool novo: acabamento >= 2
    readonly property real raio: 20

    // sombra curta só do lado de fora: sob o vidro ela escureceria o material
    readonly property int folga: 14
    Item {
        id: sombra
        anchors.fill: parent
        anchors.margins: -raiz.folga
        visible: false
        layer.enabled: raiz.novo && !raiz.encostada
        RectangularShadow {
            anchors.fill: parent
            anchors.margins: raiz.folga
            radius: raiz.raio
            blur: 9
            offset.y: 3
            color: Qt.rgba(3 / 255, 13 / 255, 25 / 255, raiz.escuro ? 0.40 : 0.24)
        }
    }
    Item {
        id: miolo
        anchors.fill: sombra
        visible: false
        layer.enabled: sombra.layer.enabled
        Rectangle {
            anchors.fill: parent
            anchors.margins: raiz.folga
            radius: raiz.raio
            color: "white"
        }
    }
    MultiEffect {
        anchors.fill: sombra
        visible: sombra.layer.enabled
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
        color: {
            if (!raiz.comVidro) {
                return raiz.escuro ? "#202B34" : "#F5F7F9"
            }
            const a = 1 - raiz.transparencia
            if (raiz.novo) {
                return raiz.escuro ? Qt.rgba(38 / 255, 51 / 255, 63 / 255, a) : Qt.rgba(240 / 255, 244 / 255, 247 / 255, a)
            }
            return raiz.escuro ? Qt.rgba(24 / 255, 40 / 255, 50 / 255, a) : Qt.rgba(240 / 255, 244 / 255, 247 / 255, a)
        }
    }
    Rectangle {
        anchors.fill: parent
        radius: raiz.raio
        visible: raiz.novo && raiz.comVidro
        gradient: Gradient {
            GradientStop { position: 0; color: Qt.rgba(1, 1, 1, raiz.escuro ? 0.118 : 0.32) }
            GradientStop { position: 0.67; color: Qt.rgba(1, 1, 1, 0) }
            GradientStop { position: 0.671; color: Qt.rgba(7 / 255, 20 / 255, 36 / 255, 0) }
            GradientStop { position: 1; color: Qt.rgba(7 / 255, 20 / 255, 36 / 255, 0.031) }
        }
    }
    Shape {
        // fio de luz: o contorno do alto menos ele mesmo 1 px abaixo (afina nos cantos)
        anchors.fill: parent
        visible: raiz.acabamento === 2 && raiz.comVidro
        preferredRendererType: Shape.CurveRenderer
        ShapePath {
            strokeWidth: -1
            fillColor: Qt.rgba(1, 1, 1, raiz.escuro ? 0.44 : 0.69)
            startX: 0; startY: raiz.raio
            PathArc { x: raiz.raio; y: 0; radiusX: raiz.raio; radiusY: raiz.raio }
            PathLine { x: raiz.width - raiz.raio; y: 0 }
            PathArc { x: raiz.width; y: raiz.raio; radiusX: raiz.raio; radiusY: raiz.raio }
            PathLine { x: raiz.width; y: raiz.raio + 1 }
            PathArc { x: raiz.width - raiz.raio; y: 1; radiusX: raiz.raio; radiusY: raiz.raio; direction: PathArc.Counterclockwise }
            PathLine { x: raiz.raio; y: 1 }
            PathArc { x: 0; y: raiz.raio + 1; radiusX: raiz.raio; radiusY: raiz.raio; direction: PathArc.Counterclockwise }
            PathLine { x: 0; y: raiz.raio }
        }
    }
    Rectangle {
        anchors.fill: parent
        radius: raiz.raio
        color: "transparent"
        border.width: 1
        border.color: {
            if (raiz.novo && raiz.comVidro) {
                return Qt.rgba(1, 1, 1, raiz.escuro ? 0.18 : (raiz.acabamento === 2 ? 0.57 : 0.30))
            }
            return raiz.escuro ? Qt.rgba(1, 1, 1, 0.15) : Qt.rgba(23 / 255, 41 / 255, 60 / 255, 0.14)
        }
    }
}
