// SerraOS — Central de Controle (0.7): linha das páginas de detalhe (ação de energia, aparelho, informação).
import QtQuick
Acionavel {
    id: raiz
    property string glifo
    property string titulo
    property string apoio                // embaixo do título
    property string valor                // à direita
    property bool destaqueNoValor: false
    property bool seta: false
    property real escala: 1
    property real minimo: 50
    nome: titulo
    descricao: apoio || valor
    opacity: ligado || papel === Accessible.StaticText ? 1 : 0.68
    implicitHeight: Math.max(minimo, textos.implicitHeight + 24)

    Cartao { anchors.fill: parent; cores: raiz.cores; aceso: raiz.sobre }
    Glifo7 {
        x: 14
        visible: raiz.glifo !== ""
        anchors.verticalCenter: parent.verticalCenter
        nome: raiz.glifo
        cor: raiz.cores.texto
    }
    Column {
        id: textos
        x: raiz.glifo !== "" ? 45 : 13
        width: direita.x - x - 8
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
            text: raiz.apoio
            textFormat: Text.PlainText
            wrapMode: Text.WordWrap
            color: raiz.cores.apoio
            font.pixelSize: 12 * raiz.escala
        }
    }
    Row {
        id: direita
        x: parent.width - width - 13
        anchors.verticalCenter: parent.verticalCenter
        Text {
            Rectangle {
                z: -1
                anchors.fill: parent
                anchors.margins: -5
                radius: 8
                color: raiz.cores.calco
                visible: raiz.destaqueNoValor
            }
            visible: text !== ""
            text: raiz.valor
            textFormat: Text.PlainText
            width: Math.min(implicitWidth, raiz.width * 0.55)
            elide: Text.ElideRight
            color: raiz.destaqueNoValor ? raiz.cores.destaqueTexto : raiz.cores.apoio
            font.pixelSize: 12 * raiz.escala
            font.weight: raiz.destaqueNoValor ? 600 : 400
        }
        Glifo7 { visible: raiz.seta; nome: "avancar"; tamanho: 15; cor: raiz.cores.texto }
    }
}
