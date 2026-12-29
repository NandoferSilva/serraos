import QtQuick
QtObject { property var url; property size size; property bool busy: false; readonly property bool hasPreview: String(url).indexOf(".png") > 0 && String(url).indexOf("sumiu") < 0; readonly property var image: hasPreview ? (String(url).indexOf("alta") > 0 ? { w: 180, h: 336 } : { w: 336, h: 189 }) : undefined; property string iconName: "image" }
