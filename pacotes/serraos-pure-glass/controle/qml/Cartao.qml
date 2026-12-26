// SerraOS — Central de Controle (0.7): fundo dos blocos da Central de Controle.
import QtQuick
import org.serraos.painel
Item {
    id: raiz
    property Cores cores
    property bool aceso: false
    Rectangle {
        anchors.fill: parent
        radius: 14
        color: raiz.aceso ? raiz.cores.cartaoSobre : raiz.cores.cartao
    }
    // por cima do preenchimento: uma borda transparente no mesmo retângulo abriria um vão de 1 px
    Rectangle {
        anchors.fill: parent
        radius: 14
        color: "transparent"
        border.width: 1
        border.color: raiz.cores.cartaoBorda
    }
}
