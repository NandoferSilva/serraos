// SerraOS — prova das miniaturas: só a moldura (modo "moldura", o caminho C). Dentro, o desenho do Plasma intacto.
import QtQuick
import org.serraos.painel

Item {
    id: raiz
    property Component nativo
    property Cores cores
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    property int sobraBaixo: 52
    property int sobraLado: 40
    readonly property int sobraCima: 20
    readonly property real margem: 10 * escala
    readonly property rect cartao: Qt.rect(cartaoItem.x, cartaoItem.y, cartaoItem.width, cartaoItem.height)
    implicitWidth: Math.ceil(dentro.implicitWidth + 2 * margem) + 2 * sobraLado
    implicitHeight: Math.ceil(dentro.implicitHeight + 2 * margem) + sobraCima + sobraBaixo

    Item {
        id: cartaoItem
        x: Math.round((parent.width - width) / 2)
        y: parent.height - raiz.sobraBaixo - height
        width: raiz.implicitWidth - 2 * raiz.sobraLado
        height: raiz.implicitHeight - raiz.sobraCima - raiz.sobraBaixo
        Material {
            anchors.fill: parent
            raio: 20 * raiz.escala
            cores: raiz.cores
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
        }
        Loader {
            id: dentro
            anchors.fill: parent
            anchors.margins: raiz.margem
            sourceComponent: raiz.nativo
        }
    }
}
