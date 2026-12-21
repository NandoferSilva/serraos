// SerraOS — Central de Aplicativos (Pure Glass 0.5.1)
// Duas superfícies do Wayland (layer shell), configuradas no C++:
//  - escudo: tela inteira e transparente; existe só com a central aberta e fecha ao clique
//  - janela: a área útil (entre a barra e a dock), com a central no centro
// Tamanhos, cores e durações vêm de Tokens.qml.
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

        Tokens {
            id: t
            larguraUtil: janela.width
            alturaUtil: janela.height
            desfoque: Central.desfoque
            transparencia: Central.transparencia
            material: Central.material
            apoioLigado: Central.apoioLigado
            semTexto: Central.semTexto
            pontosTexto: Kirigami.Theme.defaultFont.pointSize
            escuro: {
                const c = Kirigami.Theme.backgroundColor
                return (0.299 * c.r + 0.587 * c.g + 0.114 * c.b) < 0.5
            }
        }

        function encaminharTexto(e) {
            const s = e.text
            if (s.length === 1 && s.charCodeAt(0) > 32
                    && !(e.modifiers & (Qt.ControlModifier | Qt.AltModifier | Qt.MetaModifier))) {
                campo.forceActiveFocus()
                campo.insert(campo.cursorPosition, s)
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

        // clique fora da central (dentro da área útil) fecha
        MouseArea {
            anchors.fill: parent
            acceptedButtons: Qt.AllButtons
            onClicked: Central.Fechar()
        }

        RectangularShadow {
            anchors.fill: cartao
            radius: cartao.radius
            blur: t.sombraDesfoque
            offset.y: t.sombraDeslocamento
            color: t.sombra
            opacity: cartao.opacity
        }

        Rectangle {
            id: cartao
            anchors.centerIn: parent
            width: t.largura
            height: t.altura
            radius: t.raio
            color: t.fundo
            border.width: 1
            border.color: t.borda

            onXChanged: janela.atualizarCartao()
            onYChanged: janela.atualizarCartao()
            onWidthChanged: janela.atualizarCartao()
            onHeightChanged: janela.atualizarCartao()

            NumberAnimation on opacity {
                id: surgir
                from: 0; to: 1
                duration: t.duracaoAbertura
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

            Column {
                anchors.fill: parent
                anchors.margins: t.margem

                // ---- busca (pílula)
                QQC2.TextField {
                    id: campo
                    anchors.horizontalCenter: parent.horizontalCenter
                    width: Math.min(parent.width, t.buscaLargura)
                    height: t.buscaAltura
                    font.pixelSize: t.buscaFonte
                    color: t.texto
                    placeholderText: "Buscar aplicativos"
                    placeholderTextColor: t.dica
                    selectionColor: t.destaque
                    selectedTextColor: t.escuro ? "#0B1A1F" : "#FFFFFF"
                    leftPadding: t.buscaRecuo + t.buscaIcone + t.buscaIconeEspaco
                    rightPadding: t.buscaRecuo
                    verticalAlignment: TextInput.AlignVCenter
                    activeFocusOnTab: true
                    Accessible.name: "Buscar aplicativos"
                    onTextChanged: Apps.busca = text
                    Keys.onPressed: (e) => raiz.navegar(e)
                    background: Rectangle {
                        radius: t.buscaRaio
                        color: t.buscaFundo
                    }

                    Kirigami.Icon {
                        source: "search"
                        width: t.buscaIcone
                        height: width
                        color: t.lupa
                        isMask: true
                        anchors.left: parent.left
                        anchors.leftMargin: t.buscaRecuo
                        anchors.verticalCenter: parent.verticalCenter
                    }
                }

                Item { width: 1; height: t.espacoBuscaFiltros }

                // ---- filtros: o ativo é a única pílula preenchida (grafite no claro, clara no
                // escuro); o foco do teclado é um anel à parte; uma faixa difusa só sob a fileira
                Item {
                    anchors.horizontalCenter: parent.horizontalCenter
                    width: filtros.width
                    height: t.filtroAltura

                    Apoio {
                        x: -t.apoioRecuo * 2
                        y: -t.apoioRecuo
                        width: filtros.width + t.apoioRecuo * 4
                        height: t.filtroAltura + t.apoioRecuo * 2
                        intensidade: t.apoioFiltros
                        difusao: t.apoioDesfoque
                        escuro: t.escuro
                    }

                    Row {
                        id: filtros
                        height: t.filtroAltura
                        spacing: t.filtroEspaco

                        Repeater {
                            id: pilulas
                            model: Apps.filtros
                            delegate: Item {
                                id: pilula
                                required property int index
                                required property string modelData
                                readonly property bool ativo: Apps.filtro === index
                                width: rotulo.implicitWidth + 2 * t.filtroRecuo
                                height: t.filtroAltura
                                activeFocusOnTab: true
                                Accessible.role: Accessible.RadioButton
                                Accessible.name: "Filtro " + modelData
                                Accessible.checked: ativo

                                Rectangle {
                                    anchors.fill: parent
                                    radius: t.filtroRaio
                                    color: pilula.ativo ? t.filtroAtivoFundo : (sobre.hovered ? t.hover : "transparent")
                                }
                                Rectangle {   // foco do teclado (independente da seleção)
                                    anchors.fill: parent
                                    anchors.margins: -t.focoEspaco - t.focoBorda
                                    radius: t.filtroRaio + t.focoEspaco + t.focoBorda
                                    color: "transparent"
                                    border.width: t.focoBorda
                                    border.color: t.destaque
                                    visible: pilula.activeFocus
                                }
                                Text {
                                    id: rotulo
                                    anchors.centerIn: parent
                                    text: pilula.modelData
                                    font.family: Kirigami.Theme.defaultFont.family
                                    font.pixelSize: t.filtroFonte
                                    font.weight: pilula.ativo ? Font.DemiBold : Font.Normal
                                    color: pilula.ativo ? t.filtroAtivoTexto : t.filtroInativoTexto
                                }
                                HoverHandler { id: sobre }
                                TapHandler { onTapped: Apps.filtro = pilula.index }
                                Keys.onPressed: (e) => {
                                    if (e.key === Qt.Key_Left && index > 0) {
                                        pilulas.itemAt(index - 1).forceActiveFocus(); e.accepted = true
                                    } else if (e.key === Qt.Key_Right && index < pilulas.count - 1) {
                                        pilulas.itemAt(index + 1).forceActiveFocus(); e.accepted = true
                                    } else if (e.key === Qt.Key_Return || e.key === Qt.Key_Enter || e.key === Qt.Key_Space) {
                                        Apps.filtro = index; e.accepted = true
                                    } else {
                                        janela.encaminharTexto(e)
                                    }
                                }
                            }
                        }
                    }
                }

                Item { width: 1; height: t.espacoFiltrosGrade }

                // ---- grade (tamanho fixo: não muda com a busca nem com a página)
                Item {
                    id: grade
                    width: t.gradeLargura
                    height: t.gradeAltura
                    activeFocusOnTab: true
                    Accessible.name: "Aplicativos"
                    Keys.onPressed: (e) => {
                        if (!raiz.navegar(e)) janela.encaminharTexto(e)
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

                        delegate: Item {
                            id: folha
                            required property int index
                            readonly property int base: index * raiz.porPagina
                            readonly property int quantos: Math.max(0, Math.min(raiz.porPagina, Apps.quantidade - base))
                            width: folhas.width
                            height: folhas.height

                            // uma faixa difusa sob os nomes de cada linha (cobre as duas linhas do
                            // nome, com largura fixa da linha: não desenha o comprimento de cada nome)
                            Repeater {
                                model: Math.ceil(folha.quantos / raiz.colunas)
                                delegate: Apoio {
                                    required property int index
                                    readonly property int itens: Math.min(raiz.colunas, folha.quantos - index * raiz.colunas)
                                    x: t.apoioRecuo * 2
                                    y: index * t.celulaAltura + t.nomeTopo - t.apoioRecuo
                                    width: itens * t.celulaLargura - t.apoioRecuo * 4
                                    height: t.nomeAltura + t.apoioRecuo * 2
                                    intensidade: t.apoioNomes
                                    difusao: t.apoioDesfoque
                                    escuro: t.escuro
                                }
                            }

                            Grid {
                                anchors.fill: parent
                                columns: raiz.colunas
                                Repeater {
                                    model: folha.quantos
                                    delegate: Icone {
                                        required property int index
                                        tokens: t
                                        indice: folha.base + index
                                        width: t.celulaLargura
                                        height: t.celulaAltura
                                        selecionado: raiz.selecionado === indice
                                        focoNaGrade: grade.activeFocus
                                        onEscolhido: {
                                            raiz.selecionado = indice
                                            Apps.abrir(indice)
                                        }
                                    }
                                }
                            }
                        }
                    }

                    Connections {
                        target: raiz
                        function onPaginaChanged() { folhas.currentIndex = raiz.pagina }
                    }

                    Apoio {
                        visible: Apps.quantidade === 0 && intensidade > 0
                        anchors.centerIn: vazio
                        width: t.gradeLargura * 0.75
                        height: vazio.paintedHeight + t.apoioRecuo * 3
                        intensidade: t.apoioNomes
                        difusao: t.apoioDesfoque
                        escuro: t.escuro
                    }
                    Text {
                        id: vazio
                        anchors.centerIn: parent
                        width: parent.width * 0.7
                        horizontalAlignment: Text.AlignHCenter
                        wrapMode: Text.Wrap
                        visible: Apps.quantidade === 0
                        font.family: Kirigami.Theme.defaultFont.family
                        font.pixelSize: t.nomeFonte
                        color: t.texto
                        text: Apps.busca.trim() !== ""
                              ? "Nenhum aplicativo encontrado para “" + Apps.busca.trim() + "”."
                              : "Nenhum aplicativo nesta categoria."
                    }
                }

                Item { width: 1; height: t.espacoGradePaginas }

                // ---- paginação discreta (a página atual é mais larga: indicação além da cor)
                Item {
                    anchors.horizontalCenter: parent.horizontalCenter
                    width: pontos.width
                    height: t.ponto
                    opacity: raiz.paginas > 1 ? 1 : 0
                    Apoio {
                        anchors.centerIn: parent
                        width: pontos.width + 6 * t.apoioRecuo
                        height: t.ponto + 3 * t.apoioRecuo
                        intensidade: t.apoioPaginas
                        escuro: t.escuro
                        difusao: t.apoioDesfoque
                    }
                    Row {
                        id: pontos
                        spacing: t.pontoEspaco
                        Repeater {
                            model: raiz.paginas
                            delegate: Rectangle {
                                required property int index
                                readonly property bool atual: index === raiz.pagina
                                width: atual ? t.ponto * 2.5 : t.ponto
                                height: t.ponto
                                radius: height / 2
                                color: atual ? t.paginaAtual : t.paginaOutra
                                Accessible.role: Accessible.PageTab
                                Accessible.name: "Página " + (index + 1)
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
}
