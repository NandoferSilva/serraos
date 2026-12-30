import QtQuick
Rectangle { property var source; property bool roundToIconSize: true; readonly property bool valid: !!source; radius: 5; color: "#4f8fd0"; implicitWidth: 32; implicitHeight: 32 }
