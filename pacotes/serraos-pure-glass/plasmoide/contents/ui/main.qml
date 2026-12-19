// SerraOS — símbolo da Serra no painel. Declara-se "lançador de aplicativos"
// (org.kde.plasma.launchermenu): assim o próprio Plasma o aciona quando a tecla Super é
// pressionada sozinha, como faria com o menu do KDE. Clique ou Super chamam a mesma
// Central de Aplicativos pelo D-Bus.
import QtQuick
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

    compactRepresentation: MouseArea {
        id: botao
        hoverEnabled: true
        onClicked: raiz.alternar()
        Kirigami.Icon {
            anchors.fill: parent
            source: "serraos"
            active: botao.containsMouse
        }
    }
}
