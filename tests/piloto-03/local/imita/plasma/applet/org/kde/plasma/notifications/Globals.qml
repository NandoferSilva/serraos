pragma Singleton
import QtQuick
QtObject { id: g; signal timeChanged(); property int popupWidth: 324; property int popupSpacing: 18; property int popupEdgeDistance: 36; property bool bem: true
 property QtObject notificationSettings: QtObject { property bool showPopupTimeout: true }
 property QtObject popupInstantiator: QtObject { property var l: []; readonly property int count: l.length; signal objectAdded(int index, QtObject object); function objectAt(i) { return l[i] } } }
