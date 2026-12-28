import QtQuick
import QtQuick.Layouts
import org.kde.kirigami as Kirigami
ColumnLayout {
    id: m
    property Item app: null
    objectName: "midia-da-sonda"; spacing: 10
    Rectangle { Layout.fillWidth: true; Layout.margins: 14; Layout.preferredHeight: 150; radius: 12; color: "#33506a"; Text { anchors.centerIn: parent; text: "conteúdo do SerraOS"; color: "white"; font.pixelSize: 20 } }
    Text { Layout.leftMargin: 14; text: m.app ? m.app.track : "—"; color: Kirigami.Theme.textColor; font.pixelSize: 17; font.bold: true }
    Text { Layout.leftMargin: 14; text: m.app ? m.app.identity + " · tocando: " + m.app.isPlaying : ""; color: Kirigami.Theme.textColor }
    Rectangle { objectName: "botao"; Layout.alignment: Qt.AlignHCenter; Layout.preferredWidth: 52; Layout.preferredHeight: 52; radius: 26; color: "#a9d0ff"; Text { anchors.centerIn: parent; text: m.app && m.app.isPlaying ? "❚❚" : "▶" } MouseArea { anchors.fill: parent; onClicked: { console.warn("SONDA botão nosso"); m.app.togglePlaying() } } }
    Item { Layout.fillHeight: true }
}
