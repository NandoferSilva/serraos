import QtQuick
Item { id: i; objectName: "iconeNativo"; property var modelInterface; property bool dragging: false; readonly property string u: String(modelInterface.jobDetails.effectiveDestUrl)
 readonly property bool shown: modelInterface.jobDetails.totalFiles === 1 && u.indexOf("sumiu") < 0
 TapHandler { onTapped: i.modelInterface.openUrl(i.modelInterface.jobDetails.effectiveDestUrl) } }
