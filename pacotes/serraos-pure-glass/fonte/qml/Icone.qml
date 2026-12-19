// SerraOS — um aplicativo na grade da Central (ícone e nome legível)
import QtQuick
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami
import SerraOS.Dados

Item {
    id: item
    property int indice: 0
    property bool selecionado: false
    property real u: Kirigami.Units.gridUnit
    signal escolhido()

    readonly property string nome: (Apps.revisao, Apps.nome(indice))

    Accessible.role: Accessible.Button
    Accessible.name: nome

    Rectangle {
        anchors.fill: parent
        anchors.margins: item.u * 0.2
        radius: item.u * 0.6
        visible: item.selecionado || toque.hovered
        color: Qt.rgba(Kirigami.Theme.highlightColor.r, Kirigami.Theme.highlightColor.g,
                       Kirigami.Theme.highlightColor.b, item.selecionado ? 0.28 : 0.12)
        border.width: item.selecionado ? 1 : 0
        border.color: Kirigami.Theme.highlightColor
    }

    Kirigami.Icon {
        id: icone
        source: (Apps.revisao, Apps.icone(item.indice)) || "application-x-executable"
        width: Math.min(Kirigami.Units.iconSizes.huge, item.height * 0.55)
        height: width
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.top: parent.top
        anchors.topMargin: item.height * 0.1
    }

    QQC2.Label {
        anchors.top: icone.bottom
        anchors.topMargin: item.u * 0.35
        anchors.horizontalCenter: parent.horizontalCenter
        width: parent.width - item.u * 0.6
        horizontalAlignment: Text.AlignHCenter
        wrapMode: Text.Wrap
        maximumLineCount: 2
        elide: Text.ElideRight
        text: item.nome
    }

    HoverHandler {
        id: toque
    }
    TapHandler {
        onTapped: item.escolhido()
    }
}
