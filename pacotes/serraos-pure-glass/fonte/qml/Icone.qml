// SerraOS — um aplicativo na grade da Central: ícone e nome, sem cartão permanente.
// Realce discreto no hover; a seleção (teclado e busca) tem fundo e contorno no destaque.
// O nome tem sempre espaço para duas linhas, então ícones e primeiras linhas se alinham.
import QtQuick
import org.kde.kirigami as Kirigami
import SerraOS.Dados

Item {
    id: item
    // tokens visuais da Central (Tokens.qml); o nome não pode ser "t", senão a ligação
    // "tokens: t" feita na grade apontaria para a própria propriedade
    property QtObject tokens
    property int indice: 0
    property bool selecionado: false
    property bool focoNaGrade: false
    signal escolhido()

    readonly property string nome: (Apps.revisao, Apps.nome(indice))
    readonly property real conteudoAltura: icone.height + tokens.nomeEspaco + tokens.nomeAltura

    Accessible.role: Accessible.Button
    Accessible.name: nome

    Rectangle {
        anchors.fill: parent
        anchors.margins: item.tokens.realceMargem
        radius: item.tokens.realceRaio
        visible: item.selecionado || sobre.hovered
        color: item.selecionado ? item.tokens.selecaoFundo : item.tokens.hover
        border.width: item.selecionado ? item.tokens.selecaoBorda : 0
        border.color: item.tokens.destaque
    }

    Kirigami.Icon {
        id: icone
        anchors.horizontalCenter: parent.horizontalCenter
        y: Math.max(0, (item.height - item.conteudoAltura) / 2)
        source: (Apps.revisao, Apps.icone(item.indice)) || "application-x-executable"
        width: Math.min(item.tokens.icone, item.height * 0.55)
        height: width
    }

    Apoio {
        intensidade: item.tokens.apoio
        escuro: item.tokens.escuro
        difusao: item.tokens.apoioDesfoque
        x: nomeTexto.x + (nomeTexto.width - nomeTexto.paintedWidth) / 2 - item.tokens.apoioRecuo
        y: nomeTexto.y - item.tokens.apoioRecuo / 2
        width: nomeTexto.paintedWidth + 2 * item.tokens.apoioRecuo
        height: nomeTexto.paintedHeight + item.tokens.apoioRecuo
    }

    Text {
        id: nomeTexto
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.top: icone.bottom
        anchors.topMargin: item.tokens.nomeEspaco
        width: item.width - item.tokens.nomeRecuo
        height: item.tokens.nomeAltura
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignTop
        wrapMode: Text.Wrap
        maximumLineCount: 2
        elide: Text.ElideRight
        font.family: Kirigami.Theme.defaultFont.family
        font.pixelSize: item.tokens.nomeFonte
        color: item.tokens.texto
        text: item.nome
    }

    HoverHandler { id: sobre }
    TapHandler { onTapped: item.escolhido() }
}
