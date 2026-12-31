// SerraOS — controles: um item do histórico da área de transferência. O item nativo continua dono do conteúdo, do clique, do arrasto, das ações e do
// teclado; aqui entram o símbolo do tipo, o traço que o separa do anterior e as três marcas: o que está copiado agora, o ponteiro e o teclado.
import QtQuick
import QtQuick.Window
import QtQuick.Templates as T

Traje {
    id: raiz
    anchors.fill: parent
    z: -1
    readonly property Item lista: alvo ? alvo.ListView.view : null
    readonly property var menu: lista ? lista.clipboardMenu : null
    readonly property Item rotulo: alvo && alvo.mainItem ? alvo.mainItem.parent : null
    readonly property Item escrita: alvo && alvo.mainItem && ("maximumLineCount" in alvo.mainItem) ? alvo.mainItem : null
    readonly property Item busca: menu && menu.header ? roupa.achar(menu.header, (x) => x instanceof T.TextField, 6) : null
    readonly property real recuo: Math.round(38 * escala)
    Encobre { de: raiz; target: raiz.alvo ? raiz.alvo.background : null }
    Troca { de: raiz; target: raiz.rotulo ? raiz.rotulo.anchors : null; property: "leftMargin"; value: raiz.recuo }
    Troca { de: raiz; target: raiz.escrita; property: "maximumLineCount"; value: 2 }

    // o que está copiado agora é o texto que o próprio histórico publica; com um segredo copiado, não é nenhum destes
    readonly property bool copiado: menu !== null && alvo.model && alvo.model.display === menu.model.currentText && !(menu.model.sourceModel && menu.model.sourceModel.hasPassword)
    readonly property bool escolhido: alvo.ListView.isCurrentItem
    readonly property Item foco: raiz.Window.activeFocusItem
    readonly property bool teclado: escolhido && menu !== null && menu.keyboardActivated && lista.activeFocus && !((foco instanceof T.AbstractButton) && foco !== alvo)      // com o foco numa ação, o anel é o dela
    readonly property bool peloEnter: escolhido && busca !== null && busca.activeFocus && busca.text !== ""                              // o que o Enter da busca copia
    Rectangle {
        anchors.fill: parent
        anchors.leftMargin: 4; anchors.rightMargin: 4; anchors.topMargin: 3; anchors.bottomMargin: 2
        radius: 10
        color: raiz.alvo.down ? raiz.cores.trilho : raiz.cores.sobre
        visible: raiz.alvo.hovered || raiz.teclado || raiz.peloEnter || (raiz.escolhido && raiz.lista.activeFocus && raiz.menu.keyboardActivated)
        Anel { cores: raiz.cores; anchors.fill: parent; radius: 10; visible: raiz.teclado }
    }
    Rectangle { x: raiz.recuo; width: parent.width - raiz.recuo - 12; height: 1; color: raiz.cores.linha; visible: raiz.alvo.index > 0 }
    Rectangle {
        visible: raiz.copiado
        x: 5; width: 3; height: Math.min(parent.height - 16, Math.round(20 * raiz.escala)); radius: 1.5
        anchors.verticalCenter: parent.verticalCenter
        color: raiz.cores.destaqueSinal
    }
    readonly property var tracos: ({
        2: '<path d="M4 5h12M4 10h12M4 15h7"/>',
        4: '<rect x="2.6" y="3.6" width="14.8" height="12.8" rx="2.4"/><circle cx="7" cy="8" r="1.4"/><path d="m3.4 14.6 4-3.6 2.6 2.2 3.2-3.4 3.8 3.8"/>',
        8: '<path d="M11.4 2.4H6Q4 2.4 4 4.4v11.2q0 2 2 2h8q2 0 2-2V7Zm0 0V7H16"/>'
    })
    Image {
        readonly property real lado: Math.round(18 * raiz.escala)
        x: Math.round(13 * raiz.escala)
        anchors.verticalCenter: parent.verticalCenter
        width: lado; height: lado
        visible: source != ""
        source: raiz.tracos[raiz.alvo.type] ? "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20' fill='none' stroke='" + raiz.hex(raiz.cores.apoioLido) + "' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>" + raiz.tracos[raiz.alvo.type].replace(/"/g, "'") + "</svg>" : ""
        sourceSize: Qt.size(Math.ceil(lado * Screen.devicePixelRatio), Math.ceil(lado * Screen.devicePixelRatio))
    }
}
