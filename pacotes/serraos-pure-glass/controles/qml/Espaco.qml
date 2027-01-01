// SerraOS — controles: uma unidade de Discos e dispositivos: o nome em até duas linhas e a barra de espaço usado, com os mesmos números que o Plasma já escreve ao lado do nome. Só aparece enquanto ele os escreve.
import QtQuick
import QtQuick.Layouts

Traje {
    id: raiz
    anchors.fill: parent
    readonly property Item icone: roupa.achar(alvo, (x) => ("isMask" in x) && ("source" in x), 4)
    readonly property Item linha: icone ? icone.parent : null
    readonly property Item titulo: linha ? roupa.texto(linha) : null
    readonly property Item coluna: titulo ? titulo.parent : null
    readonly property bool mostra: coluna !== null && !alvo.deviceIsBusy && !(alvo.isOperationFinished && alvo.hasMessage) && alvo.deviceSize > 0 && alvo.deviceFreeSpace > 0
    readonly property real usado: mostra ? Math.max(0, Math.min(1, 1 - alvo.deviceFreeSpace / alvo.deviceSize)) : 0
    // um nome comprido ganha a segunda linha antes de ser cortado
    Troca { de: raiz; target: raiz.titulo; property: "maximumLineCount"; value: 2 }
    Troca { de: raiz; target: raiz.titulo; property: "wrapMode"; value: Text.Wrap }
    Troca { de: raiz; target: raiz.mostra ? raiz.linha.Layout : null; property: "bottomMargin"; value: 15 }
    Rectangle {
        objectName: "serraos-espaco"
        visible: raiz.mostra
        x: raiz.mostra ? raiz.linha.x + raiz.coluna.x : 0
        y: raiz.mostra ? raiz.linha.y + raiz.linha.height + 3 : 0
        width: raiz.mostra ? raiz.linha.width - raiz.coluna.x - 6 : 0
        height: 5; radius: 2.5
        color: raiz.cores.trilhoBarra
        Rectangle { x: raiz.LayoutMirroring.enabled ? parent.width - width : 0; width: Math.max(5, parent.width * raiz.usado); height: 5; radius: 2.5; color: raiz.usado >= 0.95 ? raiz.alvo.subtitleColor : raiz.cores.destaqueBarra }
    }
}
