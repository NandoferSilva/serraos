// SerraOS — controles: o painel Brilho e cor em dois cartões: as barras (monitores e teclado) e, embaixo, luz noturna e tema.
// Mora na área de rolagem, e não dentro dela: o Plasma mede o conteúdo pelo único filho que ele tem ali. Por isso acompanha a rolagem à mão.
import QtQuick
import QtQuick.Layouts
import QtQuick.Templates as T

Traje {
    id: raiz
    readonly property Item rolo: alvo ? alvo.contentItem : null
    readonly property Item coluna: rolo ? roupa.achar(rolo.contentItem, (x) => ("spacing" in x) && ("layoutDirection" in x), 0) : null
    property var itens: []
    readonly property int beira: 8
    z: -1
    anchors.fill: parent
    clip: true
    function ler() { itens = coluna ? [...coluna.children].filter((x) => x instanceof T.ItemDelegate) : [] }
    Connections { target: raiz.coluna; function onChildrenChanged() { raiz.ler() } }
    Component.onCompleted: ler()
    readonly property var barras: itens.filter((x) => ("slider" in x) || String(x).indexOf("KeyboardColor") >= 0)
    readonly property var resto: itens.filter((x) => barras.indexOf(x) < 0)
    function primeiro(l) { for (const x of l) if (x.visible) return x; return null }
    function ultimo(l) { for (let i = l.length - 1; i >= 0; --i) if (l[i].visible) return l[i]; return null }

    Instantiator {
        model: raiz.itens
        delegate: QtObject {
            id: peca
            required property var modelData
            readonly property Item i: modelData
            property Troca e: Troca { de: raiz; target: peca.i ? peca.i.Layout : null; property: "leftMargin"; value: raiz.beira + 4 }
            property Troca d: Troca { de: raiz; target: peca.i ? peca.i.Layout : null; property: "rightMargin"; value: raiz.beira + 4 }
            property Troca c: Troca { de: raiz; target: peca.i ? peca.i.Layout : null; property: "topMargin"; value: peca.i === raiz.primeiro(raiz.barras) ? 9 : peca.i === raiz.primeiro(raiz.resto) ? 13 : 0 }
            property Troca b: Troca { de: raiz; target: peca.i ? peca.i.Layout : null; property: "bottomMargin"; value: peca.i === raiz.ultimo(raiz.resto) ? 10 : 0 }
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
        y: a ? a.y - 6 : 0
        height: b ? b.y + b.height + 6 - y : 0
    }
    Item {
        y: raiz.rolo ? -raiz.rolo.contentY : 0
        width: raiz.width
        Grupo { lista: raiz.barras }
        Grupo { lista: raiz.resto }
        Repeater {                           // um traço entre dois itens do mesmo cartão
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
}
