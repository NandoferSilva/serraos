// SerraOS — Tempo: os botões do painel (Mudar local, Buscar, Voltar).
import QtQuick
import QtQuick.Shapes

Item {
    id: raiz
    property var painel
    property string texto
    property string desenho                  // caminho SVG numa caixa de 24 × 24, no lugar do texto
    property string nome: texto
    readonly property real e: painel ? painel.escala : 1
    signal acionado(bool peloTeclado)
    implicitWidth: texto !== "" ? letra.implicitWidth + 20 * e : 28 * e
    implicitHeight: 30 * e
    opacity: enabled ? 1 : 0.5
    activeFocusOnTab: enabled
    Accessible.role: Accessible.Button
    Accessible.name: nome
    Accessible.focusable: true
    Accessible.onPressAction: raiz.acionado(true)
    Keys.onPressed: (ev) => {
        raiz.painel.peloTeclado = true
        if (ev.key === Qt.Key_Space || ev.key === Qt.Key_Return || ev.key === Qt.Key_Enter) { ev.accepted = true; if (!ev.isAutoRepeat) raiz.acionado(true) }
    }
    Rectangle { anchors.fill: parent; radius: 8 * raiz.e; color: raiz.texto !== "" ? raiz.painel.cores.fundoDoBotao : "transparent" }
    Rectangle { anchors.fill: parent; radius: 8 * raiz.e; color: raiz.painel.cores.sobre; visible: toque.containsMouse }
    Text {
        id: letra
        anchors.centerIn: parent
        text: raiz.texto
        color: raiz.painel.cores.acaoNoBotao
        font.pixelSize: Math.round(12.5 * raiz.e)
        font.weight: 630
        Accessible.ignored: true
    }
    Shape {
        visible: raiz.desenho !== ""
        width: 24; height: 24
        anchors.centerIn: parent
        scale: 18 * raiz.e / 24
        preferredRendererType: Shape.CurveRenderer
        ShapePath {
            strokeColor: raiz.painel.cores.texto; strokeWidth: 1.8; fillColor: "transparent"; capStyle: ShapePath.RoundCap; joinStyle: ShapePath.RoundJoin
            PathSvg { path: raiz.desenho }
        }
    }
    Rectangle {
        anchors.fill: parent; anchors.margins: -3
        radius: 8 * raiz.e + 3; color: "transparent"; border.width: 2; border.color: raiz.painel.cores.destaque
        visible: raiz.activeFocus && raiz.painel.peloTeclado
    }
    MouseArea {
        id: toque
        anchors.fill: parent
        hoverEnabled: true
        onPressed: raiz.painel.peloTeclado = false
        onClicked: raiz.acionado(false)
    }
}
