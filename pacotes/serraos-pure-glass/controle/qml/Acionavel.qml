// SerraOS — Central de Controle (0.7): base dos itens acionáveis. Um acionamento por gesto: a repetição de uma tecla
// segurada é ignorada. O anel de foco só aparece quando a navegação é pelo teclado.
import QtQuick
import org.serraos.painel

Item {
    id: raiz
    property Cores cores
    property string nome
    property string descricao
    property real raio: 14
    property bool ligado: true          // falso: visível, mas sem ação
    property int papel: Accessible.Button
    readonly property bool sobre: ligado && toque.containsMouse
    readonly property bool focoVisivel: activeFocus && !foiPeloMouse
    signal acionado(bool peloTeclado)

    activeFocusOnTab: ligado || activeFocus  // desligar com o foco nele não o tira da ordem de repente
    Accessible.role: papel
    Accessible.name: nome
    Accessible.description: descricao
    Accessible.focusable: ligado
    Accessible.onPressAction: if (ligado) raiz.acionado(true)

    Keys.onPressed: (e) => {
        if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
            e.accepted = true
            if (!e.isAutoRepeat && raiz.ligado) {
                raiz.acionado(true)
            }
        }
    }
    property bool foiPeloMouse: false
    onActiveFocusChanged: if (!activeFocus) foiPeloMouse = false
    MouseArea {
        id: toque
        anchors.fill: parent
        hoverEnabled: true
        enabled: raiz.ligado
        onPressed: {
            raiz.foiPeloMouse = true
            raiz.forceActiveFocus(Qt.MouseFocusReason)
        }
        onClicked: raiz.acionado(false)
    }
    Rectangle {
        z: 5
        anchors.fill: parent
        anchors.margins: -3
        radius: raiz.raio + 3
        color: "transparent"
        border.width: 2
        border.color: raiz.cores ? raiz.cores.destaque : "white"
        visible: raiz.focoVisivel
    }
}
