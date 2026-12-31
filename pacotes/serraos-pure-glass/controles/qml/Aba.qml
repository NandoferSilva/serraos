// SerraOS — controles: uma aba. O fundo é o do trilho (Abas.qml); aqui, só o texto.
import QtQuick

Traje {
    id: raiz
    readonly property Item rotulo: alvo.contentItem && ("label" in alvo.contentItem) ? alvo.contentItem.label : null
    Encobre { de: raiz; target: raiz.alvo.background }
    Troca { de: raiz; target: raiz.rotulo; property: "color"; value: raiz.alvo.checked ? raiz.cores.destaqueSinal : raiz.cores.texto }
    Troca { de: raiz; target: raiz.alvo; property: "font.weight"; value: raiz.alvo.checked ? 630 : 520 }
}
