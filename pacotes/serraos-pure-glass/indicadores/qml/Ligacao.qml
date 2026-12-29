// SerraOS — indicadores: põe o conteúdo do SerraOS na janela nativa e a acompanha. Cada peça interna é conferida antes; a que faltar
// deixa o indicador do Plasma como ele é, com um aviso só no diário. Em repouso nada roda: tudo parte das mensagens do Plasma.
import QtQuick
import org.serraos.topo

Item {
    id: raiz
    visible: false
    property bool ligado: true               // falso: quem escolheu o indicador do Plasma
    onLigadoChanged: if (!ligado) despir()
    property string somMudo                  // os textos do próprio Plasma
    property string micMudo
    property var servico: null
    property var janela: null
    property bool desistiu: false
    property Item antigo: null
    property Item novo: null
    property Item fundo: null
    property alias leitura: leitura

    LoggingCategory { id: diario; name: "serraos.indicadores"; defaultLogLevel: LoggingCategory.Warning }
    function falta(o) {
        console.warn(diario, "serraos-indicadores: sem", o, "· o indicador continua nativo")
        desistiu = true
        return false
    }

    Loader { id: som; source: Qt.resolvedUrl("Aparelhos.qml"); onLoaded: console.debug(diario, "serraos-indicadores: leitura do som carregada"); onStatusChanged: if (status === Loader.Error) console.warn(diario, "serraos-indicadores: sem o módulo de som · zero e mudo ficam com o texto do Plasma") }
    Leitura { id: leitura; aparelhos: som.item; somMudo: raiz.somMudo; micMudo: raiz.micMudo }

    Timer {                                  // só até o Plasma terminar de montar
        interval: 200; repeat: true; triggeredOnStart: true
        property int n: 0
        running: raiz.servico === null && !raiz.desistiu
        onTriggered: { raiz.servico = Nativo.servico(); if (!raiz.servico && ++n > 50) raiz.falta("o serviço de indicadores") }
    }
    Connections {
        target: raiz.servico
        ignoreUnknownSignals: true
        function onOsdProgress(icone, valor, maximo, extra) { raiz.receber(() => leitura.progresso(icone, valor, maximo, extra), icone, valor) }
        function onOsdText(icone, texto) { raiz.receber(() => leitura.recado(icone, texto), icone, texto) }
    }
    // a janela nasce na primeira mensagem, e o aviso chega antes de ela aparecer
    function receber(ler, icone, valor) {
        if (!ligado || desistiu || !janela && !vestir()) return
        try { ler() } catch (e) { falta("como ler a mensagem (" + e + ")"); despir(); return }
        console.debug(diario, "serraos-indicadores: chegou", icone, valor)
    }
    function resumo() { const a = leitura.atual; return a.forma === "nada" ? "nada" : a.forma === "barra" ? a.tipo + " " + a.simbolo + " " + a.nivel + "/" + a.maximo + " “" + a.numero + "”" + (a.rotulo ? " · " + a.rotulo : "") : a.tipo + " " + (a.simbolo || a.icone || "") + " “" + (a.texto ?? "") + "”" }

    Component { id: conteudo; Indicador { } }
    Component { id: material; Fundo { } }
    function vestir() {
        const j = Nativo.janela()
        if (!j || !("mainItem" in j) || !j.mainItem) return falta("a janela do indicador")
        for (const p of ["osdValue", "osdMaxValue", "osdAdditionalText", "icon", "showingProgress", "timeout", "leftPadding", "topPadding"]) if (!(p in j)) return falta("“" + p + "” na janela do indicador")
        const c = conteudo.createObject(j.contentItem)
        if (!c) return falta("o conteúdo do SerraOS")
        const f = material.createObject(j.contentItem, { cores: c.cores, raio: Qt.binding(() => c.raio) })
        const vidro = () => Vidro.desfoque && Vidro.nivel !== "off"
        if (!f || !Nativo.vestir(j, c.raio, vidro())) { if (f) f.destroy(); c.destroy(); return falta("o fundo nativo") }
        c.leitura = Qt.binding(() => leitura.atual)
        c.margens = Qt.binding(() => ({ e: j.leftPadding, c: j.topPadding, d: j.rightPadding, b: j.bottomPadding }))
        c.animar = Qt.binding(() => raiz.assentado)
        antigo = j.mainItem
        novo = c
        fundo = f
        j.mainItem = c
        janela = j
        console.debug(diario, "serraos-indicadores: janela vestida")
        return true
    }
    function despir() {
        const j = janela
        if (!j) return
        janela = null
        j.mainItem = antigo
        Nativo.despir()
        fundo.cores = null                   // sai antes do conteúdo, que é o dono das cores
        fundo.destroy()
        novo.destroy()
        antigo = novo = fundo = null
        leitura.escondeu()
    }
    Component.onDestruction: despir()
    function contornar() { if (janela && novo) Nativo.vestir(janela, novo.raio, Vidro.desfoque && Vidro.nivel !== "off") }
    Connections { target: Vidro; function onMudou() { raiz.contornar() } }
    Connections { target: raiz.novo; ignoreUnknownSignals: true; function onRaioChanged() { raiz.contornar() } }

    // a barra só anda suave dentro do mesmo tipo e com a janela na tela: nunca a partir do que mostrava antes
    property bool assentado: false
    property string ultimo: ""
    Connections {
        target: leitura
        function onAtualChanged() {
            console.debug(diario, "serraos-indicadores: mostra", raiz.resumo())
            const t = leitura.atual.forma + leitura.atual.tipo
            if (t === raiz.ultimo) return
            raiz.ultimo = t
            raiz.assentado = false
            if (raiz.janela && raiz.janela.visible && leitura.atual.forma === "barra") Qt.callLater(() => { raiz.assentado = true })
        }
    }
    Connections {
        target: raiz.janela
        ignoreUnknownSignals: true
        function onVisibleChanged() {
            if (raiz.janela.visible) Qt.callLater(() => { raiz.assentado = true })
            else { raiz.assentado = false; leitura.escondeu() }
        }
    }
}
