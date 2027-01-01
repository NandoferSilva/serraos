// SerraOS — controles: uma unidade de Discos e dispositivos: o nome em até duas linhas e a barra de espaço usado, com os mesmos números que o Plasma já escreve ao lado do nome. Só aparece enquanto ele os escreve.
import QtQuick
import QtQuick.Layouts
import QtQuick.Templates as T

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
    // com o espaço à vista, o botão fica na linha do nome, e o texto do espaço tem a largura toda: ao lado de "Remover com segurança", ele quebrava
    readonly property Item espacoEscrito: coluna && coluna.children.length > 1 ? coluna.children[1] : null
    readonly property Item acao: linha ? [...linha.children].find((x) => x instanceof T.Button && x.visible) ?? null : null
    readonly property real alem: coluna ? Math.max(0, linha.width - coluna.x - coluna.width) : 0             // da coluna do texto até a borda da linha
    // com texto grande não sobra lugar para o nome ao lado do botão: o nome ganha a linha toda, e o botão desce para baixo da barra
    readonly property bool empilha: mostra && escala >= 1.3 && acao !== null
    Troca { de: raiz; target: raiz.mostra && raiz.titulo ? raiz.titulo.Layout : null; property: "minimumHeight"; value: raiz.acao && !raiz.empilha ? raiz.acao.height : 32 }
    Troca { de: raiz; target: raiz.empilha ? raiz.titulo.Layout : null; property: "rightMargin"; value: raiz.acao ? -raiz.acao.width : 0 }
    Troca { de: raiz; target: raiz.mostra ? raiz.titulo : null; property: "verticalAlignment"; value: Text.AlignVCenter }
    Troca { de: raiz; target: raiz.mostra && raiz.espacoEscrito ? raiz.espacoEscrito.Layout : null; property: "rightMargin"; value: -raiz.alem }
    Troca { de: raiz; target: raiz.empilha && raiz.espacoEscrito ? raiz.espacoEscrito.Layout : null; property: "bottomMargin"; value: raiz.acao ? raiz.acao.height + 14 : 0 }
    Repeater {
        model: raiz.linha ? [...raiz.linha.children].filter((x) => x !== raiz.coluna) : []
        Item {
            id: peca
            required property var modelData
            Troca { de: raiz; target: raiz.mostra && peca.modelData ? peca.modelData.Layout : null; property: "alignment"; value: raiz.empilha && peca.modelData === raiz.acao ? Qt.AlignBottom : Qt.AlignTop }
        }
    }
    Troca { de: raiz; target: raiz.mostra ? raiz.linha.Layout : null; property: "bottomMargin"; value: raiz.empilha ? 4 : 15 }
    Rectangle {
        objectName: "serraos-espaco"
        visible: raiz.mostra
        x: raiz.mostra ? raiz.linha.x + raiz.coluna.x : 0
        y: raiz.mostra && raiz.espacoEscrito ? raiz.linha.y + raiz.coluna.y + raiz.espacoEscrito.y + raiz.espacoEscrito.height + 3 : 0
        width: raiz.mostra ? raiz.linha.width - raiz.coluna.x - 6 : 0
        height: 5; radius: 2.5
        color: raiz.cores.trilhoBarra
        Rectangle { x: raiz.LayoutMirroring.enabled ? parent.width - width : 0; width: Math.max(5, parent.width * raiz.usado); height: 5; radius: 2.5; color: raiz.usado >= 0.95 ? raiz.alvo.subtitleColor : raiz.cores.destaqueBarra }
    }
}
