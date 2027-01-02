// SerraOS — controles da bandeja: o mesmo desenho da Central de Controle nos painéis nativos de Volume, Bluetooth, Redes, Brilho e cor
// e Área de transferência, e na grade Notificações e status.
// O Plasma continua dono de cada painel: nenhum arquivo dele é copiado nem editado, e nada fala com o sistema por fora. Só se veste o painel
// que está aberto; o que não for reconhecido fica como o Plasma desenha.
import QtQuick
import QtQuick.Window

Item {
    id: raiz
    visible: false
    property Item bandeja: null
    property Item moldura: null                  // a de org.serraos.bandeja: é ela quem acerta a altura do painel
    LoggingCategory { id: diario; name: "serraos.controles"; defaultLogLevel: LoggingCategory.Warning }
    readonly property var alvos: ["org.kde.plasma.volume", "org.kde.plasma.bluetooth", "org.kde.plasma.networkmanagement", "org.kde.plasma.brightness"].concat(listas ? ["org.kde.plasma.clipboard"] : []).concat(aparelhos ? hardware : [])
    // Área de transferência e a grade Notificações e status: saem à parte, sem mexer nos quatro painéis. O histórico que abre pelo atalho é outra janela,
    // fora da bandeja: não passa por aqui e continua do Plasma
    readonly property bool listas: !Preferencia.listasDoPlasma
    onListasChanged: if (ligado) { if (listas) Qt.callLater(conferir); else for (const q of ["org.kde.plasma.clipboard", "grade"]) tirar(q) }
    // Discos e dispositivos, Gerenciamento de energia e Configurações da tela: também saem à parte
    readonly property var hardware: ["org.kde.plasma.devicenotifier", "org.kde.plasma.battery", "org.kde.kscreen"]
    readonly property bool aparelhos: !Preferencia.aparelhosDoPlasma
    onAparelhosChanged: if (ligado) { if (aparelhos) Qt.callLater(conferir); else for (const q of hardware) tirar(q) }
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
        roupas[qual] = roupaComp.createObject(raiz, { qual: qual, painel: painel, applet: ativo && painel === raiz.painel ? ativo : null, registro: diario })
    }
    function tirar(qual) { const r = roupas[qual]; if (r) { r.despir(); r.destroy(); delete roupas[qual] } }
    function conferir() {
        if (!ligado || !estado) return
        // lidos agora, e não por propriedades: quando uma muda, a outra ainda pode trazer o painel de antes
        const a = estado.activeApplet, qual = a && a.plasmoid ? a.plasmoid.pluginName : "", painel = a ? a.fullRepresentationItem : null
        if (painel && alvos.indexOf(qual) >= 0) try { vestir(qual, painel) } catch (e) { console.warn(diario, "serraos-controles: como vestir", qual, "(" + e + ")") }
        const j = bandeja.hiddenLayout ? bandeja.hiddenLayout.Window.window : null, c = j ? j.mainItem : null
        const cab = c && c.plasmoidContainer && c.plasmoidContainer.parent ? c.plasmoidContainer.parent.children[0] : null
        if (cab) vestir("cabecalho", cab)
        if (listas && bandeja.hiddenLayout) vestir("grade", bandeja.hiddenLayout)
    }
    onPainelChanged: conferir()
    onEstadoChanged: conferir()

    // a altura pelo conteúdo, que a bandeja do SerraOS já faz no Volume e no Bluetooth, também em Redes e em Brilho e cor
    readonly property var novos: ["org.kde.plasma.networkmanagement", "org.kde.plasma.brightness"].concat(aparelhos ? hardware : [])
    onMolduraChanged: if (moldura && ligado) moldura.tambem = novos
    onNovosChanged: if (moldura && ligado) moldura.tambem = novos
    function sair() {
        if (!ligado) return
        ligado = false
        for (const q in roupas) if (roupas[q]) { roupas[q].despir(); roupas[q].destroy() }
        roupas = {}
        if (moldura) moldura.tambem = []
    }
    Component.onDestruction: sair()
}
