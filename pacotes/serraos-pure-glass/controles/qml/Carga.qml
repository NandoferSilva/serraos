// SerraOS — controles: a carga de uma bateria, com o mesmo traço da barra de espaço das unidades.
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    Encobre { de: raiz; target: raiz.alvo.background }
    Encobre { de: raiz; target: raiz.alvo.contentItem }
    Rectangle {
        y: Math.round((raiz.height - height) / 2)
        width: raiz.width; height: 5; radius: 2.5
        color: raiz.cores.trilhoBarra
        Rectangle { x: raiz.alvo.mirrored ? parent.width - width : 0; width: Math.max(5, parent.width * raiz.alvo.position); height: 5; radius: 2.5; color: raiz.cores.destaqueBarra }
    }
}
