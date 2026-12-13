// Cartão de escolha do tema: Claro, Escuro ou Automático (metade de cada)
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami

ColumnLayout {
    id: raiz
    property string modo        // "claro", "escuro" ou "auto"
    property string titulo
    property string descricao
    property url imagemDia
    property url imagemNoite
    readonly property bool selecionado: aparencia.tema === modo

    spacing: Kirigami.Units.smallSpacing

    Rectangle {
        id: moldura
        Layout.fillWidth: true
        Layout.preferredHeight: width * 9 / 16
        radius: Kirigami.Units.cornerRadius * 2
        color: "transparent"
        border.width: raiz.selecionado ? 3 : (area.containsMouse ? 2 : 1)
        border.color: raiz.selecionado ? Kirigami.Theme.highlightColor
                     : (area.containsMouse ? Qt.alpha(Kirigami.Theme.highlightColor, 0.5)
                                           : Qt.alpha(Kirigami.Theme.textColor, 0.15))

        Item {
            id: conteudo
            anchors.fill: parent
            anchors.margins: 4
            clip: true

            // claro (ou metade esquerda do automático)
            Item {
                width: raiz.modo === "auto" ? parent.width / 2 : parent.width
                height: parent.height
                clip: true
                visible: raiz.modo !== "escuro"
                MiniTela { width: conteudo.width; height: conteudo.height; escuro: false; imagem: raiz.imagemDia }
            }
            // escuro (ou metade direita do automático)
            Item {
                x: raiz.modo === "auto" ? parent.width / 2 : 0
                width: raiz.modo === "auto" ? parent.width / 2 : parent.width
                height: parent.height
                clip: true
                visible: raiz.modo !== "claro"
                MiniTela { x: -parent.x; width: conteudo.width; height: conteudo.height; escuro: true; imagem: raiz.imagemNoite }
            }
        }

        MouseArea {
            id: area
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            onClicked: aparencia.definirTema(raiz.modo)
        }
    }

    RowLayout {
        Layout.alignment: Qt.AlignHCenter
        spacing: Kirigami.Units.smallSpacing
        QQC2.RadioButton {
            checked: raiz.selecionado
            onToggled: aparencia.definirTema(raiz.modo)
            text: raiz.titulo
            font.weight: Font.DemiBold
        }
    }
    QQC2.Label {
        Layout.alignment: Qt.AlignHCenter
        Layout.fillWidth: true
        horizontalAlignment: Text.AlignHCenter
        text: raiz.descricao
        wrapMode: Text.WordWrap
        opacity: 0.7
        font: Kirigami.Theme.smallFont
    }
}
