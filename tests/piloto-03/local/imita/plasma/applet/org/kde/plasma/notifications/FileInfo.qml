import QtQuick
QtObject { property var url; property int error: String(url).indexOf("sumiu") >= 0 ? 1 : 0; property var openAction: null; property string iconName: "x" }
