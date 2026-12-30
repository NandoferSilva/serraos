// SerraOS — controles da bandeja: o mesmo desenho da Central de Controle nos painéis nativos de Volume, Bluetooth, Redes e Brilho e cor.
// O Plasma continua dono de cada painel: nenhum arquivo dele é copiado nem editado, e nada fala com o sistema por fora. Só se veste o painel
// que está aberto; o que não for reconhecido fica como o Plasma desenha.
import QtQuick
import QtQuick.Window

Item {
    id: raiz
    visible: false
    property Item bandeja: null
    property Item serraos: null                  // org.serraos.bandeja: é ela quem acerta a altura do painel
    LoggingCategory { id: diario; name: "serraos.controles"; defaultLogLevel: LoggingCategory.Warning }
    readonly property var alvos: ["org.kde.plasma.volume", "org.kde.plasma.bluetooth", "org.kde.plasma.networkmanagement", "org.kde.plasma.brightness"]
    property bool ligado: true
    readonly property var estado: bandeja && ("systemTrayState" in bandeja) ? bandeja.systemTrayState : null
    readonly property Item ativo: estado ? estado.activeApplet : null
    readonly property Item painel: ativo ? ativo.fullRepresentationItem : null
    property var roupas: ({})

    Component { id: roupaComp; Roupa { } }
    function vestir(qual, painel) {
        const r = roupas[qual]
        if (r && r.painel === painel) return
        if (r) { r.despir(); r.destroy() }
        roupas[qual] = roupaComp.createObject(raiz, { qual: qual, painel: painel, registro: diario })
    }
    function conferir() {
        if (!ligado || !estado) return
        // lidos agora, e não por propriedades: quando uma muda, a outra ainda pode trazer o painel de antes
        const a = estado.activeApplet, qual = a && a.plasmoid ? a.plasmoid.pluginName : "", painel = a ? a.fullRepresentationItem : null
        if (painel && alvos.indexOf(qual) >= 0) try { vestir(qual, painel) } catch (e) { console.warn(diario, "serraos-controles: como vestir", qual, "(" + e + ")") }
        const j = bandeja.hiddenLayout ? bandeja.hiddenLayout.Window.window : null, c = j ? j.mainItem : null
        const cab = c && c.plasmoidContainer && c.plasmoidContainer.parent ? c.plasmoidContainer.parent.children[0] : null
        if (cab) vestir("cabecalho", cab)
    }
    onPainelChanged: conferir()
    onEstadoChanged: conferir()

    // a altura pelo conteúdo, que a bandeja do SerraOS já faz no Volume e no Bluetooth, também em Redes e em Brilho e cor
    readonly property var novos: ["org.kde.plasma.networkmanagement", "org.kde.plasma.brightness"]
    property var medidos: null
    property Item moldura: null
    onSerraosChanged: {
        if (!serraos || medidos) return
        for (const f of serraos.children) if (("comLista" in f) && ("lembradas" in f)) { medidos = f.comLista; moldura = f }
        if (!medidos) { console.warn(diario, "serraos-controles: sem a moldura da bandeja · Redes e Brilho ficam com a altura do Plasma"); return }
        for (const n of novos) if (medidos.indexOf(n) < 0) medidos.push(n)
    }
    // o aviso que o Plasma põe no rodapé do Volume, ao passar de 100%, também precisa caber
    Connections {
        target: raiz.ligado && raiz.moldura && raiz.painel && ("footer" in raiz.painel) ? raiz.painel.footer : null
        function onHeightChanged() { raiz.moldura.agendar() }
    }
    function sair() {
        if (!ligado) return
        ligado = false
        for (const q in roupas) if (roupas[q]) { roupas[q].despir(); roupas[q].destroy() }
        roupas = {}
        if (medidos) for (const n of novos) { const k = medidos.indexOf(n); if (k >= 0) medidos.splice(k, 1) }
    }
    Component.onDestruction: sair()
}
