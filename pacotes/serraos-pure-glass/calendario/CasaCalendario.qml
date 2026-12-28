// SerraOS — calendário do topo: uma casa da grade (dia, mês ou ano). O foco de verdade fica na casa escolhida,
// para o leitor de tela anunciar a data; as outras não entram na ordem do Tab.
import QtQuick

Item {
    id: casa
    property Calendario painel
    property string texto
    property string nome
    property bool escolhida: false
    property bool atual: false
    property bool apagada: false        // dia de outro mês
    property bool fora: false           // antes do ano 1000 ou depois de 9999
    readonly property real e: painel ? painel.escala : 1
    signal acionada()

    enabled: !fora
    activeFocusOnTab: escolhida || activeFocus   // uma só posição da grade no Tab
    Accessible.role: Accessible.Button
    Accessible.name: nome + (atual ? painel && painel.modo === 0 ? ", hoje" : ", atual" : "")
    Accessible.checkable: true
    Accessible.checked: escolhida
    Accessible.focusable: true
    Accessible.focused: activeFocus
    Accessible.onPressAction: casa.acionada()
    // o Tab não chega ao painel: cada parada anota que a navegação é pelo teclado. O resto é tratado nele
    Keys.onPressed: (ev) => { casa.painel.peloTeclado = true; ev.accepted = false }

    Rectangle {                         // atrás de "hoje" sem seleção: o número em destaque continua legível em qualquer fundo
        anchors.fill: parent
        radius: 12 * casa.e
        color: casa.painel.cores.calco
        visible: casa.atual && !casa.escolhida
    }
    Rectangle {
        anchors.fill: parent
        radius: 12 * casa.e
        color: casa.escolhida ? casa.painel.corEscolha : toque.containsMouse ? casa.painel.cores.linha : "transparent"
        border.width: casa.atual && !casa.escolhida ? 1.4 : 0
        border.pixelAligned: false
        border.color: casa.painel.corHoje
    }
    Text {
        anchors.centerIn: parent
        text: casa.texto
        opacity: casa.fora ? 0.45 : 1
        color: casa.escolhida ? casa.painel.corSobreEscolha : casa.atual ? casa.painel.corHoje
             : casa.apagada ? casa.painel.corVizinho : casa.painel.cores.texto
        font.pixelSize: Math.round(14 * casa.e)
        font.weight: casa.escolhida || casa.atual ? 650 : 400
        font.features: { "tnum": 1 }
    }
    Rectangle {
        anchors.fill: parent
        anchors.margins: -3
        radius: 12 * casa.e + 3
        color: "transparent"
        border.width: 2
        border.color: casa.painel.cores.destaque
        visible: casa.activeFocus && casa.painel.peloTeclado
    }
    MouseArea {
        id: toque
        anchors.fill: parent
        hoverEnabled: true
        onPressed: casa.painel.peloTeclado = false
        onClicked: casa.acionada()
    }
}
