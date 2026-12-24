// SerraOS — prova 0.7: linha com chave (Não perturbe, rádio Bluetooth). Mostra o estado real; nesta
// etapa o acionamento não muda nada.
import QtQuick
Acionavel {
    id: raiz
    property string glifo
    property string titulo
    property string estado
    property bool marcado: false
    property bool compacta: false       // ao lado da rede, sem o símbolo
    property real escala: 1
    nome: titulo
    descricao: estado
    papel: Accessible.CheckBox
    Accessible.checkable: true
    Accessible.checked: marcado
    opacity: ligado ? 1 : 0.68
    implicitHeight: compacta ? Math.max(70, textos.implicitHeight + 24) : Math.max(52, textos.implicitHeight + 18)

    Cartao { anchors.fill: parent; cores: raiz.cores; aceso: raiz.sobre }
    Glifo7 {
        id: simbolo
        x: 14
        visible: !raiz.compacta
        anchors.verticalCenter: parent.verticalCenter
        nome: raiz.glifo
        tamanho: 20
        cor: raiz.marcado ? raiz.cores.destaque : raiz.cores.texto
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
            width: parent.width
            visible: text !== ""
            text: raiz.estado
            maximumLineCount: 2
            elide: Text.ElideRight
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
