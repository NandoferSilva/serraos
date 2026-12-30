import QtQuick
import org.kde.plasma.components as PC3
import org.serraos.controle

Acionavel {
    id: b
    property string glifo
    property real escala: 1
    property real tamanho: 16
    property real lado: 26
    property bool comFundo: false
    property bool aberto: false
    property bool cheio: false
    width: lado * escala
    height: lado * escala
    raio: 9 * escala
    Rectangle { anchors.fill: parent; radius: b.raio; color: b.cores.sobre; visible: b.comFundo || b.sobre || b.aberto }
    Rectangle { anchors.fill: parent; radius: b.raio; color: b.cores.sobre; visible: b.comFundo && (b.sobre || b.aberto) }
    Glifo { anchors.centerIn: parent; nome: b.glifo; tamanho: b.tamanho * b.escala; cor: b.sobre || b.comFundo || b.aberto || b.cheio ? b.cores.texto : b.cores.apoio }
    PC3.ToolTip { text: b.nome; visible: b.nome !== "" && (b.sobre || b.focoVisivel); delay: 700 }
}
