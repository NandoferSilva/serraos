// SerraOS — prova 0.7: brilho e volume. Mostra o valor real; o arraste e as setas mexem só no desenho
// e, ao soltar, o valor real volta. Nenhum comando sai daqui.
import QtQuick

Item {
    id: raiz
    property Cores cores
    property string titulo
    property string glifo
    property int valor: 0                // real; pode passar de 100
    property bool mudo: false
    property bool botaoNoGlifo: false    // volume: o símbolo é o botão de mudo
    property real escala: 1
    signal tentativa()                   // alguém mexeu: avisar que é só leitura
    signal mudoAcionado()

    property int ensaio: -1              // valor sob o dedo; -1 = mostrando o real
    readonly property int mostrado: ensaio >= 0 ? ensaio : valor
    readonly property real fracao: Math.max(0, Math.min(100, mostrado)) / 100
    implicitHeight: cabeca.height + 6 + 18

    Timer { id: voltar; interval: 700; onTriggered: raiz.ensaio = -1 }
    function mexer(v) {
        voltar.stop()
        ensaio = Math.max(0, Math.min(100, Math.round(v)))
    }

    Item {
        id: cabeca
        width: parent.width
        height: Math.max(19, rotulo.implicitHeight)
        Glifo7 {
            visible: !raiz.botaoNoGlifo
            anchors.verticalCenter: parent.verticalCenter
            nome: raiz.glifo
            cor: raiz.cores.texto
        }
        Acionavel {
            visible: raiz.botaoNoGlifo
            cores: raiz.cores
            x: -4
            anchors.verticalCenter: parent.verticalCenter
            width: 27; height: 27
            raio: 6
            ligado: raiz.botaoNoGlifo
            nome: raiz.mudo ? "Ativar som" : "Silenciar"
            onAcionado: raiz.mudoAcionado()
            Rectangle { anchors.fill: parent; radius: 6; color: raiz.cores.sobre; visible: parent.sobre }
            Glifo7 { anchors.centerIn: parent; nome: raiz.glifo; cor: raiz.cores.texto }
        }
        Text {
            id: rotulo
            x: 27
            anchors.verticalCenter: parent.verticalCenter
            text: raiz.titulo
            textFormat: Text.PlainText
            color: raiz.cores.texto
            font.pixelSize: 13 * raiz.escala; font.weight: 580
        }
        Text {
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            text: (raiz.mudo ? "Mudo · " : "") + raiz.mostrado + "%"
            textFormat: Text.PlainText
            color: raiz.cores.apoio
            font.pixelSize: 12 * raiz.escala
            font.features: { "tnum": 1 }
        }
    }
    Item {
        id: pista
        x: 1
        y: cabeca.height + 6
        width: parent.width - 2
        height: 18
        opacity: raiz.mudo ? 0.65 : 1
        activeFocusOnTab: true
        property bool foiPeloMouse: false
        onActiveFocusChanged: if (!activeFocus) foiPeloMouse = false
        Accessible.role: Accessible.Slider
        Accessible.name: raiz.titulo
        Accessible.description: (raiz.mudo ? "Mudo, " : "") + raiz.mostrado + "%"
        Accessible.focusable: true
        readonly property int value: raiz.mostrado          // para o leitor de tela
        readonly property int minimumValue: 0
        readonly property int maximumValue: 100
        Keys.onPressed: (e) => {
            const passo = { [Qt.Key_Left]: -5, [Qt.Key_Down]: -5, [Qt.Key_Right]: 5, [Qt.Key_Up]: 5 }[e.key]
            if (passo !== undefined) {
                e.accepted = true
                raiz.mexer(Math.min(100, raiz.mostrado) + passo)
                raiz.tentativa()
                voltar.restart()
            }
        }
        Rectangle {
            id: trilho
            anchors.verticalCenter: parent.verticalCenter
            width: parent.width; height: 6; radius: 3
            color: raiz.cores.trilho
        }
        Rectangle {
            anchors.verticalCenter: parent.verticalCenter
            width: botao.x + 8; height: 6; radius: 3
            color: raiz.cores.destaque
        }
        Rectangle {
            id: botao
            x: raiz.fracao * (parent.width - width)
            anchors.verticalCenter: parent.verticalCenter
            width: 16; height: 16; radius: 8
            color: "#F7FBFF"
            border.width: 1
            border.color: Qt.rgba(24 / 255, 55 / 255, 80 / 255, 0.16)
        }
        Rectangle {
            anchors.fill: parent
            anchors.margins: -3
            radius: 12
            color: "transparent"
            border.width: 2
            border.color: raiz.cores.destaque
            visible: pista.activeFocus && !pista.foiPeloMouse
        }
        MouseArea {
            anchors.fill: parent
            anchors.topMargin: -4
            anchors.bottomMargin: -4
            preventStealing: true
            function valorEm(x) { return 100 * (x - 8) / (pista.width - 16) }
            onPressed: (m) => {
                pista.foiPeloMouse = true
                pista.forceActiveFocus(Qt.MouseFocusReason)
                raiz.mexer(valorEm(m.x))
            }
            onPositionChanged: (m) => raiz.mexer(valorEm(m.x))
            onReleased: {
                raiz.tentativa()
                voltar.restart()
            }
            onCanceled: raiz.ensaio = -1
        }
    }
}
