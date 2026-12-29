// SerraOS — miniaturas da Dock: a coluna do volume de uma janela, sobre a imagem dela. Só desenha e recebe gestos: o som e
// as contas são do Comandos daquela janela. Fica na mesma janela do seletor, com um fundo quase sólido: nada de segundo vidro.
import QtQuick
import org.kde.kirigami as Kirigami
import org.serraos.painel

Item {
    id: raiz
    property Cores cores
    property real escala: 1
    property var de: null                            // o Comandos da janela
    property string escolhida: ""                    // pelo teclado: vol ou mudo
    readonly property int nivel: de ? de.mostrado : 0
    readonly property bool mudo: de !== null && de.mudo
    readonly property string nome: de ? de.nome : ""
    width: 50 * escala
    height: 145 * escala
    Accessible.role: Accessible.Grouping
    Accessible.name: "Controle de volume · " + nome

    Kirigami.ShadowedRectangle {
        anchors.fill: parent
        radius: 17 * raiz.escala
        color: Qt.alpha(raiz.cores.solido, 0.96)
        border.width: 1
        border.color: raiz.cores.moldura
        shadow.size: 12 * raiz.escala
        shadow.yOffset: 3 * raiz.escala
        shadow.color: Qt.rgba(11 / 255, 24 / 255, 41 / 255, 0.28)
    }
    MouseArea {                                      // a coluna inteira é área de som: nada passa para a imagem embaixo
        anchors.fill: parent
        hoverEnabled: true
        acceptedButtons: Qt.AllButtons
        onClicked: (m) => { if (m.button === Qt.MiddleButton && raiz.de) raiz.de.acionar("mudo") }
        onWheel: (w) => { if (raiz.de) raiz.de.rodar(w.angleDelta.y) }
    }
    component Foco: Rectangle {
        color: "transparent"
        border.width: 2
        border.color: raiz.cores.destaque
    }
    Text {
        y: 7 * raiz.escala
        width: parent.width
        height: 17 * raiz.escala
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        text: raiz.nivel + "%"
        textFormat: Text.PlainText
        color: raiz.cores.texto
        font.pixelSize: Math.round(11 * raiz.escala)
        font.weight: 650
        font.features: { "tnum": 1 }
    }
    Item {
        id: pista
        anchors.horizontalCenter: parent.horizontalCenter
        y: 26 * raiz.escala
        width: 38 * raiz.escala
        height: 86 * raiz.escala
        readonly property real curso: height - cursor.height
        readonly property int value: raiz.nivel
        readonly property int minimumValue: 0
        readonly property int maximumValue: 100
        Accessible.role: Accessible.Slider
        Accessible.name: "Volume · " + raiz.nome
        Accessible.description: raiz.nivel + "%" + (raiz.mudo ? ", som silenciado" : "")
        Item {
            anchors.fill: parent
            opacity: raiz.mudo ? 0.5 : 1
            Rectangle {
                anchors.horizontalCenter: parent.horizontalCenter
                y: 5 * raiz.escala
                width: 5 * raiz.escala; height: parent.height - 10 * raiz.escala; radius: width / 2
                color: raiz.cores.trilhoBarra
            }
            Rectangle {
                anchors.horizontalCenter: parent.horizontalCenter
                y: cursor.y + cursor.height / 2
                width: 5 * raiz.escala; height: parent.height - 5 * raiz.escala - y; radius: width / 2
                color: raiz.cores.destaqueBarra
            }
        }
        Rectangle {
            id: cursor
            anchors.horizontalCenter: parent.horizontalCenter
            y: (1 - Math.max(0, Math.min(100, raiz.nivel)) / 100) * pista.curso
            width: 14 * raiz.escala; height: width; radius: width / 2
            color: "#F7FBFF"
            border.width: 1
            border.color: Qt.rgba(24 / 255, 55 / 255, 80 / 255, 0.28)
        }
        Foco { anchors.fill: parent; anchors.leftMargin: 5 * raiz.escala; anchors.rightMargin: anchors.leftMargin; radius: 10 * raiz.escala; visible: raiz.escolhida === "vol" }
        MouseArea {
            id: dedo
            anchors.fill: parent
            preventStealing: true
            property real folga: 0
            property var doGesto: null               // de quem era o som quando o gesto começou
            function valor(y) { return 100 * (1 - (y - folga - cursor.height / 2) / pista.curso) }
            function largar() { doGesto = null; if (raiz.de) raiz.de.ensaio = -1 }
            onPressed: (m) => {
                if (!raiz.de) return
                doGesto = raiz.de.dono("vol")
                const d = m.y - (cursor.y + cursor.height / 2)
                folga = Math.abs(d) <= cursor.height / 2 + 2 ? d : 0
                if (folga === 0 && d !== 0) raiz.de.por(Math.min(100, valor(m.y)))
            }
            onPositionChanged: (m) => {
                if (!doGesto) return
                if (raiz.de && raiz.de.aindaVale("vol", doGesto)) raiz.de.por(Math.min(100, valor(m.y)))
                else largar()
            }
            onReleased: doGesto = null
            onCanceled: doGesto = null
            onWheel: (w) => { if (raiz.de) raiz.de.rodar(w.angleDelta.y) }
        }
    }
    onDeChanged: dedo.doGesto = null                 // a coluna passou a ser de outra janela, ou fechou: o gesto morre aqui
    MouseArea {
        id: botao
        anchors.horizontalCenter: parent.horizontalCenter
        y: 114 * raiz.escala
        width: 42 * raiz.escala
        height: 27 * raiz.escala
        hoverEnabled: true
        property var doGesto: null
        onPressed: doGesto = raiz.de ? raiz.de.dono("mudo") : null
        onClicked: { if (raiz.de && raiz.de.aindaVale("mudo", doGesto)) raiz.de.acionar("mudo"); doGesto = null }
        onWheel: (w) => { if (raiz.de) raiz.de.rodar(w.angleDelta.y) }
        Accessible.role: Accessible.Button
        Accessible.name: (raiz.mudo ? "Reativar som" : "Silenciar") + " · " + raiz.nome
        Accessible.onPressAction: if (raiz.de) raiz.de.acionar("mudo")
        Rectangle {
            anchors.fill: parent
            radius: 10 * raiz.escala
            color: raiz.mudo ? raiz.cores.acao : raiz.cores.sobre
            visible: raiz.mudo || botao.containsMouse
            opacity: botao.pressed ? 0.8 : 1
        }
        Foco { anchors.fill: parent; anchors.margins: -2; radius: 12 * raiz.escala; visible: raiz.escolhida === "mudo" }
        Text {
            anchors.centerIn: parent
            text: raiz.mudo ? "Ativar" : "Mudo"
            textFormat: Text.PlainText
            color: raiz.mudo ? raiz.cores.sobreAcao : raiz.cores.texto
            font.pixelSize: Math.round(11 * raiz.escala)
            font.weight: 650
        }
    }
}
