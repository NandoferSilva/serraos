// SerraOS — bandeja do topo (0.7.19): põe a previsão do SerraOS no miniaplicativo nativo Previsão do tempo, antes de o Plasma criar o painel dele. Como no
// reprodutor de mídia: o miniaplicativo continua dono da cidade, da fonte, das unidades e das consultas. Se algo nele mudar, fica o painel nativo.
import QtQuick

Item {
    id: previsoes
    visible: false
    property Item bandeja: null
    property var registro
    property Item atual: null
    property Component original: null
    readonly property Component nosso: Qt.createComponent("PainelPrevisao.qml")

    Instantiator {
        active: previsoes.bandeja !== null
        model: active ? previsoes.bandeja.plasmoid.systemTrayModel : null
        delegate: QtObject {
            required property var model
            readonly property var mini: model.itemId === "org.kde.plasma.weather" ? (model.applet ?? null) : null
            onMiniChanged: if (mini) previsoes.ligar(mini)
            Component.onCompleted: if (mini) previsoes.ligar(mini)
        }
    }
    function dadosDe(mini) {            // quem consulta e guarda a previsão, dentro do próprio miniaplicativo
        for (const r of mini.resources) if (r && ("forecast" in r) && ("status" in r)) return r
        return null
    }
    function ligar(mini) {
        if (mini === atual) return
        if (nosso.status !== Component.Ready) { console.warn(registro, "serraos-bandeja: a previsão não carregou; fica a nativa:", nosso.errorString()); return }
        const falta = ["fullRepresentation", "fullRepresentationItem", "weatherPlaceInfo", "displayTemperatureUnit", "displaySpeedUnit", "displayPressureUnit", "displayVisibilityUnit"].filter((x) => !(x in mini))
        if (falta.length || !dadosDe(mini)) { console.warn(registro, "serraos-bandeja: a previsão do Plasma mudou; fica a nativa", falta.join()); return }
        if (mini.fullRepresentationItem) { console.debug(registro, "serraos-bandeja: previsão já criada pelo Plasma; fica a nativa até a próxima"); return }
        original = mini.fullRepresentation
        atual = mini
        mini.fullRepresentation = nosso
        console.debug(registro, "serraos-bandeja: previsão ligada")
    }
    Connections {
        target: previsoes.atual
        ignoreUnknownSignals: true
        function onFullRepresentationItemChanged() {
            const i = previsoes.atual.fullRepresentationItem
            if (i && i.objectName === "serraos-previsao") { i.registro = previsoes.registro; i.nativo = previsoes.original; i.dados = previsoes.dadosDe(previsoes.atual); i.app = previsoes.atual }
        }
    }
    Component.onDestruction: if (atual && original && !atual.fullRepresentationItem) atual.fullRepresentation = original
}
