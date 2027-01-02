// SerraOS — controles: botões. Só com símbolo: fundo discreto ao passar. Com texto: a ação em destaque, sem caixa.
import QtQuick
import QtQuick.Templates as T

Traje {
    id: raiz
    anchors.fill: parent
    z: -1
    property bool emDestaque: comTexto
    readonly property bool comTexto: alvo !== null && alvo.text !== "" && alvo.display !== T.AbstractButton.IconOnly
    readonly property bool cheio: alvo !== null && !alvo.flat
    readonly property Item escrita: comTexto && alvo ? roupa.texto(alvo.contentItem) : null
    readonly property Item simbolo: alvo ? roupa.icone(alvo.contentItem) : null
    property bool noVidro: false             // fora dos cartões
    readonly property color tinta: cheio ? cores.acaoNoBotao : alvo.checked ? cores.destaqueSinal : noVidro ? cores.acaoNoVidro : cores.acaoLida
    property bool fundo: false               // um desenho fino por cima pede o botão mais escuro, no tema escuro
    readonly property color base: fundo && cores.escuro ? cores.rgba(2, 12, 22, 255 * 0.24) : cores.fundoDoBotao
    property bool daUnidade: false           // "Abrir com...", numa unidade: o símbolo é o do aplicativo, em cores, e a linha começa onde começa o nome
    Troca { de: raiz; target: raiz.daUnidade ? raiz.alvo : null; property: "leftPadding"; value: 12 }
    Encobre { de: raiz; target: raiz.alvo.background }
    Troca { de: raiz; target: raiz.emDestaque ? raiz.escrita : null; property: "color"; value: raiz.tinta }
    Troca { de: raiz; target: raiz.emDestaque ? raiz.escrita : null; property: "font.weight"; value: 590 }
    Troca { de: raiz; target: raiz.emDestaque && !raiz.daUnidade ? raiz.simbolo : null; property: "color"; value: raiz.tinta }
    Troca { de: raiz; target: raiz.emDestaque && !raiz.daUnidade ? raiz.simbolo : null; property: "isMask"; value: true }
    Rectangle {
        anchors.fill: parent
        radius: Math.min(9, height / 2)
        opacity: raiz.alvo.enabled ? 1 : 0.5
        color: raiz.alvo.down ? raiz.cores.trilho : raiz.cheio ? raiz.base : raiz.alvo.checked || (raiz.alvo.enabled && raiz.alvo.hovered) ? raiz.cores.sobre : "transparent"
        Rectangle {                           // no botão de fundo próprio, o ponteiro ainda precisa aparecer
            anchors.fill: parent; radius: parent.radius; color: raiz.cores.sobre
            visible: (raiz.cheio || raiz.alvo.checked) && raiz.alvo.enabled && raiz.alvo.hovered && !raiz.alvo.down
        }
    }
    Anel { cores: raiz.cores; anchors.fill: parent; radius: Math.min(9, height / 2); visible: raiz.alvo.visualFocus }
}
