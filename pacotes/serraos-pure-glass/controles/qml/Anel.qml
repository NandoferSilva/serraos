// SerraOS — controles: o anel de foco do teclado, igual ao da Central de Controle.
import QtQuick
import org.serraos.painel

Rectangle {
    property Cores cores
    color: "transparent"
    border.width: 2
    border.color: cores ? cores.destaque : "white"
}
