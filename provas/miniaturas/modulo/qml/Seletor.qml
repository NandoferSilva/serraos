// SerraOS — prova das miniaturas: o seletor inteiro (modo "completo"). O modelo é o do próprio gerenciador de
// tarefas; ativar, fechar e o menu são pedidos feitos a ele, pela posição no modelo.
import QtQuick
import QtQuick.Window
import QtQml.Models
import org.kde.plasma.components as PlasmaComponents
import org.serraos.painel

Item {
    id: raiz
    property Item delegado                   // o Loader nativo: grupo, janelas, título, estado
    property Cores cores
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    property int sobraBaixo: 52
    property int sobraLado: 40
    readonly property int sobraCima: 20

    readonly property Item tarefa: delegado ? delegado.parentTask : null
    readonly property var gerente: tarefa ? tarefa.tasksRoot : null
    readonly property var modelo: gerente ? gerente.tasksModel : null
    readonly property bool grupo: delegado ? delegado.isGroup : false
    readonly property int quantas: grupo ? filhos.count : 1
    property int escolhida: -1

    readonly property real margem: 6 * escala
    readonly property real larguraDaMiniatura: 213 * escala
    readonly property real alturaDaMiniatura: 162 * escala
    readonly property real larguraTotal: quantas * larguraDaMiniatura + (quantas - 1) * 3 * escala
    readonly property real larguraMaxima: Screen.width - 24
    // a janela inteira, com a folga do estilo (4 px de cada lado), tem de caber na tela, ou o KWin a empurra de lado
    readonly property int lado: Math.max(0, Math.min(sobraLado, Math.floor((Screen.width - 8 - Math.min(larguraMaxima, larguraTotal + 2 * margem)) / 2)))
    readonly property bool sobra: larguraTotal + 2 * margem > larguraMaxima
    readonly property rect cartao: Qt.rect(cartaoItem.x, cartaoItem.y, cartaoItem.width, cartaoItem.height)

    implicitWidth: Math.ceil(Math.min(larguraMaxima, larguraTotal + 2 * margem)) + 2 * lado
    implicitHeight: Math.ceil(alturaDaMiniatura + 2 * margem + (sobra ? 8 * escala : 0)) + sobraCima + sobraBaixo

    // ---- ações, todas do gerenciador de tarefas do Plasma
    function indice(i) { return grupo ? modelo.makeModelIndex(delegado.rootIndex.row, i) : delegado.rootIndex }
    function ativar(i) {
        const t = tarefa
        modelo.requestActivate(indice(i))
        gerente.cancelHighlightWindows()
        t.hideImmediately()
    }
    function fechar(i) {
        gerente.cancelHighlightWindows()
        modelo.requestClose(indice(i))
    }
    function menu(i) { gerente.createContextMenu(tarefa, indice(i)).show() }

    function irPara(i) {
        escolhida = Math.max(0, Math.min(quantas - 1, i))
        lista.positionViewAtIndex(escolhida, ListView.Contain)
        return true
    }
    function mover(n) { return irPara(escolhida < 0 ? (n > 0 ? 0 : quantas - 1) : escolhida + n) }
    function ativarEscolhida() {
        if (escolhida < 0 || escolhida >= quantas) return false
        ativar(escolhida)
        return true
    }
    onQuantasChanged: if (escolhida >= quantas) escolhida = quantas - 1

    Item {
        id: cartaoItem
        x: Math.round((parent.width - width) / 2)
        y: parent.height - raiz.sobraBaixo - height
        width: raiz.implicitWidth - 2 * raiz.lado
        height: raiz.implicitHeight - raiz.sobraCima - raiz.sobraBaixo

        Material {
            anchors.fill: parent
            raio: 20 * raiz.escala
            cores: raiz.cores
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
        }
        DelegateModel {
            id: filhos
            model: raiz.grupo ? raiz.modelo : null
            rootIndex: raiz.grupo ? raiz.delegado.rootIndex : undefined
            delegate: Miniatura {
                id: filha
                required property int index
                required property var model
                cores: raiz.cores
                escala: raiz.escala
                completo: model.display || ""
                aplicativo: raiz.delegado.appName
                icone: model.decoration
                janela: model.WinIdList && model.WinIdList.length > 0 ? String(model.WinIdList[0]) : ""
                pronta: model.IsMapped !== false
                minimizada: model.IsMinimized === true
                escolhida: raiz.escolhida === index
                onAtivada: raiz.ativar(index)
                onFechada: raiz.fechar(index)
                onMenuPedido: raiz.menu(index)
                onApontada: (sim) => raiz.gerente.windowsHovered([janela], sim)
            }
        }
        ListView {
            id: lista
            visible: raiz.grupo
            x: raiz.margem
            y: raiz.margem
            width: parent.width - 2 * raiz.margem
            height: raiz.alturaDaMiniatura
            orientation: ListView.Horizontal
            spacing: 3 * raiz.escala
            clip: raiz.sobra
            interactive: raiz.sobra
            boundsBehavior: Flickable.StopAtBounds
            model: filhos
            Component.onCompleted: if (raiz.sobra && raiz.tarefa.model.IsActive) {
                positionViewAtIndex(raiz.modelo.activeTask.row, ListView.Center)      // a janela ativa à vista, como no nativo
            }
            PlasmaComponents.ScrollBar.horizontal: PlasmaComponents.ScrollBar {
                parent: cartaoItem
                x: lista.x + 14
                width: lista.width - 28
                y: cartaoItem.height - height - 1
                visible: raiz.sobra
            }
            WheelHandler {
                enabled: raiz.sobra
                acceptedDevices: PointerDevice.Mouse | PointerDevice.TouchPad
                onWheel: (e) => {
                    const d = e.angleDelta.y || e.angleDelta.x
                    lista.contentX = Math.max(0, Math.min(lista.contentWidth - lista.width, lista.contentX - d))
                }
            }
        }
        Loader {
            active: !raiz.grupo && raiz.delegado !== null
            x: raiz.margem
            y: raiz.margem
            sourceComponent: Miniatura {
                cores: raiz.cores
                escala: raiz.escala
                completo: raiz.delegado.display
                aplicativo: raiz.delegado.appName
                icone: raiz.delegado.icon
                janela: raiz.delegado.windows.length > 0 ? String(raiz.delegado.windows[0]) : ""
                pronta: raiz.delegado.isReadyForPainting
                minimizada: raiz.delegado.isMinimized
                onAtivada: raiz.ativar(0)
                onFechada: raiz.fechar(0)
                onMenuPedido: raiz.menu(0)
                onApontada: (sim) => raiz.gerente.windowsHovered([janela], sim)
            }
        }
    }
}
