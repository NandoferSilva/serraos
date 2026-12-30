// SerraOS — controles da bandeja (prova): não aparece no topo. Acha a bandeja do Plasma e a do SerraOS e entrega as duas ao módulo.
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
    property Item bandeja: null
    property Item serraos: null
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
            if (tentativas === 300 && !raiz.bandeja) console.warn("serraos-controles: não achei a bandeja; tudo continua nativo")
        }
    }
    Loader {
        id: carga
        active: raiz.bandeja !== null
        source: active ? Qt.resolvedUrl("Ligados.qml") : ""
        onStatusChanged: if (status === Loader.Error) console.warn("serraos-controles: sem as peças do SerraOS; os painéis continuam nativos")
        Binding { target: carga.item; property: "bandeja"; value: raiz.bandeja; when: carga.item !== null }
        Binding { target: carga.item; property: "serraos"; value: raiz.serraos; when: carga.item !== null }
    }
    Component.onDestruction: if (carga.item) carga.item.sair()
}
