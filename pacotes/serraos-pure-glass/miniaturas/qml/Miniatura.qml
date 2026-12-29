// SerraOS — miniaturas da Dock: uma janela no seletor (ícone, título, fechar e imagem). Medidas do estudo r12.
import QtQuick
import QtQuick.Shapes
import org.kde.kirigami as Kirigami
import org.serraos.painel

Item {
    id: item
    property Cores cores
    property real escala: 1
    property string completo                 // o título como o aplicativo o deu
    property string aplicativo
    property var icone
    property string janela                   // identificador da janela no KWin; nunca o título
    property bool pronta: true               // a janela já foi desenhada ao menos uma vez
    property bool minimizada: false
    property bool escolhida: false           // pelo teclado
    property var midia: null
    property string parteEscolhida: ""
    property real altura: 162 * escala
    property bool larga: false               // a forma com controles (302 × 249): imagem maior, a mesma para o grupo todo
    readonly property real imagemL: (larga ? 272 : 195) * escala
    readonly property real imagemA: (larga ? 153 : 115) * escala
    // o que esta janela pode comandar com certeza (nada, se houver dúvida)
    readonly property var vinculo: midia ? midia.doProcesso(midia.pidDe(janela)) : null
    readonly property var partes: comandos.item ? comandos.item.partes.concat(volumeAberto ? ["vol", "mudo"] : []) : []
    // o volume: a coluna é do Seletor, uma por vez; o som é só o desta janela
    property bool volumeAberto: false
    readonly property var comando: comandos.item
    readonly property bool comSom: comandos.item !== null && comandos.item.comSom
    function noSom(x, y) { return comandos.item !== null && comandos.item.noSom(comandos.item.mapFromItem(item, x, y).x, comandos.item.mapFromItem(item, x, y).y) }
    signal volumePedido()
    signal rodada(real angulo)
    function acionar(p) { return comandos.item ? comandos.item.acionar(p) : false }
    function ajustar(d) { return comandos.item ? comandos.item.ajustar(d) : false }
    signal ativada()
    signal fechada()
    signal menuPedido()
    signal apontada(bool sim)                // o ponteiro entrou ou saiu da imagem: só ela mostra a janela na tela
    signal moveu(point onde)                 // o ponteiro andou sobre a imagem

    // como o Plasma: sem o " — Aplicativo" do fim, que o ícone já diz
    readonly property string titulo: {
        const m = completo.match(/^(.*\S)\s+[—–-]\s+([^—–]+?)(\s*<\d+>)?$/)
        return m && (m[2] === aplicativo || m[2].endsWith(" " + aplicativo)) ? m[1] + (m[3] || "") : completo || aplicativo
    }
    readonly property bool sobre: ponteiro.hovered

    implicitWidth: imagemL + 18 * escala
    implicitHeight: altura
    Accessible.role: Accessible.Button
    Accessible.name: completo + (minimizada ? ", minimizada" : "")
    Accessible.onPressAction: item.ativada()

    HoverHandler { id: ponteiro }
    Rectangle {
        anchors.fill: parent
        radius: 13 * item.escala
        color: item.sobre || item.escolhida ? item.cores.sobre : "transparent"
        border.width: item.escolhida ? 2 : 0
        border.color: item.cores.destaque
    }
    MouseArea {
        id: area
        width: parent.width
        height: (10 + 17 + 11 + (item.larga ? 6 : 9)) * item.escala + item.imagemA      // a janela; embaixo ficam os controles, que não a ativam
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.MiddleButton | Qt.RightButton
        onClicked: (e) => {
            if (e.button === Qt.LeftButton) item.ativada()
            else if (e.button === Qt.MiddleButton) item.fechada()
            else item.menuPedido()
        }
    }
    Kirigami.Icon {
        id: simbolo
        x: 9 * item.escala
        y: 10 * item.escala
        width: 17 * item.escala
        height: width
        roundToIconSize: false
        source: item.icone
    }
    Text {
        anchors.left: simbolo.right
        anchors.leftMargin: 7 * item.escala
        anchors.right: fechar.left
        anchors.rightMargin: 4 * item.escala
        anchors.verticalCenter: simbolo.verticalCenter
        text: item.titulo
        textFormat: Text.PlainText
        elide: Text.ElideMiddle                  // o começo e o fim: títulos parecidos costumam mudar no fim
        color: item.cores.texto
        font.pixelSize: Math.round(12.5 * item.escala)
        font.weight: 600
    }
    MouseArea {
        id: fechar
        anchors.right: parent.right
        anchors.rightMargin: 5 * item.escala
        anchors.verticalCenter: simbolo.verticalCenter
        width: 24 * item.escala
        height: width
        opacity: item.volumeAberto && !item.larga ? 0 : 1      // na forma estreita a coluna do volume passa por cima dele
        hoverEnabled: true
        onClicked: item.fechada()
        Accessible.role: Accessible.Button
        Accessible.name: "Fechar " + item.completo
        Accessible.onPressAction: item.fechada()
        Rectangle {
            anchors.fill: parent
            radius: 7 * item.escala
            color: item.cores.linha
            visible: fechar.containsMouse
        }
        Shape {
            anchors.centerIn: parent
            width: 9
            height: 9
            scale: item.escala
            opacity: fechar.containsMouse ? 1 : item.sobre || item.escolhida ? 0.85 : 0.55
            preferredRendererType: Shape.CurveRenderer
            ShapePath {
                strokeColor: item.cores.texto
                strokeWidth: 1.5
                fillColor: "transparent"
                capStyle: ShapePath.RoundCap
                PathSvg { path: "M0.75 0.75 L8.25 8.25 M8.25 0.75 L0.75 8.25" }
            }
        }
    }
    Rectangle {
        id: quadro
        x: 9 * item.escala
        y: 38 * item.escala
        width: item.imagemL
        height: item.imagemA
        radius: 7 * item.escala
        color: item.cores.escuro ? Qt.rgba(14 / 255, 23 / 255, 31 / 255, 0.47) : Qt.rgba(23 / 255, 41 / 255, 60 / 255, 0.10)
        HoverHandler {
            id: naImagem
            onHoveredChanged: item.apontada(hovered)
            onPointChanged: if (hovered) item.moveu(point.scenePosition)
        }
        // sem imagem (o KWin não a entregou, ou ela é protegida): o ícone, e tudo o mais continua funcionando
        Kirigami.Icon {
            anchors.centerIn: parent
            width: 48 * item.escala
            height: width
            source: item.icone
            visible: !imagem.item || !imagem.item.ready
            opacity: 0.8
        }
        Loader {
            id: imagem
            anchors.fill: parent
            active: item.pronta && item.janela !== ""
            asynchronous: true
            source: "Imagem.qml"
            Binding { target: imagem.item; property: "janela"; value: item.janela; when: imagem.item !== null }
        }
    }
    Loader {
        id: comandos
        active: item.vinculo !== null && (item.vinculo.sessao !== null || item.vinculo.fluxos.length > 0)
        y: area.height
        width: item.width
        source: "Comandos.qml"
        Binding { target: comandos.item; property: "cores"; value: item.cores; when: comandos.item !== null }
        Binding { target: comandos.item; property: "escala"; value: item.escala; when: comandos.item !== null }
        Binding { target: comandos.item; property: "volumeAberto"; value: item.volumeAberto; when: comandos.item !== null }
        Connections {
            target: comandos.item
            function onVolumePedido() { item.volumePedido() }
            function onRodada(angulo) { item.rodada(angulo) }
        }
        Binding { target: comandos.item; property: "nome"; value: item.completo; when: comandos.item !== null }
        Binding { target: comandos.item; property: "sessao"; value: item.vinculo ? item.vinculo.sessao : null; when: comandos.item !== null }
        Binding { target: comandos.item; property: "fluxos"; value: item.vinculo ? item.vinculo.fluxos : []; when: comandos.item !== null }
        Binding { target: comandos.item; property: "cheio"; value: item.midia ? item.midia.volumeCheio : 65536; when: comandos.item !== null }
        Binding { target: comandos.item; property: "escolhida"; value: item.parteEscolhida; when: comandos.item !== null }
    }
}
