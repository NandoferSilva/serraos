// SerraOS — bandeja do topo (0.7.6): a janela única da bandeja nativa. Material no nível escolhido, borda visível a 44 px do alto e
// 15 px da direita, largura útil de 432 px (ou o mínimo que a fonte pedir) e altura pelo conteúdo.
//  - O desfoque continua a cargo do Plasma: a máscara do estilo tem o mesmo contorno, então a região acompanha cada
//    tamanho no mesmo quadro. Aqui só muda quem pinta: o fundo nativo fica transparente e o nosso entra no lugar.
//  - A altura vai pelos limites do conteúdo (Layout), que é como o Plasma redimensiona a janela.
//  - Enquanto a moldura está ligada, a janela não tem de quem gravar o tamanho: o que o usuário escolheu fica intacto.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import org.kde.kirigami as Kirigami
import org.serraos.bandeja

Item {
    id: moldura
    visible: false

    property Item bandeja: null
    property rect areaUtil
    property var registro
    readonly property int topo: 44
    readonly property int direita: 15
    readonly property int minima: 432

    property var janela: null           // PlasmaQuick::AppletPopup
    property Item conteudo: null        // mainItem: cabeçalho, grade e painéis
    property Item coluna: null
    property var estado: null
    property Item fundo: null           // o fundo nativo
    property Item vidro: null
    readonly property bool pronta: conteudo !== null

    Component { id: vidroComp; Vidro20 { } }

    // ---- ligar: cada dependência interna é conferida antes
    onBandejaChanged: if (bandeja) ligar()
    function falta(o) { console.warn(registro, "serraos-bandeja: sem", o, "· a janela continua nativa"); return false }
    function ligar() {
        const l = bandeja.hiddenLayout, j = l ? l.Window.window : null
        if (!j || !("mainItem" in j) || !("appletInterface" in j) || !("visualParent" in j) || !("margin" in j) || !("removeBorderStrategy" in j)) return falta("a janela da bandeja")
        const c = j.mainItem, s = bandeja.systemTrayState
        if (!s || !("activeApplet" in s)) return falta("o estado da bandeja")
        if (!c || !c.plasmoidContainer || !c.plasmoidContainer.parent || c.plasmoidContainer.parent.children.length < 3) return falta("o conteúdo da bandeja")
        const f = [...j.contentItem.children].find((x) => String(x).indexOf("PlasmaQuick::DialogBackground") === 0)
        if (!f) return falta("o fundo nativo")
        const v = vidroComp.createObject(j.contentItem)
        if (!v) return falta("o material do SerraOS")
        janela = j; coluna = c.plasmoidContainer.parent; estado = s; fundo = f; vidro = v
        fundo.opacity = 0
        j.removeBorderStrategy = 0
        j.margin = topo - 40            // o topo do Pure Glass tem 40 px
        j.appletInterface = null
        ancora.parent = bandeja.Window.window.contentItem
        j.visualParent = ancora
        conteudo = c
        // o Plasma reserva 12 linhas para o conteúdo de qualquer painel. Num menor que isso (um só aplicativo tocando, a edição de um texto
        // copiado), a janela pela medida cortava o que sobrava embaixo
        c.plasmoidContainer.Layout.minimumHeight = 0
        medir()
        console.debug(registro, "serraos-bandeja: moldura ligada")
        return true
    }
    function desligar() {
        if (!pronta) return
        const j = janela, c = conteudo
        conteudo = null
        c.Layout.minimumHeight = Qt.binding(() => Kirigami.Units.gridUnit * 24)
        c.plasmoidContainer.Layout.minimumHeight = Qt.binding(() => Kirigami.Units.gridUnit * 12)
        c.Layout.maximumWidth = Number.POSITIVE_INFINITY
        c.Layout.maximumHeight = Number.POSITIVE_INFINITY
        fundo.opacity = 1
        vidro.destroy()
        j.margin = 0
        j.visualParent = bandeja
        j.appletInterface = bandeja     // relê o tamanho gravado
    }
    Component.onDestruction: desligar()

    // ---- lugar: o Plasma centraliza a janela no "visualParent". Um item da largura dela, com a direita a 15 px da
    // borda do monitor, fixa o canto superior direito para qualquer altura e qualquer número de ícones
    Item {
        id: ancora
        readonly property var painel: moldura.bandeja ? moldura.bandeja.Window.window : null
        width: moldura.janela ? moldura.janela.width : 1
        height: 1
        x: painel ? Screen.virtualX + Screen.width - painel.x - moldura.direita - width : 0
        onXChanged: if (moldura.pronta && moldura.janela.visible) Qt.callLater(moldura.reposicionar)
    }
    function reposicionar() {           // só quando a largura muda com a janela aberta (fonte)
        if (!pronta) return
        janela.visualParent = moldura.bandeja
        janela.visualParent = ancora
    }

    // ---- altura
    readonly property Item ativo: pronta && estado ? estado.activeApplet : null
    readonly property Item painel: ativo ? ativo.fullRepresentationItem : null
    readonly property string qual: ativo && ativo.plasmoid ? ativo.plasmoid.pluginName : "grade"
    // painéis nativos com medida conferida: cabeçalho e rodapé próprios mais uma lista que ocupa o resto
    readonly property var comLista: ["org.kde.plasma.bluetooth", "org.kde.plasma.clipboard", "org.kde.plasma.volume"]
    property var tambem: []             // os que ganham a mesma medida com os controles do SerraOS (Redes, Brilho e cor)
    onTambemChanged: { lembradas = {}; agendar() }
    property Item lista: null
    property Item pilha: null
    property Item vazio: null           // a mensagem de lista vazia
    property var lembradas: ({})        // a última altura de cada painel, só na memória
    property int aplicada: 0
    property bool antesDeAparecer_: false

    function descer(item, serve, n) {
        if (!item || n > 14) return null
        if (serve(item)) return item
        for (const f of item.children) { const r = f.visible || n < 3 ? descer(f, serve, n + 1) : null; if (r) return r }
        return null
    }
    function procurar() {
        if (qual === "grade") { lista = conteudo.hiddenLayout; pilha = null; return }
        if ((comLista.indexOf(qual) < 0 && tambem.indexOf(qual) < 0) || !painel) { lista = null; pilha = null; return }
        pilha = descer(painel, (x) => ("depth" in x) && ("currentItem" in x) && ("busy" in x), 0)
        const onde = pilha && pilha.currentItem ? pilha.currentItem : painel
        lista = descer(onde, (x) => ("contentHeight" in x) && ("flickableDirection" in x), 0)
    }
    function alto(x) { return x && x.visible ? x.height : 0 }
    function natural() {
        const area = ativo ? conteudo.plasmoidContainer : coluna.children[1]
        const antes = coluna.children[0].implicitHeight + coluna.spacing + area.Layout.topMargin
        if (painel && painel.serraosAltura !== undefined) return antes + painel.serraosAltura
        procurar()
        // um painel nativo que é só uma coluna, sem lista (Configurações da tela)
        if (!lista && painel && tambem.indexOf(qual) >= 0 && ("spacing" in painel) && painel.implicitHeight > 0) return antes + painel.implicitHeight
        if (!lista) return 0
        if (lista.forceLayout) lista.forceLayout()
        let resto = 0
        if (painel) resto = alto(painel.header) + alto(painel.footer) + (painel.topPadding || 0) + (painel.bottomPadding || 0)
        vazio = painel ? descer(painel, (x) => ("helpfulAction" in x) && ("explanation" in x) && x.visible, 0) : null
        let dentro = lista.contentHeight + (lista.topMargin || 0) + (lista.bottomMargin || 0)
        // a edição de um texto copiado não é uma lista: embaixo do texto há os botões, e um texto curto precisa de lugar para crescer
        const edicao = pilha && pilha.currentItem && ("historyModel" in pilha.currentItem) && ("modelData" in pilha.currentItem) ? pilha.currentItem : null
        if (edicao) {
            const escrita = descer(edicao, (x) => ("cursorPosition" in x) && ("contentHeight" in x), 0)      // a altura do texto, e não a do campo, que acompanha a janela
            dentro = Math.max(escrita ? escrita.contentHeight + escrita.topPadding + escrita.bottomPadding : 0, Kirigami.Units.gridUnit * 6) + Kirigami.Units.gridUnit * 1.5
            for (const f of edicao.children) if (f.visible && f !== lista.parent) dentro += f.implicitHeight
        }
        return antes + resto + Math.max(dentro, vazio ? vazio.implicitHeight + Kirigami.Units.gridUnit * 1.5 : 0)
    }
    readonly property int limite: Math.max(240, (areaUtil.height > 0 ? areaUtil.y + areaUtil.height : Screen.height) - topo - 11
        - (janela ? janela.topPadding + janela.bottomPadding : 16))
    // ao fechar, a bandeja passa pela grade. É uma conta feita na hora: quando a janela avisa que apareceu, uma propriedade
    // calculada ainda traria o valor de antes, e a grade aberta com a bandeja fechada ficaria com a altura do painel anterior
    function fechando() { return qual === "grade" && estado !== null && !estado.expanded }
    function medir(antesDeAparecer) {
        if (!pronta || fechando()) return
        if (antesDeAparecer) {
            Medidas.assentar(coluna)
            procurar()
            if (lista && lista.forceLayout) lista.forceLayout()
            Medidas.assentar(coluna)
        }
        const segura = Kirigami.Units.gridUnit * 24
        const n = natural()
        let h = n > 0 && isFinite(n) ? Math.ceil(n) : segura
        h = Math.min(limite, Math.max(Kirigami.Units.gridUnit * 8, h))
        lembradas[qual] = h
        antesDeAparecer_ = antesDeAparecer === true
        aplicar(h)
    }
    function aplicar(h) {
        const L = conteudo.Layout, w = Math.max(minima, L.minimumWidth)
        if (L.maximumWidth !== w) { if (L.minimumWidth < w) L.minimumWidth = w; L.maximumWidth = w }
        if (h === aplicada && L.minimumHeight === h && L.maximumHeight === h) return
        if (h > aplicada) { L.maximumHeight = h; L.minimumHeight = h } else { L.minimumHeight = h; L.maximumHeight = h }
        aplicada = h
        repostas = 0
        console.debug(registro, "serraos-bandeja: altura", qual, antesDeAparecer_ ? "(antes de aparecer)" : "", w + "×" + h, "janela", janela.width + "×" + janela.height, "limite", limite, lista ? "lista " + lista.count + " · " + Math.round(lista.contentHeight) : "", painel && painel.serraosAltura !== undefined ? "capa " + painel.capa.slice(-12) + " ações " + painel.temAcoes + " jog " + (painel.jog !== null) : "")
    }
    function agendar() { Qt.callLater(medir, false) }
    // ao abrir, a primeira resposta do KWin pode devolver o tamanho de antes de uma mudança feita nesse instante
    property int repostas: 0
    function repor() {
        if (!pronta || !janela.visible || repostas >= 4) return
        const h = aplicada + janela.topPadding + janela.bottomPadding
        if (janela.height === h) return
        ++repostas
        console.debug(registro, "serraos-bandeja: altura reposta", janela.height, "→", h)
        janela.height = h
    }

    onQualChanged: {
        if (!pronta || fechando()) return
        if (lembradas[qual]) aplicar(Math.min(limite, lembradas[qual]))    // já na medida ao trocar
        agendar()
    }
    onPainelChanged: agendar()
    onLimiteChanged: agendar()
    Connections {
        target: moldura.pronta ? moldura.janela : null
        function onVisibleChanged() { moldura.repostas = 0; if (moldura.janela.visible) moldura.medir(true) }
        function onHeightChanged() { if (moldura.pronta && moldura.conteudo.height !== moldura.aplicada) Qt.callLater(moldura.repor) }
    }
    Connections {
        target: moldura.lista
        ignoreUnknownSignals: true
        function onContentHeightChanged() { moldura.agendar() }
        function onVisibleChanged() { moldura.agendar() }
        function onCountChanged() { moldura.agendar() }
    }
    Connections {                       // ela nasce com o texto numa coluna estreita, e a medida daquele instante ficaria alta demais
        target: moldura.vazio
        ignoreUnknownSignals: true
        function onImplicitHeightChanged() { moldura.agendar() }
    }
    Connections {
        target: moldura.pilha
        ignoreUnknownSignals: true
        function onCurrentItemChanged() { moldura.agendar() }
    }
    Connections {
        target: moldura.painel
        ignoreUnknownSignals: true
        function onSerraosAlturaChanged() { moldura.agendar() }
        function onImplicitHeightChanged() { if (!moldura.lista) moldura.agendar() }
        function onHeaderChanged() { moldura.agendar() }
        function onEmptyListChanged() { moldura.agendar() }
    }
    Connections {
        target: moldura.painel && moldura.painel.header ? moldura.painel.header : null
        ignoreUnknownSignals: true
        function onHeightChanged() { moldura.agendar() }
        function onVisibleChanged() { moldura.agendar() }
    }
    // o aviso que o Plasma põe no rodapé do Volume, ao aumentar o volume máximo, também precisa caber
    Connections {
        target: moldura.painel && ("footer" in moldura.painel) ? moldura.painel.footer : null
        ignoreUnknownSignals: true
        function onHeightChanged() { moldura.agendar() }
        function onVisibleChanged() { moldura.agendar() }
    }
    Connections {
        target: moldura.coluna ? moldura.coluna.children[0] : null
        ignoreUnknownSignals: true
        function onImplicitHeightChanged() { moldura.agendar() }
    }
    Connections {
        target: Kirigami.Units
        function onGridUnitChanged() { moldura.lembradas = {}; moldura.agendar() }
    }
}
