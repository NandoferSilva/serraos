import QtQuick
QtObject { property var url; property Item visualParent; property bool visible: false; signal actionTriggered(var action); function open(x, y) { visible = true } }
