// SerraOS — Central de Controle (0.7): brilho e volume. Mostra o valor real e pede a mudança enquanto o dedo anda.
//  - Durante o gesto manda no desenho o valor sob o dedo, e os pedidos saem no máximo a cada 40 ms,
//    sempre com o último valor. Ao soltar, segura esse valor até o sistema confirmar (ou 0,9 s): uma
//    resposta atrasada de um pedido antigo não faz o cursor saltar para trás.
//  - Só pede depois de um gesto: abrir, fechar ou receber um valor de fora não escreve nada.
//  - Acima de 100% (volume amplificado por fora) o cursor fica em 100% e o número diz o valor real.
//    Apertar o botão do cursor sem arrastar não muda nada, nem reduz esse valor.
import QtQuick
import org.serraos.painel

Item {
    id: raiz
    property Cores cores
    property string titulo
    property string glifo
    property int valor: 0                // real; pode passar de 100
    property bool mudo: false
    property bool botaoNoGlifo: false    // volume: o símbolo é o botão de mudo
    property real escala: 1
    signal pedido(int novo)
    signal mudoAcionado()

    property int ensaio: -1              // valor sob o dedo ou à espera da confirmação; -1 = o real
    readonly property int mostrado: ensaio >= 0 ? ensaio : valor
    readonly property real fracao: Math.max(0, Math.min(100, mostrado)) / 100
    implicitHeight: cabeca.height + 6 + 18

    // ---- pedidos
    property int enviado: -1
    function mexer(v) {
        v = Math.max(0, Math.round(v))
        if (v === mostrado) return
        assentar.stop()
        ensaio = v
        if (!ritmo.running) enviar()
    }
    function enviar() {
        if (ensaio < 0 || ensaio === enviado) return
        enviado = ensaio
        ritmo.restart()
        pedido(ensaio)
    }
    function terminar() {
        if (ensaio < 0) return
        enviar()
        if (valor === ensaio) assentado()
        else assentar.restart()
    }
    function assentado() {
        assentar.stop()
        ensaio = -1
        enviado = -1
    }
    Timer { id: ritmo; interval: 40; onTriggered: raiz.enviar() }
    Timer { id: assentar; interval: 900; onTriggered: raiz.assentado() }
    onValorChanged: if (assentar.running && valor === ensaio) assentado()
    onVisibleChanged: if (!visible) assentado()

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
        onActiveFocusChanged: if (!activeFocus) { foiPeloMouse = false; raiz.terminar() }
        Accessible.role: Accessible.Slider
        Accessible.name: raiz.titulo
        Accessible.description: (raiz.mudo ? "Mudo, " : "") + raiz.mostrado + "%"
        Accessible.focusable: true
        readonly property int value: raiz.mostrado          // para o leitor de tela
        readonly property int minimumValue: 0
        readonly property int maximumValue: 100
        // a seta parte do valor real: em 125%, aumentar não faz nada e diminuir vai a 120%
        Keys.onPressed: (e) => {
            const passo = { [Qt.Key_Left]: -5, [Qt.Key_Down]: -5, [Qt.Key_Right]: 5, [Qt.Key_Up]: 5 }[e.key]
            if (passo !== undefined) {
                e.accepted = true
                pista.foiPeloMouse = false
                raiz.mexer(passo > 0 ? Math.max(raiz.mostrado, Math.min(100, raiz.mostrado + passo)) : raiz.mostrado + passo)
                if (raiz.ensaio >= 0) assentar.restart()
            }
        }
        Keys.onReleased: (e) => {
            if (!e.isAutoRepeat && [Qt.Key_Left, Qt.Key_Down, Qt.Key_Right, Qt.Key_Up].indexOf(e.key) >= 0) {
                e.accepted = true
                raiz.terminar()
            }
        }
        Rectangle {
            id: trilho
            anchors.verticalCenter: parent.verticalCenter
            width: parent.width; height: 6; radius: 3
            color: raiz.cores.trilhoBarra
        }
        Rectangle {
            anchors.verticalCenter: parent.verticalCenter
            width: botao.x + 8; height: 6; radius: 3
            color: raiz.cores.destaqueBarra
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
            id: toque
            anchors.fill: parent
            anchors.topMargin: -4
            anchors.bottomMargin: -4
            preventStealing: true
            property real folga: 0       // distância do dedo ao centro do cursor, quando pegou nele
            property real inicio: 0
            property bool andou: false
            function valorEm(x) { return Math.max(0, Math.min(100, 100 * (x - folga - 8) / (pista.width - 16))) }
            onPressed: (m) => {
                pista.foiPeloMouse = true
                pista.forceActiveFocus(Qt.MouseFocusReason)
                const d = m.x - (botao.x + 8)
                const pegou = Math.abs(d) <= 9
                folga = pegou ? d : 0
                inicio = m.x
                andou = !pegou
                if (!pegou) raiz.mexer(valorEm(m.x))
            }
            onPositionChanged: (m) => {
                if (!andou && Math.abs(m.x - inicio) < 2) return
                andou = true
                raiz.mexer(valorEm(m.x))
            }
            onReleased: raiz.terminar()
            onCanceled: raiz.terminar()
        }
    }
}
