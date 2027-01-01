// SerraOS — controles: um grupo do Gerenciamento de energia (perfil, uma bateria, suspensão) em um cartão só dele. O item nativo segue dono de
// tudo: aqui mudam as folgas, o tamanho do símbolo e a marca do teclado.
import QtQuick
import QtQuick.Layouts
import org.serraos.controle

Traje {
    id: raiz
    anchors.fill: parent
    z: -1
    readonly property Item linha: alvo.contentItem
    readonly property Item simbolo: linha && linha.children.length > 0 ? linha.children[0] : null
    readonly property int lado: escala >= 1.4 ? 32 : 22
    Encobre { de: raiz; target: raiz.alvo.background }
    Troca { de: raiz; target: raiz.alvo; property: "leftPadding"; value: 20 }
    Troca { de: raiz; target: raiz.alvo; property: "rightPadding"; value: 20 }
    Troca { de: raiz; target: raiz.alvo; property: "topPadding"; value: 16 }
    Troca { de: raiz; target: raiz.alvo; property: "bottomPadding"; value: 15 }
    Troca { de: raiz; target: raiz.simbolo ? raiz.simbolo.Layout : null; property: "preferredWidth"; value: raiz.lado }
    Troca { de: raiz; target: raiz.simbolo ? raiz.simbolo.Layout : null; property: "preferredHeight"; value: raiz.lado }
    Troca { de: raiz; target: raiz.simbolo && raiz.simbolo.Layout.rightMargin > 0 ? raiz.simbolo.Layout : null; property: "rightMargin"; value: 12 }
    Troca { de: raiz; target: raiz.linha && ("spacing" in raiz.linha) ? raiz.linha : null; property: "spacing"; value: 12 }
    Item {
        id: cartao
        anchors.fill: parent
        anchors.leftMargin: 8; anchors.rightMargin: 8; anchors.topMargin: 5; anchors.bottomMargin: 5
        Rectangle { anchors.fill: parent; radius: 14; color: raiz.cores.veu; visible: raiz.cores.lidas.veu > 0 }
        Cartao { anchors.fill: parent; cores: raiz.cores }
        Anel { cores: raiz.cores; anchors.fill: parent; radius: 14; visible: raiz.alvo.highlighted }
    }
}
