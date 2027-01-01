// SerraOS — controles: Configurações da tela em dois cartões: a disposição das telas e o modo de apresentação. Os cartões moram no vazio que o
// Plasma deixa no fim da coluna: postos na própria coluna, virariam mais um item dela.
import QtQuick
import QtQuick.Layouts
import QtQuick.Templates as T

Traje {
    id: raiz
    readonly property Item painel: roupa.painel
    readonly property Item disposicao: painel ? painel.children[0] : null
    readonly property Item apresentacao: painel ? painel.children[1] : null
    readonly property Item titulo: disposicao && ("level" in disposicao.children[0]) ? disposicao.children[0] : null
    readonly property int beira: 8
    Troca { de: raiz; target: raiz.alvo; property: "z"; value: -1 }
    Troca { de: raiz; target: raiz.disposicao ? raiz.disposicao.Layout : null; property: "leftMargin"; value: 20 }
    Troca { de: raiz; target: raiz.disposicao ? raiz.disposicao.Layout : null; property: "rightMargin"; value: 20 }
    Troca { de: raiz; target: raiz.disposicao ? raiz.disposicao.Layout : null; property: "topMargin"; value: 16 }
    Troca { de: raiz; target: raiz.apresentacao ? raiz.apresentacao.Layout : null; property: "leftMargin"; value: 20 }
    Troca { de: raiz; target: raiz.apresentacao ? raiz.apresentacao.Layout : null; property: "rightMargin"; value: 20 }
    Troca { de: raiz; target: raiz.apresentacao ? raiz.apresentacao.Layout : null; property: "topMargin"; value: 32 }
    Troca { de: raiz; target: raiz.apresentacao ? raiz.apresentacao.Layout : null; property: "bottomMargin"; value: 21 }
    Troca { de: raiz; target: raiz.titulo; property: "color"; value: raiz.cores.apoioLido }
    Troca { de: raiz; target: raiz.titulo; property: "font.weight"; value: 650 }
    // com a chave à direita, o que o Plasma recuava para caber embaixo dela volta à borda do texto
    Repeater {
        model: raiz.apresentacao ? [...raiz.apresentacao.children].filter((x) => !(x instanceof T.Switch)) : []
        Item {
            id: peca
            required property var modelData
            Troca { de: raiz; target: peca.modelData ? peca.modelData.Layout : null; property: "leftMargin"; value: 0 }
            Troca { de: raiz; target: peca.modelData ? peca.modelData.Layout : null; property: "rightMargin"; value: 48 }
            Troca { de: raiz; target: peca.modelData && ("iconSource" in peca.modelData) && peca.modelData.text === "" ? peca.modelData : null; property: "visible"; value: false }      // o aviso sem texto, que ocupa uma linha
        }
    }
    component Grupo: Cartela {
        property Item dono: null
        roupa: raiz.roupa
        visible: raiz.ligado && dono !== null && dono.visible
        x: raiz.beira - raiz.alvo.x
        y: dono ? dono.y - raiz.alvo.y - 11 : 0
        width: raiz.painel ? raiz.painel.width - 2 * raiz.beira : 0
        height: dono ? dono.height + 22 : 0
    }
    Grupo { dono: raiz.disposicao }
    Grupo { dono: raiz.apresentacao }
}
