pragma Singleton
import QtQuick
QtObject { property bool dragActive: false; property int dragPixmapSize; property var ultimo; function startDrag(i, u, m) { ultimo = String(u) } }
