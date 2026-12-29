// SerraOS — avisos (prova): não aparece no topo. Espera a bandeja criar o miniaplicativo de notificações do Plasma, porque as peças dele só
// existem depois disso, e então põe o conteúdo do SerraOS nos avisos e no histórico. Sem uma peça, tudo segue nativo.
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore

PlasmoidItem {
    id: raiz
    Plasmoid.status: PlasmaCore.Types.HiddenStatus
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    LoggingCategory { id: diario; name: "serraos.avisos"; defaultLogLevel: LoggingCategory.Warning }

    property Item bandeja: null
    property Item serraos: null                  // org.serraos.bandeja: é ela quem acerta a altura do painel
    Timer {
        interval: 60
        repeat: true
        property int tentativas: 0
        running: (raiz.bandeja === null || raiz.serraos === null) && tentativas < 300      // só até o topo terminar de montar
        onTriggered: {
            ++tentativas
            let p = raiz.parent
            while (p && !(p instanceof GridLayout)) p = p.parent
            for (const f of p ? p.children : []) {
                const id = f.applet && f.applet.plasmoid ? f.applet.plasmoid.pluginName : ""
                if (id === "org.kde.plasma.systemtray") raiz.bandeja = f.applet
                if (id === "org.serraos.bandeja") raiz.serraos = f.applet
            }
            if (tentativas === 300 && !raiz.bandeja) console.warn(diario, "serraos-avisos: não achei a bandeja; tudo continua nativo")
        }
    }
    Instantiator {
        active: raiz.bandeja !== null
        model: active ? raiz.bandeja.plasmoid.systemTrayModel : null
        delegate: QtObject {
            required property var model
            readonly property var mini: model.itemId === "org.kde.plasma.notifications" ? (model.applet ?? null) : null
            onMiniChanged: if (mini) carga.mini = mini
            Component.onCompleted: if (mini) carga.mini = mini
        }
    }
    Loader {
        id: carga
        property var mini: null
        active: mini !== null
        source: active ? Qt.resolvedUrl("Avisos.qml") : ""
        onStatusChanged: if (status === Loader.Error) console.warn(diario, "serraos-avisos: sem as peças do Plasma ou do SerraOS; avisos e histórico continuam nativos")
        Binding { target: carga.item; property: "mini"; value: carga.mini }
        Binding { target: carga.item; property: "serraos"; value: raiz.serraos }
    }
    Component.onDestruction: if (carga.item) carga.item.sair()
}
