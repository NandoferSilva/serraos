// SerraOS — controles: o painel Volume do áudio em cartões, um para as saídas e outro para as entradas. As listas são as nativas; aqui só mudam
// as margens da coluna que as segura, por ligações que se desfazem ao sair.
import QtQuick
import QtQuick.Layouts

Traje {
    id: raiz
    property Item vista: null
    readonly property Item coluna: roupa.achar(alvo, (x) => x !== raiz && ("spacing" in x) && x.children.length >= 5, 0)
    readonly property Item titulo1: coluna ? coluna.children[0] : null
    readonly property Item lista1: coluna ? coluna.children[1] : null
    readonly property Item traco: coluna ? coluna.children[2] : null
    readonly property Item titulo2: coluna ? coluna.children[3] : null
    readonly property Item lista2: coluna ? coluna.children[4] : null
    readonly property bool dois: lista1 !== null && lista2 !== null && lista1.visible && lista2.visible
    readonly property int beira: 8           // do cartão até a borda útil do painel
    readonly property int vao: 10            // entre cartões
    readonly property int folga: 5           // do cartão até a lista
    z: -1
    anchors.fill: parent

    Troca { de: raiz; target: raiz.coluna; property: "x"; value: raiz.beira }
    Troca { de: raiz; target: raiz.coluna; property: "width"; value: raiz.width - 2 * raiz.beira }
    Troca { de: raiz; target: raiz.traco; property: "visible"; value: false }
    Troca { de: raiz; target: raiz.titulo1; property: "topPadding"; value: 9 }
    Troca { de: raiz; target: raiz.titulo2; property: "topPadding"; value: 9 }
    Troca { de: raiz; target: raiz.titulo1; property: "leftPadding"; value: 12 }
    Troca { de: raiz; target: raiz.titulo2; property: "leftPadding"; value: 12 }
    Troca { de: raiz; target: raiz.titulo1 ? raiz.titulo1.Layout : null; property: "topMargin"; value: raiz.vao }
    Troca { de: raiz; target: raiz.lista1 ? raiz.lista1.Layout : null; property: "topMargin"; value: raiz.titulo1.visible ? 0 : raiz.vao + raiz.folga }
    Troca { de: raiz; target: raiz.lista1 ? raiz.lista1.Layout : null; property: "bottomMargin"; value: raiz.folga }
    Troca { de: raiz; target: raiz.titulo2 ? raiz.titulo2.Layout : null; property: "topMargin"; value: raiz.vao }
    Troca { de: raiz; target: raiz.lista2 ? raiz.lista2.Layout : null; property: "topMargin"; value: raiz.titulo2.visible ? 0 : raiz.vao + raiz.folga }
    Troca { de: raiz; target: raiz.lista2 ? raiz.lista2.Layout : null; property: "bottomMargin"; value: raiz.folga }
    component Grupo: Cartela {
        property Item titulo
        property Item lista
        readonly property real cima: titulo && titulo.visible ? titulo.y : lista ? lista.y - raiz.folga : 0
        roupa: raiz.roupa
        visible: raiz.ligado && lista !== null && lista.visible
        x: raiz.beira
        width: raiz.width - 2 * raiz.beira
        y: cima
        height: lista ? lista.y + lista.height + raiz.folga - cima : 0
    }
    Grupo { titulo: raiz.titulo1; lista: raiz.lista1 }
    Grupo { titulo: raiz.titulo2; lista: raiz.lista2 }
}
