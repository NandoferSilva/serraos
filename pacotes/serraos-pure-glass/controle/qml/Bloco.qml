// SerraOS — Central de Controle (0.7): bloco de estado com disco (rede, Bluetooth). O clique abre os detalhes.
import QtQuick
Acionavel {
    id: raiz
    property string glifo
    property string titulo
    property string estado
    property bool ativo: false
    property real escala: 1
    nome: titulo
    descricao: estado
    implicitHeight: Math.max(70, textos.implicitHeight + 24)

    Cartao { anchors.fill: parent; cores: raiz.cores; aceso: raiz.sobre }
    Rectangle {
        id: disco
        x: 10
        anchors.verticalCenter: parent.verticalCenter
        width: 34; height: 34; radius: 17
        color: raiz.ativo ? raiz.cores.discoAtivo : raiz.cores.trilho
        Glifo7 { anchors.centerIn: parent; nome: raiz.glifo; cor: raiz.ativo ? raiz.cores.simboloAtivo : raiz.cores.simbolo }
    }
    Column {
        id: textos
        x: 53
        width: parent.width - 63
        anchors.verticalCenter: parent.verticalCenter
        spacing: 3
        Text {
            width: parent.width
            text: raiz.titulo
            textFormat: Text.PlainText
            elide: Text.ElideRight
            color: raiz.cores.texto
            font.pixelSize: 13 * raiz.escala; font.weight: 580
        }
        Text {
            width: parent.width
            visible: text !== ""
            text: raiz.estado
            textFormat: Text.PlainText
            elide: Text.ElideRight
            color: raiz.cores.apoio
            font.pixelSize: 12 * raiz.escala
        }
    }
}
