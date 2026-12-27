// SerraOS — prova das miniaturas: a imagem da janela, pelo mesmo caminho do Plasma (o KWin entrega a janela num
// fluxo do PipeWire). Só existe com o seletor aberto. Arquivo à parte porque o módulo do PipeWire é opcional.
import org.kde.pipewire as PipeWire
import org.kde.taskmanager as TaskManager

PipeWire.PipeWireSourceItem {
    id: imagem
    property string janela
    nodeId: pedido.nodeId
    TaskManager.ScreencastingRequest {
        id: pedido
        uuid: imagem.janela
    }
}
