// SerraOS — bandeja do topo (0.7.6): botão redondo do painel de mídia, com dica. Base: Acionavel, da Central de Controle.
import QtQuick
import org.kde.plasma.components as PC3
import org.serraos.controle

Acionavel {
    id: botao
    property string glifo
    property real tamanho: 19
    property real escala: 1
    property bool marcado: false
    property bool cheio: false
    property color corDoGlifo: cheio ? cores.sobreAcao : marcado ? cores.destaqueSinal : cores.texto
    width: 36 * escala
    height: width
    raio: cheio ? width / 2 : 11 * escala
    opacity: ligado ? 1 : 0.38
    Accessible.checkable: marcado
    Accessible.checked: marcado
    Rectangle { anchors.fill: parent; radius: botao.raio; color: botao.cores.calcoSinal; visible: botao.marcado && !botao.cheio }
    Rectangle {
        anchors.fill: parent
        radius: botao.raio
        color: botao.cheio ? botao.cores.acao : botao.cores.sobre
        visible: botao.cheio || botao.sobre || botao.marcado
        Rectangle { anchors.fill: parent; radius: parent.radius; color: Qt.rgba(1, 1, 1, 0.14); visible: botao.cheio && botao.sobre }
    }
    Desenho { anchors.centerIn: parent; nome: botao.glifo; cor: botao.corDoGlifo; tamanho: botao.tamanho * botao.escala }
    PC3.ToolTip { text: botao.nome; visible: botao.nome !== "" && (botao.sobre || botao.focoVisivel); delay: 700 }
}
