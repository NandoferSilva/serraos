// Ensaio das miniaturas: janelas descartáveis de um mesmo aplicativo. Argumentos: um título por janela.
import QtQuick
import QtQml
QtObject {
    id: r
    readonly property var cores: ["#b3261e", "#1e58b3", "#1e9e4a", "#b38a1e", "#7a1eb3", "#1ea7b3"]
    property var titulos: { const a = Qt.application.arguments; return a.slice(a.indexOf("--") + 1) }
    property Instantiator janelas: Instantiator {
        model: r.titulos
        delegate: Window {
            id: j
            required property int index
            required property string modelData
            property int cliques: 0
            property bool outra: false
            title: modelData; width: 900; height: 600; x: 100 + index * 30; y: 80 + index * 20; visible: true
            color: outra ? "#f2f2f2" : r.cores[index % 6]
            Timer { interval: 1000; repeat: true; running: j.title.startsWith("Viva"); onTriggered: j.outra = !j.outra }
            Text { anchors.centerIn: parent; text: j.title; color: j.outra ? "black" : "white"; font.pixelSize: 60 }
            TextInput { id: t; focus: true; opacity: 0; onTextChanged: console.log("JANELA texto", j.title, text) }
            MouseArea { anchors.fill: parent; onClicked: { j.cliques++; j.outra = !j.outra; console.log("JANELA clique", j.title, j.cliques) } }
            onClosing: console.log("JANELA fechada", title)
        }
    }
}
