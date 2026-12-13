// Miniatura da área de trabalho do SerraOS: paisagem, uma janela e as três ilhas
import QtQuick

Item {
    id: raiz
    property bool escuro: false
    property url imagem

    readonly property color corJanela: escuro ? "#2a2e32" : "#fcfcfc"
    readonly property color corBarraJanela: escuro ? "#31363b" : "#eff0f1"
    readonly property color corTexto: escuro ? "#5b6066" : "#c9cdd1"
    readonly property color corIlha: escuro ? Qt.rgba(0.12, 0.13, 0.15, 0.78) : Qt.rgba(0.97, 0.97, 0.98, 0.72)

    Image {
        anchors.fill: parent
        source: raiz.imagem
        fillMode: Image.PreserveAspectCrop
        sourceSize.width: 480
        asynchronous: true
        smooth: true
    }

    // janela
    Rectangle {
        x: parent.width * 0.16; y: parent.height * 0.14
        width: parent.width * 0.62; height: parent.height * 0.58
        radius: 4
        color: raiz.corJanela
        Rectangle {
            width: parent.width; height: parent.height * 0.16
            radius: 4
            color: raiz.corBarraJanela
        }
        Column {
            x: parent.width * 0.08; y: parent.height * 0.3
            spacing: parent.height * 0.08
            Repeater {
                model: [0.75, 0.55, 0.65]
                Rectangle { width: raiz.width * 0.62 * 0.84 * modelData; height: raiz.height * 0.035; radius: height / 2; color: raiz.corTexto }
            }
        }
    }

    // ilhas: clima, dock, bandeja
    Rectangle {
        x: parent.width * 0.03; y: parent.height * 0.86
        width: parent.width * 0.08; height: parent.height * 0.09; radius: height / 2.5
        color: raiz.corIlha
    }
    Rectangle {
        anchors.horizontalCenter: parent.horizontalCenter
        y: parent.height * 0.85
        width: parent.width * 0.3; height: parent.height * 0.11; radius: height / 2.5
        color: raiz.corIlha
    }
    Rectangle {
        x: parent.width * 0.79; y: parent.height * 0.86
        width: parent.width * 0.18; height: parent.height * 0.09; radius: height / 2.5
        color: raiz.corIlha
    }
}
