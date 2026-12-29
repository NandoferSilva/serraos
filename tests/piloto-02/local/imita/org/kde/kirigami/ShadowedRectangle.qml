import QtQuick
Rectangle { property Sombra shadow: Sombra {}
 component Sombra: QtObject { property real size; property real xOffset; property real yOffset; property color color } }
