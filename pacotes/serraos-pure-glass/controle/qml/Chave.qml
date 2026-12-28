// SerraOS — Central de Controle (0.7): linha com chave (Não perturbe, rádio Bluetooth). Mostra o estado real; quem usa
// decide o que o acionamento pede. Se o estado completo não couber numa linha, mostra o curto.
import QtQuick
Acionavel {
    id: raiz
    property string glifo
    property string titulo
    property string estado              // o texto curto, que sempre cabe
    property string estadoCompleto: estado
    readonly property bool cortado: estadoCompleto !== estado && medida.advanceWidth > textos.width
    property bool marcado: false
    property bool compacta: false       // ao lado da rede, sem o símbolo
    property real escala: 1
    nome: titulo
    descricao: estadoCompleto
    papel: Accessible.CheckBox
    Accessible.checkable: true
    Accessible.checked: marcado
    opacity: ligado ? 1 : 0.68
    implicitHeight: compacta ? Math.max(70, textos.implicitHeight + 24) : Math.max(52, textos.implicitHeight + 18)

    TextMetrics { id: medida; text: raiz.estadoCompleto; font.family: textoEstado.font.family; font.pixelSize: textoEstado.font.pixelSize }
    Cartao { anchors.fill: parent; cores: raiz.cores; aceso: raiz.sobre }
    Rectangle {
        anchors.centerIn: simbolo
        width: 30; height: 30; radius: 15
        color: raiz.cores.calco
        visible: simbolo.visible && raiz.marcado
    }
    Glifo7 {
        id: simbolo
        x: 14
        visible: !raiz.compacta
        anchors.verticalCenter: parent.verticalCenter
        nome: raiz.glifo
        tamanho: 20
        cor: raiz.marcado ? raiz.cores.destaqueTexto : raiz.cores.texto
    }
    Column {
        id: textos
        x: raiz.compacta ? 10 : 45
        width: trilho.x - x - 8
        anchors.verticalCenter: parent.verticalCenter
        spacing: 3
        Text {
            width: parent.width
            text: raiz.titulo
            textFormat: Text.PlainText
            wrapMode: Text.WordWrap
            color: raiz.cores.texto
            font.pixelSize: 13 * raiz.escala; font.weight: 580
        }
        Text {
            id: textoEstado
            width: parent.width
            visible: text !== ""
            text: raiz.cortado ? raiz.estado : raiz.estadoCompleto
            textFormat: Text.PlainText
            wrapMode: Text.WordWrap
            color: raiz.cores.apoio
            font.pixelSize: 12 * raiz.escala
        }
    }
    Rectangle {
        id: trilho
        x: parent.width - width - (raiz.compacta ? 10 : 14)
        anchors.verticalCenter: parent.verticalCenter
        width: 35; height: 21; radius: 10.5
        color: raiz.marcado ? raiz.cores.destaque : raiz.cores.trilho
        Rectangle {
            x: raiz.marcado ? parent.width - width - 3 : 3
            y: 3
            width: 15; height: 15; radius: 7.5
            color: raiz.marcado ? raiz.cores.solido : raiz.cores.simbolo
        }
    }
}
