// SerraOS — símbolo da Serra no painel. Declara-se "lançador de aplicativos"
// (org.kde.plasma.launchermenu): assim o próprio Plasma o aciona quando a tecla Super é
// pressionada sozinha, como faria com o menu do KDE. Clique ou Super chamam a mesma
// Central de Aplicativos pelo D-Bus. Estrutura igual à do widget "Mostrar área de
// trabalho" do Plasma (representação única, ícone dentro de uma área de clique).
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasmoid
import org.kde.kirigami as Kirigami
import org.kde.plasma.workspace.dbus as DBus

PlasmoidItem {
    id: raiz

    preferredRepresentation: fullRepresentation
    toolTipMainText: "Central de Aplicativos"
    toolTipSubText: "Clique ou tecla Super"

    Plasmoid.icon: "serraos"
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    Plasmoid.onActivated: raiz.alternar()

    Layout.minimumWidth: Kirigami.Units.iconSizes.medium
    Layout.minimumHeight: Kirigami.Units.iconSizes.medium
    Layout.maximumWidth: Layout.minimumWidth
    Layout.maximumHeight: Layout.minimumHeight
    Layout.preferredWidth: Layout.minimumWidth
    Layout.preferredHeight: Layout.minimumHeight

    function alternar() {
        DBus.SessionBus.asyncCall({
            "service": "org.serraos.Central",
            "path": "/Central",
            "iface": "org.serraos.Central",
            "member": "Alternar"
        })
    }

    MouseArea {
        id: area
        anchors.fill: parent
        activeFocusOnTab: true
        hoverEnabled: true
        onClicked: Plasmoid.activated()
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                Plasmoid.activated()
                e.accepted = true
            }
        }
        Accessible.name: "Central de Aplicativos"
        Accessible.role: Accessible.Button
        Accessible.onPressAction: Plasmoid.activated()

        Kirigami.Icon {
            anchors.fill: parent
            source: Plasmoid.icon
            active: area.containsMouse
        }
    }
}
