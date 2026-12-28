// SerraOS — bandeja do topo (0.7.6): a linha do tempo. Mostra a posição do tocador; durante o gesto manda o valor sob o ponteiro, e o
// pedido sai uma vez, pouco depois do último movimento (como no painel nativo).
import QtQuick
import org.serraos.painel

Item {
    id: regua
    property Cores cores
    property real escala: 1
    property double duracao: 0
    property double posicao: 0
    property bool pode: true
    property bool arrastando: toque.pressed
    property double alvo: 0
    readonly property double mostrado: arrastando ? alvo : posicao
    readonly property real fracao: duracao > 0 ? Math.max(0, Math.min(1, mostrado / duracao)) : 0
    signal pedido(double novo)
    function texto(us) {
        const s = Math.max(0, Math.floor(us / 1e6)), h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, r = ("0" + s % 60).slice(-2)
        return duracao >= 3600e6 ? h + ":" + ("0" + m).slice(-2) + ":" + r : m + ":" + r
    }
    implicitHeight: 22 * escala
    activeFocusOnTab: pode
    property bool foiPeloMouse: false
    onActiveFocusChanged: if (!activeFocus) foiPeloMouse = false
    Accessible.role: Accessible.Slider
    Accessible.name: "Posição da reprodução"
    Accessible.description: texto(mostrado) + " de " + texto(duracao)
    Accessible.focusable: pode
    readonly property int value: Math.round(100 * fracao)
    readonly property int minimumValue: 0
    readonly property int maximumValue: 100
    Keys.onPressed: (e) => {
        const passo = { [Qt.Key_Left]: -5e6, [Qt.Key_Right]: 5e6 }[e.key]
        if (passo === undefined || !pode) return
        e.accepted = true
        foiPeloMouse = false
        pedido(Math.max(0, Math.min(duracao, posicao + passo)))
    }
    Rectangle { anchors.verticalCenter: parent.verticalCenter; width: parent.width; height: 4; radius: 2; color: regua.cores.trilhoBarra }
    Rectangle { anchors.verticalCenter: parent.verticalCenter; width: bola.x + bola.width / 2; height: 4; radius: 2; color: regua.cores.destaqueBarra }
    Rectangle {
        id: bola
        visible: regua.pode
        width: 13; height: 13; radius: 6.5
        x: regua.fracao * (regua.width - width)
        anchors.verticalCenter: parent.verticalCenter
        color: regua.cores.escuro ? "#F7FBFF" : "#263543"
    }
    Rectangle {
        anchors.fill: parent; anchors.margins: -3
        radius: 9; color: "transparent"
        border.width: 2; border.color: regua.cores.destaque
        visible: regua.activeFocus && !regua.foiPeloMouse
    }
    MouseArea {
        id: toque
        anchors.fill: parent
        enabled: regua.pode
        hoverEnabled: true
        preventStealing: true
        function em(x) { return regua.duracao * Math.max(0, Math.min(1, (x - 6.5) / (regua.width - 13))) }
        onPressed: (m) => { regua.foiPeloMouse = true; regua.forceActiveFocus(Qt.MouseFocusReason); regua.alvo = em(m.x) }
        onPositionChanged: (m) => { if (pressed) regua.alvo = em(m.x) }
        onReleased: regua.pedido(regua.alvo)
    }
    Rectangle {                        // o tempo sob o ponteiro
        visible: toque.containsMouse || toque.pressed
        readonly property double t: toque.pressed ? regua.alvo : toque.em(toque.mouseX)
        x: Math.max(0, Math.min(regua.width - width, 6.5 + t / Math.max(1, regua.duracao) * (regua.width - 13) - width / 2))
        y: -height - 1
        width: rotulo.implicitWidth + 14 * regua.escala
        height: rotulo.implicitHeight + 6 * regua.escala
        radius: 7
        color: regua.cores.solido
        border.width: 1
        border.color: regua.cores.moldura
        Text { id: rotulo; anchors.centerIn: parent; text: regua.texto(parent.t); color: regua.cores.texto; font.pixelSize: 11.5 * regua.escala; font.features: { "tnum": 1 } }
    }
}
