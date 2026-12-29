import QtQuick
import org.kde.kirigami as Kirigami
import org.serraos.painel
Item {
    id: t
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property Cores cores: Cores { escuro: t.escuro }
    readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)
}
