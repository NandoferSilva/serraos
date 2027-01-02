// SerraOS — controles: um dos comandos de disposição das telas, com desenho e legenda (Piloto 06, proposta B). O botão, a dica, o nome acessível e a
// ordem são do Plasma. Sem números: "integrada" é só a tela que o KScreen registrou primeiro, e nas Configurações do Sistema o número 1 é a principal.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window

Traje {
    id: raiz
    anchors.fill: parent
    property Item botao: null                // o fundo dele
    Troca { de: raiz; target: raiz.este ? raiz.alvo.Layout : null; property: "preferredHeight"; value: raiz.altura }
    Troca { de: raiz; target: raiz.este ? raiz.alvo.Layout : null; property: "fillHeight"; value: true }      // os cinco da mesma altura, com legendas de uma ou de duas linhas
    // o desenho só entra quando o comando e o símbolo do Plasma dizem a mesma coisa; fora disso, fica o símbolo dele
    readonly property var quais: ({ "1 osd-shutd-laptop": ["Só externa", "x", "p"], "2 osd-shutd-screen": ["Só integrada", "p", "x"], "3 osd-duplicate": ["Espelhar", "p", "p"],
                                    "4 osd-sbs-left": ["À esquerda", "e", "p"], "5 osd-sbs-sright": ["À direita", "p", "d"] })
    readonly property var este: alvo && alvo.modelData ? quais[alvo.modelData.action + " " + alvo.modelData.iconName] ?? null : null
    readonly property color tinta: cores.texto                // sob o ponteiro, a cor de destaque não chegava a 4,5:1: quem avisa é o contorno
    Rectangle { anchors.fill: parent; radius: 9; color: "transparent"; border.width: 1; border.color: raiz.cores.destaque; visible: raiz.este !== null && raiz.alvo.enabled && raiz.alvo.hovered && !raiz.alvo.visualFocus }
    readonly property var miolo: ({ x: "<path d='m9 5 7 7m0-7-7 7'/>", p: "<path d='m4 13 6-8 5 6 3-3 4 5'/>", d: "<path d='M7 8.5h11m-4-4 4 4-4 4'/>", e: "<path d='M18 8.5H7m4-4-4 4 4 4'/>" })
    function tela(x, q) { return "<g transform='translate(" + x + ",7)' opacity='" + (q === "x" ? ".65" : "1") + "'><rect width='25' height='17' rx='2.4' fill='" + hex(tinta) + "' fill-opacity='" + (q === "x" ? "0" : ".10") + "'/><path d='M12.5 17v4M6 21h13'/>" + miolo[q] + "</g>" }
    Encobre { de: raiz; target: raiz.este ? raiz.alvo.contentItem : null }
    Image {
        id: desenho
        visible: raiz.este !== null
        readonly property real largo: Math.min(58, raiz.width * 0.86)
        anchors.horizontalCenter: parent.horizontalCenter
        y: 8
        width: Math.round(largo); height: Math.round(largo * 34 / 60)
        source: raiz.este ? "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 60 34' stroke='" + raiz.hex(raiz.tinta) + "' stroke-width='1.65' stroke-linejoin='round' stroke-linecap='round' fill='none'>" + raiz.tela(2, raiz.este[1]) + raiz.tela(33, raiz.este[2]) + "</svg>" : ""
        sourceSize: Qt.size(Math.ceil(width * Screen.devicePixelRatio), Math.ceil(height * Screen.devicePixelRatio))
    }
    Text {
        id: legenda
        visible: raiz.este !== null
        text: raiz.este ? raiz.este[0] : ""
        y: desenho.y + desenho.height + 4
        x: 1
        width: raiz.width - 2
        horizontalAlignment: Text.AlignHCenter
        wrapMode: Text.WordWrap                // com texto grande, "Só / integrada"
        maximumLineCount: 2
        color: raiz.tinta
        font.family: raiz.alvo.font.family
        font.pointSize: raiz.alvo.font.pointSize * (raiz.escala >= 1.3 ? 0.78 : 0.85)
        font.weight: 500
    }
    readonly property real altura: Math.ceil(legenda.y + legenda.implicitHeight + 8)
}
