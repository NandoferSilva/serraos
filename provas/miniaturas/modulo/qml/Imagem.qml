// SerraOS — prova das miniaturas: a imagem da janela, pelo mesmo caminho do Plasma (o KWin entrega a janela num
// fluxo do PipeWire). Só existe com o seletor aberto. Arquivo à parte porque o módulo do PipeWire é opcional.
// O Plasma desenha o fluxo já reduzido, e o texto fica serrilhado. Aqui ele é desenhado no tamanho dele e reduzido
// pela placa de vídeo com filtro (mipmap).
import QtQuick
import org.kde.pipewire as PipeWire
import org.kde.taskmanager as TaskManager

Item {
    id: imagem
    property string janela
    readonly property bool ready: fluxo.ready
    readonly property size natural: fluxo.streamSize
    readonly property real reducao: natural.width > 0 && natural.height > 0
        ? Math.min(1, width / natural.width, height / natural.height) : 0
    PipeWire.PipeWireSourceItem {
        id: fluxo
        nodeId: pedido.nodeId
        anchors.centerIn: parent
        width: imagem.reducao > 0 ? imagem.natural.width : parent.width
        height: imagem.reducao > 0 ? imagem.natural.height : parent.height
        scale: imagem.reducao > 0 ? imagem.reducao : 1
        layer.enabled: imagem.reducao > 0 && imagem.reducao < 1
        layer.mipmap: true
        layer.smooth: true
    }
    TaskManager.ScreencastingRequest {
        id: pedido
        uuid: imagem.janela
    }
}
