// SerraOS — controles: o painel Brilho e cor em dois cartões: as barras (monitores e teclado) e, embaixo, luz noturna e tema.
import QtQuick
import QtQuick.Layouts
import QtQuick.Templates as T

Traje {
    id: raiz
    property Item painel: null
    readonly property Item coluna: roupa.achar(alvo, (x) => x !== raiz && ("spacing" in x), 0)
    property var itens: []
    readonly property int beira: 8
    z: -1
    anchors.fill: parent
    function ler() { itens = coluna ? [...coluna.children].filter((x) => x instanceof T.ItemDelegate) : [] }
    Connections { target: raiz.coluna; function onChildrenChanged() { raiz.ler() } }
    Component.onCompleted: ler()
    readonly property var barras: itens.filter((x) => ("slider" in x) || ("type" in x) || String(x).indexOf("KeyboardColor") >= 0)
    readonly property var resto: itens.filter((x) => barras.indexOf(x) < 0)
    function primeiro(l) { for (const x of l) if (x.visible) return x; return null }
    function ultimo(l) { for (let i = l.length - 1; i >= 0; --i) if (l[i].visible) return l[i]; return null }

    Instantiator {
        model: raiz.itens
        delegate: QtObject {
            id: peca
            required property var modelData
            property Binding e: Binding { target: peca.modelData.Layout; property: "leftMargin"; value: raiz.beira + 4; when: raiz.ligado; restoreMode: Binding.RestoreBindingOrValue }
            property Binding d: Binding { target: peca.modelData.Layout; property: "rightMargin"; value: raiz.beira + 4; when: raiz.ligado; restoreMode: Binding.RestoreBindingOrValue }
            property Binding c: Binding { target: peca.modelData.Layout; property: "topMargin"; when: raiz.ligado; restoreMode: Binding.RestoreBindingOrValue
                value: peca.modelData === raiz.primeiro(raiz.barras) ? 14 : peca.modelData === raiz.primeiro(raiz.resto) ? 14 : 0 }
            property Binding b: Binding { target: peca.modelData.Layout; property: "bottomMargin"; when: raiz.ligado; restoreMode: Binding.RestoreBindingOrValue
                value: peca.modelData === raiz.ultimo(raiz.resto) ? 12 : 0 }
        }
    }
    component Grupo: Cartela {
        property var lista: []
        readonly property Item a: raiz.primeiro(lista)
        readonly property Item b: raiz.ultimo(lista)
        roupa: raiz.roupa
        visible: raiz.ligado && a !== null
        x: raiz.beira
        width: raiz.width - 2 * raiz.beira
        y: a ? a.y - 5 : 0
        height: b ? b.y + b.height + 5 - y : 0
    }
    Grupo { lista: raiz.barras }
    Grupo { id: g2; lista: raiz.resto }
    Repeater {                               // um traço entre dois itens do mesmo cartão
        model: raiz.itens
        Rectangle {
            required property var modelData
            readonly property var lista: raiz.barras.indexOf(modelData) >= 0 ? raiz.barras : raiz.resto
            visible: modelData.visible && modelData !== raiz.primeiro(lista)
            x: raiz.beira + 12
            y: modelData.y - Math.ceil((raiz.coluna ? raiz.coluna.spacing : 8) / 2)
            width: raiz.width - 2 * x
            height: 1
            color: raiz.cores.linha
        }
    }
}
