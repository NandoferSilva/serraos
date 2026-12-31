// SerraOS — controles: título de um grupo, sem o traço ao lado.
import QtQuick

Traje {
    id: raiz
    readonly property Item titulo: roupa.texto(alvo.contentItem)
    readonly property Item traco: roupa.achar(alvo.contentItem, (x) => x.elementId === "horizontal-line", 4)
    Encobre { de: raiz; target: raiz.traco }
    Troca { de: raiz; target: raiz.titulo; property: "opacity"; value: 1 }
    Troca { de: raiz; target: raiz.titulo; property: "color"; value: raiz.cores.apoioLido }
    Troca { de: raiz; target: raiz.titulo; property: "font.weight"; value: 650 }
    property bool recuada: false             // nas listas de aparelhos e de redes, o cartão começa na borda do título
    Troca { de: raiz; target: raiz.recuada ? raiz.alvo : null; property: "leftPadding"; value: 12 }
}
