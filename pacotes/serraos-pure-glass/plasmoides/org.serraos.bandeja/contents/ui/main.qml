// SerraOS — bandeja do topo (0.7.6): liga a moldura do SerraOS à janela da bandeja nativa e o painel de mídia do
// SerraOS ao miniaplicativo nativo de mídia. Não aparece no topo. Nada do KDE é editado, e nenhum serviço é repetido:
// o que faltar deixa a parte correspondente como o Plasma a desenha.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.serraos.bandeja
import org.serraos.topo

PlasmoidItem {
    id: raiz
    Plasmoid.status: PlasmaCore.Types.HiddenStatus
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }

    LoggingCategory { id: diario; name: "serraos.bandeja"; defaultLogLevel: LoggingCategory.Warning }

    property Item bandeja: null
    Timer {
        interval: 60
        repeat: true
        property int tentativas: 0
        running: raiz.bandeja === null && tentativas < 300      // só até o topo terminar de montar
        onTriggered: {
            ++tentativas
            let p = raiz.parent
            while (p && !(p instanceof GridLayout)) p = p.parent
            for (const f of p ? p.children : [])
                if (f.applet && f.applet.plasmoid && f.applet.plasmoid.pluginName === "org.kde.plasma.systemtray") raiz.bandeja = f.applet
            if (tentativas === 300 && !raiz.bandeja) console.warn(diario, "serraos-bandeja: não achei a bandeja; tudo continua nativo")
        }
    }

    Moldura {
        id: moldura
        bandeja: raiz.bandeja
        areaUtil: raiz.availableScreenRect
        registro: diario
    }
    // fora da bandeja: o mesmo nível da Central de Aparência, pelo nome do estilo do Plasma
    Estilo { nivel: Vidro.nivel }
    Midias {
        bandeja: raiz.bandeja
        registro: diario
    }
    // a previsão do tempo, no mesmo caminho. Num arquivo à parte: se faltar uma peça, fica a do Plasma
    Loader {
        id: previsoes
        source: Qt.resolvedUrl("Previsoes.qml")
        onStatusChanged: if (status === Loader.Error) console.warn(diario, "serraos-bandeja: sem a previsão do SerraOS; fica a do Plasma")
        onLoaded: { item.registro = diario; item.bandeja = Qt.binding(() => raiz.bandeja) }
    }
    // e os indicadores no meio da tela (volume, brilho, microfone)
    Loader {
        source: Qt.resolvedUrl("Indicadores.qml")
        onStatusChanged: if (status === Loader.Error) console.warn(diario, "serraos-bandeja: sem os indicadores do SerraOS; ficam os do Plasma")
    }
    // e os avisos com o histórico
    Loader {
        id: avisos
        source: Qt.resolvedUrl("Avisos.qml")
        onStatusChanged: if (status === Loader.Error) console.warn(diario, "serraos-bandeja: sem os avisos do SerraOS; ficam os do Plasma")
        Binding { target: avisos.item; property: "bandeja"; value: raiz.bandeja }
        Binding { target: avisos.item; property: "serraos"; value: raiz }
    }
    // e os controles dos painéis nativos com o desenho da Central de Controle
    Loader {
        id: controles
        source: Qt.resolvedUrl("PainelControles.qml")
        onStatusChanged: if (status === Loader.Error) console.warn(diario, "serraos-bandeja: sem os controles do SerraOS; ficam os do Plasma")
        Binding { target: controles.item; property: "bandeja"; value: raiz.bandeja }
        Binding { target: controles.item; property: "moldura"; value: moldura }
    }
    // e as dicas dos ícones, que se calam com um painel aberto
    Loader {
        id: dicas
        source: Qt.resolvedUrl("Dicas.qml")
        onStatusChanged: if (status === Loader.Error) console.warn(diario, "serraos-bandeja: as dicas dos ícones ficam como as do Plasma")
        Binding { target: dicas.item; property: "bandeja"; value: raiz.bandeja }
    }
    Component.onDestruction: { if (dicas.item) dicas.item.sair(); if (avisos.item) avisos.item.sair(); if (controles.item) controles.item.sair() }
}
