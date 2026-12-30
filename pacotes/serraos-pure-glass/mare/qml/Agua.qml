// SerraOS — o desenho da Maré. A placa de vídeo faz a conta de cada ponto; daqui só saem números, e nada se redesenha se eles não mudam.
import QtQuick
import QtQuick.Window

ShaderEffect {
    property bool escuro: false
    property real nivel: 0
    property real onda: 0
    property real raio: -30
    property real brilho: 0
    readonly property real ponto: height > 0 ? 52 / (height * Screen.devicePixelRatio) : 1
    readonly property color alto: escuro ? "#9BFFE8" : "#58F7CE"
    readonly property color meio: escuro ? "#3FF8C8" : "#03BC98"
    readonly property color fundo: escuro ? "#15D7BF" : "#00876D"
    fragmentShader: "qrc:/org/serraos/mare/mare.frag.qsb"
}
