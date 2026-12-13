// SerraOS — tela que aparece enquanto a área de trabalho carrega
import QtQuick

Rectangle {
    id: raiz
    color: "#0f1a2e"
    property int stage

    Image {
        id: logo
        anchors.centerIn: parent
        source: "images/serraos.png"
        sourceSize.width: 112
        sourceSize.height: 112
        opacity: 0
        NumberAnimation on opacity { to: 1; duration: 600; easing.type: Easing.OutCubic }
    }
    Text {
        anchors.top: logo.bottom
        anchors.topMargin: 20
        anchors.horizontalCenter: parent.horizontalCenter
        text: "SerraOS"
        color: "#eef2f8"
        font.family: "Inter"
        font.pixelSize: 26
        font.weight: Font.DemiBold
    }
    Rectangle {
        id: barra
        anchors.bottom: parent.bottom
        anchors.bottomMargin: parent.height * 0.18
        anchors.horizontalCenter: parent.horizontalCenter
        width: 160; height: 3; radius: 2
        color: "#25324a"
        Rectangle {
            height: parent.height; radius: 2
            color: "#e3a81b"
            width: parent.width * Math.min(1, raiz.stage / 6)
            Behavior on width { NumberAnimation { duration: 400 } }
        }
    }
}
