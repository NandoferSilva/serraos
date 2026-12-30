import QtQuick
import QtQuick.Templates as T
T.ProgressBar { objectName: "nativa"; from: 0; to: 100; value: task.smartLauncherItem.progress
    contentItem: Item { Rectangle { color: "#2cbe66"; opacity: .4; height: parent.height; width: parent.width * parent.parent.position } } }
