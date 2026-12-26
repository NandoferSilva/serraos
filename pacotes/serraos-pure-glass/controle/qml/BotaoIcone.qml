// SerraOS — Central de Controle (0.7): botão pequeno do cabeçalho (voltar, fechar).
import QtQuick
Acionavel {
    id: raiz
    property string glifo
    width: 32
    height: 34
    raio: 11
    Rectangle {
        anchors.fill: parent
        radius: raiz.raio
        color: raiz.cores.sobre
        visible: raiz.sobre
    }
    Glifo7 {
        anchors.centerIn: parent
        nome: raiz.glifo
        cor: raiz.cores.simbolo
        tamanho: 18
    }
}
