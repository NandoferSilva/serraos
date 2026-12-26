// SerraOS — Central de Controle (0.7): nota curta no fim de uma página de detalhe.
import QtQuick
import org.serraos.painel
Text {
    property Cores cores
    property real escala: 1
    leftPadding: 4
    topPadding: 6
    bottomPadding: 5
    width: parent ? parent.width : 0
    wrapMode: Text.WordWrap
    textFormat: Text.PlainText
    color: cores.apoio
    font.pixelSize: 13 * escala
}
