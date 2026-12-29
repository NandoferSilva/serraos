import QtQuick
Item { property var janela; property real raio; property bool vidro; readonly property bool pronta: janela !== null; property int largadas: 0; function largar() { largadas++ } }
