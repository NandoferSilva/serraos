// SerraOS — controles: o aviso que o Plasma mostra ao aumentar o volume máximo. O texto traduzido, o fechamento, quando aparece e o que o leitor de
// tela diz são os nativos; daqui saem só o fundo âmbar, o triângulo e os recuos, iguais aos dos cartões vizinhos.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window

Traje {
    id: raiz
    anchors.fill: parent
    z: -1
    readonly property Item sinal: roupa.achar(alvo.contentItem, (x) => ("isMask" in x) && ("source" in x), 0)
    readonly property Item escrita: roupa.achar(alvo.contentItem, (x) => ("text" in x) && ("wrapMode" in x) && ("color" in x), 0)
    function hex(c) { const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2); return "%23" + h(c.r) + h(c.g) + h(c.b) }
    Encobre { de: raiz; target: raiz.alvo.background }
    Encobre { de: raiz; target: raiz.sinal }
    Troca { de: raiz; target: raiz.escrita; property: "color"; value: raiz.cores.avisoTexto }
    Troca { de: raiz; target: raiz.alvo; property: "leftPadding"; value: 9 }
    Troca { de: raiz; target: raiz.alvo; property: "rightPadding"; value: 8 }
    Troca { de: raiz; target: raiz.alvo; property: "topPadding"; value: 10 }
    Troca { de: raiz; target: raiz.alvo; property: "bottomPadding"; value: 10 }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "leftMargin"; value: 8 }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "rightMargin"; value: 8 }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "topMargin"; value: 0 }
    Troca { de: raiz; target: raiz.alvo.Layout; property: "bottomMargin"; value: 10 }
    Rectangle {
        anchors.fill: parent
        radius: 14
        color: raiz.cores.avisoFundo
        border.width: 1
        border.color: raiz.cores.avisoBorda
    }
    Image {
        parent: raiz.ligado ? raiz.alvo.contentItem : raiz      // acompanha a entrada do conteúdo, no lugar do símbolo nativo
        visible: raiz.ligado && raiz.sinal !== null
        x: raiz.sinal ? raiz.sinal.x + (raiz.sinal.width - width) / 2 : 0
        y: raiz.sinal ? raiz.sinal.y + (raiz.sinal.height - height) / 2 : 0
        width: 20; height: 20
        sourceSize: Qt.size(Math.ceil(20 * Screen.devicePixelRatio), Math.ceil(20 * Screen.devicePixelRatio))
        source: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='" + raiz.hex(raiz.cores.avisoSinal)
            + "' stroke-width='2' stroke-linejoin='round' stroke-linecap='round'><path d='M12 2 1 21h22Z'/><path d='M12 9v5m0 3v.3'/></svg>"
        Accessible.ignored: true
    }
}
