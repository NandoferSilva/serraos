// SerraOS — prova do calendário: botões do cabeçalho (título, Hoje e setas).
import QtQuick
import QtQuick.Shapes

Item {
    id: raiz
    property Calendario painel
    property string texto
    property string nome
    property string desenho              // caminho SVG, numa caixa de "caixa" × "caixa"
    property real caixa: 24
    property real tamanhoDesenho: 18
    property real girar: 0
    property real recuo: 0               // margem interna dos lados, quando há texto
    property real tamanhoTexto: 13
    property int peso: 400
    property real entreletras: 0
    property real opacidadeDesenho: 1
    property color fundo: "transparent"
    readonly property real e: painel ? painel.escala : 1
    signal acionado(bool peloTeclado)

    implicitWidth: texto === "" ? 30 * e : conteudo.implicitWidth + 2 * recuo * e
    implicitHeight: 31 * e
    activeFocusOnTab: true
    Accessible.role: Accessible.Button
    Accessible.name: nome
    Accessible.focusable: true
    Accessible.onPressAction: raiz.acionado(true)
    Keys.onPressed: (ev) => {
        if (ev.key === Qt.Key_Space || ev.key === Qt.Key_Return || ev.key === Qt.Key_Enter) {
            ev.accepted = true
            raiz.painel.peloTeclado = true
            if (!ev.isAutoRepeat) raiz.acionado(true)
        }
    }

    Rectangle {
        anchors.fill: parent
        radius: 9 * raiz.e
        color: toque.containsMouse ? raiz.painel.cores.linha : raiz.fundo
    }
    Row {
        id: conteudo
        anchors.centerIn: parent
        spacing: 4 * raiz.e
        Text {
            visible: raiz.texto !== ""
            text: raiz.texto
            anchors.verticalCenter: parent.verticalCenter
            color: raiz.painel.cores.texto
            font.pixelSize: Math.round(raiz.tamanhoTexto * raiz.e)
            font.weight: raiz.peso
            font.letterSpacing: raiz.entreletras * raiz.e
            font.features: { "tnum": 1 }
        }
        Item {
            visible: raiz.desenho !== ""
            anchors.verticalCenter: parent.verticalCenter
            width: raiz.tamanhoDesenho * raiz.e
            height: width
            rotation: raiz.girar
            Shape {
                width: raiz.caixa
                height: raiz.caixa
                transformOrigin: Item.TopLeft
                scale: parent.width / raiz.caixa
                opacity: raiz.opacidadeDesenho
                preferredRendererType: Shape.CurveRenderer
                ShapePath {
                    strokeColor: raiz.painel.cores.texto
                    strokeWidth: 1.8
                    fillColor: "transparent"
                    capStyle: ShapePath.RoundCap
                    joinStyle: ShapePath.RoundJoin
                    PathSvg { path: raiz.desenho }
                }
            }
        }
    }
    Rectangle {
        anchors.fill: parent
        anchors.margins: -3
        radius: 9 * raiz.e + 3
        color: "transparent"
        border.width: 2
        border.color: raiz.painel.cores.destaque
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
