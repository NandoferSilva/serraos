// SerraOS — símbolo da Serra no painel. Declara-se "lançador de aplicativos"
// (org.kde.plasma.launchermenu): assim o próprio Plasma o aciona quando a tecla Super é
// pressionada sozinha, como faria com o menu do KDE. Clique ou Super chamam a mesma
// Central de Aplicativos pelo D-Bus.
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasmoid
import org.kde.kirigami as Kirigami
import org.kde.plasma.workspace.dbus as DBus

PlasmoidItem {
    id: raiz
    preferredRepresentation: compactRepresentation
    activationTogglesExpanded: false
    toolTipMainText: "Central de Aplicativos"
    toolTipSubText: "Clique ou tecla Super"

    function alternar() {
        DBus.SessionBus.asyncCall({
            "service": "org.serraos.Central",
            "path": "/Central",
            "iface": "org.serraos.Central",
            "member": "Alternar"
        })
    }

    Connections {
        target: Plasmoid
        function onActivated() { raiz.alternar() }
    }

    // Mesmo formato da representação padrão do Plasma: o ícone é a raiz (tem tamanho
    // próprio, então o painel reserva espaço para ele) e a área de clique fica dentro.
    compactRepresentation: Kirigami.Icon {
        id: simbolo
        Layout.minimumWidth: Plasmoid.formFactor === PlasmaCore.Types.Horizontal ? height
                           : Plasmoid.formFactor === PlasmaCore.Types.Vertical ? 0 : Kirigami.Units.gridUnit * 3
        Layout.minimumHeight: Plasmoid.formFactor === PlasmaCore.Types.Vertical ? width
                            : Plasmoid.formFactor === PlasmaCore.Types.Horizontal ? 0 : Kirigami.Units.gridUnit * 3
        source: "serraos"
        active: area.containsMouse
        activeFocusOnTab: true
        Accessible.name: "Central de Aplicativos"
        Accessible.role: Accessible.Button
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                raiz.alternar()
                e.accepted = true
            }
        }
        MouseArea {
            id: area
            anchors.fill: parent
            hoverEnabled: true
            onClicked: raiz.alternar()
        }
    }
}
