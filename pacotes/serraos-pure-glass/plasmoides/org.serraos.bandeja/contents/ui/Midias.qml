// SerraOS — bandeja do topo (0.7.6): põe o painel de mídia do SerraOS no miniaplicativo nativo, antes de o Plasma criar o painel dele.
// O miniaplicativo nasce e morre com os tocadores (ativação pelo D-Bus): cada nova instância é ligada uma vez. Se o
// painel nativo dessa instância já existe, ele fica, até a próxima.
import QtQuick

Item {
    id: midias
    visible: false
    property Item bandeja: null
    property var registro
    property Item atual: null
    property var original: null
    readonly property Component nosso: Qt.createComponent("PainelMidia.qml")

    Instantiator {
        active: midias.bandeja !== null
        model: active ? midias.bandeja.plasmoid.systemTrayModel : null
        delegate: QtObject {
            required property var model
            readonly property var mini: model.itemId === "org.kde.plasma.mediacontroller" ? (model.applet ?? null) : null
            onMiniChanged: if (mini) midias.ligar(mini)
            Component.onCompleted: if (mini) midias.ligar(mini)
        }
    }
    function modeloDe(mini) {           // a lista de tocadores do próprio miniaplicativo: a escolha da fonte é a mesma do ícone
        for (const r of mini.resources) if (r && ("currentPlayer" in r) && ("currentIndex" in r)) return r
        return null
    }
    function ligar(mini) {
        if (mini === atual) return
        if (nosso.status !== Component.Ready) { console.warn(registro, "serraos-bandeja: painel de mídia não carregou; fica o nativo:", nosso.errorString()); return }
        if (!("fullRepresentation" in mini) || !("fullRepresentationItem" in mini) || !("track" in mini) || !("expanded" in mini) || !modeloDe(mini)) {
            console.warn(registro, "serraos-bandeja: o miniaplicativo de mídia mudou; fica o painel nativo"); return
        }
        if (mini.fullRepresentationItem) { console.debug(registro, "serraos-bandeja: mídia já criada pelo Plasma; fica o nativo até a próxima"); return }
        original = mini.fullRepresentation
        atual = mini
        mini.fullRepresentation = nosso
        console.debug(registro, "serraos-bandeja: mídia ligada a uma nova instância")
    }
    Connections {
        target: midias.atual
        ignoreUnknownSignals: true
        function onFullRepresentationItemChanged() {
            const i = midias.atual.fullRepresentationItem
            if (i && i.objectName === "serraos-midia") { i.modelo = midias.modeloDe(midias.atual); i.app = midias.atual }
        }
    }
    Component.onDestruction: if (atual && original && !atual.fullRepresentationItem) atual.fullRepresentation = original
}
