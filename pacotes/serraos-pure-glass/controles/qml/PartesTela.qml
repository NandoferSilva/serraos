// SerraOS — controles: Configurações da tela em dois cartões: a disposição das telas e o modo de apresentação. Os cartões moram no vazio que o
// Plasma deixa no fim da coluna: postos na própria coluna, virariam mais um item dela.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import QtQuick.Templates as T

Traje {
    id: raiz
    readonly property Item painel: roupa.painel
    readonly property Item disposicao: painel ? painel.children[0] : null
    readonly property Item apresentacao: painel ? painel.children[1] : null
    readonly property Item titulo: disposicao && ("level" in disposicao.children[0]) ? disposicao.children[0] : null
    readonly property Item fila: disposicao && disposicao.children.length > 2 && ("buttonSize" in disposicao.children[1]) ? disposicao.children[1] : null
    readonly property Item aviso: fila && ("text" in disposicao.children[2]) ? disposicao.children[2] : null      // a explicação do Plasma para uma tela só
    readonly property Item chave: apresentacao ? [...apresentacao.children].find((x) => x instanceof T.Switch) ?? null : null
    readonly property int beira: 8

    // Uma tela: cinco botões que não servem dão lugar a uma orientação. Quem decide é o Plasma: é a mesma condição que mostra a explicação dele
    readonly property bool unica: aviso !== null && disposicao.state !== ""
    readonly property int contagem: { const a = roupa.applet; return a && a.plasmoid && a.plasmoid.connectedOutputCount !== undefined ? a.plasmoid.connectedOutputCount : -1 }
    Troca { de: raiz; target: raiz.unica ? raiz.fila : null; property: "visible"; value: false }
    Encobre { de: raiz; target: raiz.unica ? raiz.aviso : null }      // continua lá para o leitor de tela
    Troca { de: raiz; target: raiz.unica ? raiz.aviso.Layout : null; property: "minimumHeight"; value: orienta.height }
    Troca { de: raiz; target: raiz.unica ? raiz.aviso.Layout : null; property: "maximumHeight"; value: orienta.height }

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
    Troca { de: raiz; target: raiz.chave ? raiz.titulo : null; property: "font.pointSize"; value: raiz.chave ? raiz.chave.font.pointSize : 10 }      // como os títulos de grupo dos outros painéis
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

    // A segunda tela saiu com o teclado num dos cinco comandos: ele passa para a chave, que continua ali
    property bool naFila: false
    property bool peloTeclado: false
    Connections {
        target: raiz.fila ? raiz.fila.Window.window : null
        ignoreUnknownSignals: true
        function onActiveFocusItemChanged() {
            const f = raiz.fila.Window.window.activeFocusItem
            if (f instanceof T.Button && f.parent === raiz.fila) { raiz.naFila = true; raiz.peloTeclado = f.visualFocus }
            else if (f instanceof T.Control && raiz.fila.enabled) raiz.naFila = false
        }
    }
    onUnicaChanged: if (unica && naFila && chave) { naFila = false; chave.forceActiveFocus(peloTeclado ? Qt.TabFocusReason : Qt.OtherFocusReason) }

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

    Item {
        id: orienta
        visible: raiz.unica
        x: raiz.disposicao ? raiz.disposicao.x - raiz.alvo.x : 0
        y: raiz.unica ? raiz.disposicao.y + raiz.aviso.y - raiz.alvo.y : 0
        width: raiz.disposicao ? raiz.disposicao.width : 0
        height: Math.max(monitor.height, textos.implicitHeight) + 6
        Image {
            id: monitor
            x: 2
            anchors.verticalCenter: parent.verticalCenter
            width: 84; height: 63
            source: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 75' fill='none' stroke='" + raiz.hex(raiz.cores.acaoLida) + "' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'><rect x='3' y='4' width='94' height='54' rx='6'/><path d='M49.8 58v11m-17 1h34'/><path d='M10 49 35 23l12 14 7-8 24 22H10Z' fill='" + raiz.hex(raiz.cores.acaoLida) + "' stroke='none' opacity='.12'/><path d='M11 48 35 23l12 14m-8 9 15-17 21 20M68 41l7-7 14 14' stroke-width='2'/><circle cx='69' cy='18' r='5.5' fill='" + raiz.hex(raiz.cores.acaoLida) + "' stroke='none' opacity='.9'/></svg>"
            sourceSize: Qt.size(Math.ceil(width * Screen.devicePixelRatio), Math.ceil(height * Screen.devicePixelRatio))
        }
        Column {
            id: textos
            anchors.left: monitor.right; anchors.leftMargin: 17
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            spacing: 3
            Text {
                width: parent.width
                visible: raiz.contagem === 1           // sem a conta do KScreen, não se afirma quantas são
                text: "Uma tela conectada"
                wrapMode: Text.Wrap
                color: raiz.cores.texto
                font.family: raiz.aviso ? raiz.aviso.font.family : ""
                font.pointSize: raiz.chave ? raiz.chave.font.pointSize * 1.08 : 10
                font.weight: 580
            }
            Text {
                width: parent.width
                text: raiz.contagem === 1 ? "Conecte outra tela para escolher como distribuir a imagem." : raiz.aviso ? raiz.aviso.text : ""
                wrapMode: Text.Wrap
                color: raiz.cores.apoioLido
                font.family: raiz.aviso ? raiz.aviso.font.family : ""
                font.pointSize: raiz.chave ? raiz.chave.font.pointSize * 0.92 : 9
            }
        }
    }
}
