// Cartão de papel de parede: metade dia, metade noite
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami

ColumnLayout {
    id: raiz
    property string nome
    property string caminho
    property url dia
    property url noite
    readonly property bool selecionado: aparencia.papelAtual === caminho

    spacing: Kirigami.Units.smallSpacing

    Rectangle {
        Layout.fillWidth: true
        Layout.preferredHeight: width * 9 / 16
        radius: Kirigami.Units.cornerRadius * 2
        color: "transparent"
        border.width: raiz.selecionado ? 3 : (area.containsMouse ? 2 : 1)
        border.color: raiz.selecionado ? Kirigami.Theme.highlightColor
                     : (area.containsMouse ? Qt.alpha(Kirigami.Theme.highlightColor, 0.5)
                                           : Qt.alpha(Kirigami.Theme.textColor, 0.15))

        Item {
            id: foto
            anchors.fill: parent
            anchors.margins: 4
            clip: true

            Image {
                anchors.fill: parent
                source: raiz.dia
                fillMode: Image.PreserveAspectCrop
                sourceSize.width: 640
                asynchronous: true
            }
            // a metade da direita mostra a versão noite
            Item {
                x: parent.width / 2
                width: parent.width / 2
                height: parent.height
                clip: true
                visible: raiz.noite != raiz.dia
                Image {
                    x: -parent.x
                    width: foto.width
                    height: foto.height
                    source: raiz.noite
                    fillMode: Image.PreserveAspectCrop
                    sourceSize.width: 640
                    asynchronous: true
                }
            }
            Rectangle {
                visible: raiz.noite != raiz.dia
                x: parent.width / 2 - 1
                width: 2; height: parent.height
                color: Qt.rgba(1, 1, 1, 0.55)
            }

            // marca de selecionado
            Rectangle {
                visible: raiz.selecionado
                anchors.right: parent.right
                anchors.top: parent.top
                anchors.margins: Kirigami.Units.smallSpacing
                width: Kirigami.Units.gridUnit * 1.4
                height: width
                radius: width / 2
                color: Kirigami.Theme.highlightColor
                Kirigami.Icon {
                    anchors.centerIn: parent
                    width: parent.width * 0.7; height: width
                    source: "checkmark"
                    color: Kirigami.Theme.highlightedTextColor
                    isMask: true
                }
            }
        }

        MouseArea {
            id: area
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            onClicked: aparencia.definirPapel(raiz.caminho)
        }
    }

    QQC2.Label {
        Layout.alignment: Qt.AlignHCenter
        text: raiz.nome
        font.weight: raiz.selecionado ? Font.DemiBold : Font.Normal
    }
}
