// SerraOS — Central de Aplicativos (protótipo Pure Glass 0.4)
// Duas superfícies do Wayland (layer shell), configuradas no C++:
//  - escudo: tela inteira e transparente; existe só com a central aberta e fecha ao clique
//  - janela: a área útil (entre a barra e a dock), com o cartão de vidro no centro
import QtQuick
import QtQuick.Window
import QtQuick.Layouts
import QtQuick.Effects
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami
import SerraOS.Dados

QtObject {
    id: raiz

    readonly property int colunas: 6
    readonly property int linhas: 3
    readonly property int porPagina: colunas * linhas
    property int selecionado: 0
    readonly property int paginas: Math.max(1, Math.ceil(Apps.quantidade / porPagina))
    readonly property int pagina: Math.floor(selecionado / porPagina)

    function abrirSelecionado() {
        if (Apps.quantidade > 0) {
            Apps.abrir(selecionado)
        }
    }

    // Setas, PageUp/PageDown e Enter: valem na busca, nos filtros e na grade
    function navegar(e) {
        const n = Apps.quantidade
        switch (e.key) {
        case Qt.Key_Right:
            if (n > 0) selecionado = Math.min(n - 1, selecionado + 1)
            break
        case Qt.Key_Left:
            if (n > 0) selecionado = Math.max(0, selecionado - 1)
            break
        case Qt.Key_Down:
            if (selecionado + colunas < n) selecionado += colunas
            else if (Math.floor((n - 1) / colunas) > Math.floor(selecionado / colunas)) selecionado = n - 1
            break
        case Qt.Key_Up:
            if (selecionado - colunas >= 0) selecionado -= colunas
            break
        case Qt.Key_PageDown:
            if (pagina < paginas - 1) selecionado = (pagina + 1) * porPagina
            break
        case Qt.Key_PageUp:
            if (pagina > 0) selecionado = (pagina - 1) * porPagina
            break
        case Qt.Key_Return:
        case Qt.Key_Enter:
            abrirSelecionado()
            break
        default:
            return false
        }
        e.accepted = true
        return true
    }

    property Connections aoMudarLista: Connections {
        target: Apps
        function onMudou() { raiz.selecionado = 0 }
    }

    property Window escudo: Window {
        title: "Central de Aplicativos (fundo)"
        color: "transparent"
        visible: false
        MouseArea {
            anchors.fill: parent
            acceptedButtons: Qt.AllButtons
            onClicked: Central.Fechar()
        }
    }

    property Window janela: Window {
        id: janela
        title: "Central de Aplicativos"
        color: "transparent"
        visible: false

        Kirigami.Theme.colorSet: Kirigami.Theme.Window
        Kirigami.Theme.inherit: false

        readonly property real u: Kirigami.Units.gridUnit
        readonly property real margem: u * 1.75
        // tamanho natural de cada ícone da grade; encolhe se a área útil for pequena
        readonly property real celulaL0: u * 7.5
        readonly property real celulaA0: u * 7
        readonly property real extraA: margem * 2 + campo.implicitHeight + filtros.implicitHeight + u * 4
        readonly property real escala: Math.min(1, (width * 0.92 - margem * 2) / (raiz.colunas * celulaL0),
                                                   (height * 0.9 - extraA) / (raiz.linhas * celulaA0))
        readonly property real celulaL: celulaL0 * escala
        readonly property real celulaA: celulaA0 * escala

        function cor(c, a) { return Qt.rgba(c.r, c.g, c.b, a) }
        function encaminharTexto(e) {
            const t = e.text
            if (t.length === 1 && t.charCodeAt(0) > 32
                    && !(e.modifiers & (Qt.ControlModifier | Qt.AltModifier | Qt.MetaModifier))) {
                campo.forceActiveFocus()
                campo.insert(campo.cursorPosition, t)
                e.accepted = true
            }
        }
        function atualizarCartao() {
            Central.definirCartao(cartao.x, cartao.y, cartao.width, cartao.height, cartao.radius)
        }

        Shortcut {
            sequences: [StandardKey.Cancel]
            onActivated: Central.Fechar()
        }

        Connections {
            target: Central
            function onAbrindo() {
                campo.text = ""
                Apps.filtro = 0
                raiz.selecionado = 0
                campo.forceActiveFocus()
                surgir.restart()
                Qt.callLater(janela.atualizarCartao)
            }
        }

        // clique fora do cartão (dentro da área útil) fecha
        MouseArea {
            anchors.fill: parent
            acceptedButtons: Qt.AllButtons
            onClicked: Central.Fechar()
        }

        RectangularShadow {
            anchors.fill: cartao
            radius: cartao.radius
            blur: janela.u * 2
            offset.y: janela.u * 0.4
            color: Qt.rgba(0, 0, 0, Central.desfoque ? 0.18 : 0.28)
            opacity: cartao.opacity
        }

        Rectangle {
            id: cartao
            anchors.centerIn: parent
            width: raiz.colunas * janela.celulaL + janela.margem * 2
            height: janela.extraA + raiz.linhas * janela.celulaA
            radius: janela.u * 1.25
            // vidro fosco quando o KWin oferece desfoque; opaco quando não
            color: Central.desfoque ? janela.cor(Kirigami.Theme.backgroundColor, 0.72) : Kirigami.Theme.backgroundColor
            border.width: 1
            border.color: janela.cor(Kirigami.Theme.textColor, 0.12)

            onXChanged: janela.atualizarCartao()
            onYChanged: janela.atualizarCartao()
            onWidthChanged: janela.atualizarCartao()
            onHeightChanged: janela.atualizarCartao()

            // abertura discreta; com "animações desligadas" no KDE a duração é zero
            NumberAnimation on opacity {
                id: surgir
                from: 0; to: 1
                duration: Kirigami.Units.shortDuration
                easing.type: Easing.OutCubic
            }

            MouseArea {
                anchors.fill: parent
                acceptedButtons: Qt.AllButtons
                onWheel: (w) => {
                    if (w.angleDelta.y < 0 || w.angleDelta.x < 0) {
                        if (raiz.pagina < raiz.paginas - 1) raiz.selecionado = (raiz.pagina + 1) * raiz.porPagina
                    } else if (raiz.pagina > 0) {
                        raiz.selecionado = (raiz.pagina - 1) * raiz.porPagina
                    }
                }
            }

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: janela.margem
                spacing: janela.u * 0.75

                QQC2.TextField {
                    id: campo
                    Layout.alignment: Qt.AlignHCenter
                    Layout.preferredWidth: Math.min(parent.width, janela.u * 28)
                    placeholderText: "Buscar aplicativos"
                    leftPadding: lupa.width + janela.u
                    activeFocusOnTab: true
                    Accessible.name: "Buscar aplicativos"
                    onTextChanged: Apps.busca = text
                    Keys.onPressed: (e) => raiz.navegar(e)

                    Kirigami.Icon {
                        id: lupa
                        source: "search"
                        width: Kirigami.Units.iconSizes.small
                        height: width
                        anchors.left: parent.left
                        anchors.leftMargin: janela.u * 0.5
                        anchors.verticalCenter: parent.verticalCenter
                        opacity: 0.6
                    }
                }

                RowLayout {
                    id: filtros
                    Layout.alignment: Qt.AlignHCenter
                    spacing: janela.u * 0.4

                    Repeater {
                        id: botoesFiltro
                        model: Apps.filtros
                        delegate: QQC2.Button {
                            required property int index
                            required property string modelData
                            text: modelData
                            checkable: true
                            checked: Apps.filtro === index
                            flat: !checked
                            activeFocusOnTab: true
                            Accessible.name: "Filtro " + modelData
                            onClicked: Apps.filtro = index
                            Keys.onPressed: (e) => {
                                if (e.key === Qt.Key_Left && index > 0) {
                                    botoesFiltro.itemAt(index - 1).forceActiveFocus(); e.accepted = true
                                } else if (e.key === Qt.Key_Right && index < botoesFiltro.count - 1) {
                                    botoesFiltro.itemAt(index + 1).forceActiveFocus(); e.accepted = true
                                } else if (e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                                    Apps.filtro = index; e.accepted = true
                                } else if (e.key !== Qt.Key_Space) {
                                    janela.encaminharTexto(e)
                                }
                            }
                        }
                    }
                }

                Item {
                    id: grade
                    Layout.alignment: Qt.AlignHCenter
                    Layout.preferredWidth: raiz.colunas * janela.celulaL
                    Layout.preferredHeight: raiz.linhas * janela.celulaA
                    activeFocusOnTab: true
                    Accessible.name: "Aplicativos"
                    Keys.onPressed: (e) => {
                        if (!raiz.navegar(e)) janela.encaminharTexto(e)
                    }

                    // contorno discreto quando a grade tem o foco do teclado (Tab)
                    Rectangle {
                        anchors.fill: parent
                        anchors.margins: -janela.u * 0.25
                        radius: janela.u * 0.75
                        color: "transparent"
                        border.width: grade.activeFocus ? 1 : 0
                        border.color: janela.cor(Kirigami.Theme.focusColor, 0.6)
                    }

                    ListView {
                        id: folhas
                        anchors.fill: parent
                        orientation: ListView.Horizontal
                        snapMode: ListView.SnapOneItem
                        highlightRangeMode: ListView.StrictlyEnforceRange
                        highlightMoveDuration: Kirigami.Units.longDuration
                        boundsBehavior: Flickable.StopAtBounds
                        clip: true
                        model: raiz.paginas
                        onCurrentIndexChanged: {
                            if (currentIndex >= 0 && currentIndex !== raiz.pagina) {
                                raiz.selecionado = currentIndex * raiz.porPagina
                            }
                        }
                        onCountChanged: Qt.callLater(() => folhas.currentIndex = raiz.pagina)

                        delegate: Grid {
                            id: folha
                            required property int index
                            readonly property int base: index * raiz.porPagina
                            width: folhas.width
                            height: folhas.height
                            columns: raiz.colunas
                            Repeater {
                                model: Math.max(0, Math.min(raiz.porPagina, Apps.quantidade - folha.base))
                                delegate: Icone {
                                    required property int index
                                    indice: folha.base + index
                                    width: janela.celulaL
                                    height: janela.celulaA
                                    u: janela.u
                                    selecionado: raiz.selecionado === indice
                                    onEscolhido: {
                                        raiz.selecionado = indice
                                        Apps.abrir(indice)
                                    }
                                }
                            }
                        }
                    }

                    Connections {
                        target: raiz
                        function onPaginaChanged() { folhas.currentIndex = raiz.pagina }
                    }

                    QQC2.Label {
                        anchors.centerIn: parent
                        width: parent.width * 0.8
                        horizontalAlignment: Text.AlignHCenter
                        wrapMode: Text.Wrap
                        visible: Apps.quantidade === 0
                        opacity: 0.75
                        text: Apps.busca.trim() !== ""
                              ? "Nenhum aplicativo encontrado para “" + Apps.busca.trim() + "”."
                              : "Nenhum aplicativo nesta categoria."
                    }
                }

                // páginas
                Row {
                    Layout.alignment: Qt.AlignHCenter
                    spacing: janela.u * 0.5
                    opacity: raiz.paginas > 1 ? 1 : 0
                    Repeater {
                        model: raiz.paginas
                        delegate: Rectangle {
                            required property int index
                            width: janela.u * 0.5
                            height: width
                            radius: width / 2
                            color: Kirigami.Theme.textColor
                            opacity: index === raiz.pagina ? 0.85 : 0.25
                            TapHandler {
                                onTapped: raiz.selecionado = index * raiz.porPagina
                            }
                        }
                    }
                }
            }
        }
    }
}
