import QtQuick
Item { property var image; readonly property int nativeWidth: image ? image.w : 0; readonly property int nativeHeight: image ? image.h : 0; function resetImage() { image = undefined }
 Rectangle { anchors.fill: parent; gradient: Gradient { GradientStop { position: 0; color: "#ffb45f" } GradientStop { position: 1; color: "#274a5c" } } border.width: 3; border.color: "#e0406a" } }
