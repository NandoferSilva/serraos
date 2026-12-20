// SerraOS — um aplicativo na grade da Central: ícone e nome, sem cartão permanente.
// Realce discreto no hover; a seleção (teclado e busca) tem fundo e contorno no destaque.
import QtQuick
import org.kde.kirigami as Kirigami
import SerraOS.Dados

Item {
    id: item
    property QtObject tokens
    property int indice: 0
    property bool selecionado: false
    property bool focoNaGrade: false
    signal escolhido()

    readonly property var t: tokens
    readonly property string nome: (Apps.revisao, Apps.nome(indice))

    Accessible.role: Accessible.Button
    Accessible.name: nome

    Rectangle {
        anchors.fill: parent
        anchors.margins: item.t.px(8)
        radius: item.t.realceRaio
        visible: item.selecionado || sobre.hovered
        color: item.selecionado ? item.t.selecaoFundo : item.t.hover
        border.width: item.selecionado ? item.t.selecaoBorda : 0
        border.color: item.t.destaque
    }

    Column {
        anchors.centerIn: parent
        spacing: item.t.nomeEspaco

        Kirigami.Icon {
            anchors.horizontalCenter: parent.horizontalCenter
            source: (Apps.revisao, Apps.icone(item.indice)) || "application-x-executable"
            width: Math.min(item.t.icone, item.height * 0.55)
            height: width
        }

        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            width: item.width - item.t.px(24)
            horizontalAlignment: Text.AlignHCenter
            wrapMode: Text.Wrap
            maximumLineCount: 2
            elide: Text.ElideRight
            font.family: Kirigami.Theme.defaultFont.family
            font.pixelSize: item.t.nomeFonte
            color: item.t.texto
            text: item.nome
        }
    }

    HoverHandler { id: sobre }
    TapHandler { onTapped: item.escolhido() }
}
