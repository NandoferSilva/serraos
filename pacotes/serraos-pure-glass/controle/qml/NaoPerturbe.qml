// SerraOS — Central de Controle (0.7): círculo com traço (r2a) no lugar do sino cortado que a bandeja nativa mostra com o
// Não perturbe ligado. O item nativo continua lá, com a posição (o Plasma já o põe no começo da
// bandeja), o clique e a dica dele: só o desenho muda. Nada de segundo indicador. Se a leitura do
// estado não for válida, o desenho nativo aparece como sempre.
import QtQuick
import QtQuick.Window

Item {
    id: raiz
    property Item icone: null            // Kirigami.Icon nativo (sino cortado)
    property bool ativo: false
    property color cor: "white"
    property bool corEscura: false
    property real escala: 1

    // o Plasma anima "scale" e "opacity" do ícone; a transformação é à parte e não briga com ele
    Scale { id: sumir; xScale: raiz.ativo ? 0 : 1; yScale: raiz.ativo ? 0 : 1 }
    onIconeChanged: if (icone) icone.transform = [sumir]
    Component.onCompleted: if (icone) icone.transform = [sumir]
    Component.onDestruction: {
        try { if (icone) icone.transform = [] } catch (e) {}
    }

    x: icone ? icone.x : 0
    y: icone ? icone.y : 0
    width: icone ? icone.width : 0
    height: icone ? icone.height : 0
    visible: ativo && icone !== null && icone.visible
    opacity: icone ? icone.opacity : 0
    Glifo7 {
        // 18 px alinhados ao pixel; o traço dá na tela o mesmo peso dos vizinhos (1,665 ou 1,935 px)
        nome: "naoPerturbe"
        cor: raiz.cor
        tamanho: Math.round(20 * raiz.escala)
        traco: (raiz.corEscura ? 1.935 : 1.665) * 24 / 20
        x: Math.round((parent.width - width) / 2)
        y: Math.round((parent.height - height) / 2)
    }
}
