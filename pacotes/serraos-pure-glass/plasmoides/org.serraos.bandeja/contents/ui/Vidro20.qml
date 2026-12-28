// SerraOS — bandeja do topo (0.7.6): o material dos painéis (as contas de org.serraos.painel, usadas no calendário e na Central),
// sem a sombra, que aqui é a do estilo do Plasma. Uma camada só de vidro.
import QtQuick
import org.kde.kirigami as Kirigami
import org.serraos.topo
import org.serraos.painel

Item {
    id: vidro
    // o tema é lido aqui, dentro da janela da bandeja: um item que nunca aparece não recebe a troca de cores
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property var tabela: ({ claro: { off: 0, low: 24, medium: 38, high: 44 }, escuro: { off: 0, low: 24, medium: 32, high: 40 } })
    readonly property real transparencia: (tabela[escuro ? "escuro" : "claro"][Vidro.nivel] || 0) / 100
    readonly property bool comVidro: Vidro.desfoque && transparencia > 0
    readonly property Cores cores: Cores { escuro: vidro.escuro }
    property real raio: 20
    anchors.fill: parent
    z: -1000
    Rectangle {
        anchors.fill: parent
        radius: vidro.raio
        color: vidro.comVidro ? Qt.rgba(vidro.cores.solido.r, vidro.cores.solido.g, vidro.cores.solido.b, 1 - 0.65 * vidro.transparencia) : vidro.cores.solido
    }
    Rectangle {
        anchors.fill: parent
        radius: vidro.raio
        visible: vidro.comVidro
        gradient: Gradient {
            GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.05) }
            GradientStop { position: 0.6; color: Qt.rgba(1, 1, 1, 0) }
        }
    }
    Rectangle {
        anchors.fill: parent
        radius: vidro.raio
        color: "transparent"
        border.width: 1
        border.color: vidro.cores.moldura
    }
}
