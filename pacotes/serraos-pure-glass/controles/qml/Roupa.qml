// SerraOS — controles: veste um painel da bandeja (ou o cabeçalho dela). Percorre os itens nativos, reconhece cada controle pelo tipo público do
// Qt e põe o traje correspondente. Itens que nascem depois (listas, abas, detalhes) avisam pela lista de filhos: nada de consulta periódica.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import QtQuick.Templates as T
import org.kde.kirigami as Kirigami
import org.serraos.painel

Item {
    id: roupa
    visible: false
    property Item painel: null
    property string qual
    property Item applet: null
    property var registro
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor((painel ?? roupa).Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property CoresDaBandeja cores: CoresDaBandeja { escuro: roupa.escuro }
    readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)      // as cores são as do painel: aqui no topo valem as do texto sobre o papel de parede
    // uma por painel, e desde que ele abre: a marca da lista às vezes só nasce com a primeira seta
    readonly property Entrada entrada: Entrada { item: roupa.painel; mostrarNoTab: roupa.qual === "grade" && roupa.painel !== null && roupa.painel.activeFocus && roupa.painel.currentIndex >= 0 }
    readonly property bool transferencia: qual === "org.kde.plasma.clipboard"
    readonly property bool aparelhos: ["org.kde.plasma.devicenotifier", "org.kde.plasma.battery", "org.kde.kscreen"].indexOf(qual) >= 0
    property bool ligada: true
    property var trajes: []
    property var vigias: []
    property int passadas: 0

    // ---- achar peças
    function achar(i, serve, n) {
        if (!i || n < 0) return null
        for (const f of i.children) { if (serve(f)) return f; const r = achar(f, serve, n - 1); if (r) return r }
        return null
    }
    function texto(i) { return achar(i, (x) => ("elide" in x) && ("truncated" in x) && x.text !== undefined, 4) }
    function icone(i) { return achar(i, (x) => ("isMask" in x) && ("source" in x), 4) }

    readonly property var moldes: ({ barra: barra, chave: chave, escolha: escolha, abas: abas, aba: aba, botao: botao, campo: campo, realce: realce, secao: secao, divisa: divisa,
                                     volume: volume, brilho: brilho, cartaoChave: cartaoChave, cartaoLista: cartaoLista, titulo: titulo, legenda: legenda, recado: recado, fechar: fechar, guardado: guardado, celula: celula, grade: grade, bloco: bloco, espaco: espaco, telas: telas, carga: carga, disposicao: disposicao })
    Component { id: barra; Barra { } }
    Component { id: chave; Interruptor { } }
    Component { id: escolha; Escolha { } }
    Component { id: abas; Abas { } }
    Component { id: aba; Aba { } }
    Component { id: botao; Botao { } }
    Component { id: campo; Campo { } }
    Component { id: realce; Realce { } }
    Component { id: secao; Secao { } }
    Component { id: divisa; Divisa { } }
    Component { id: titulo; Titulo { } }
    Component { id: legenda; Legenda { } }
    Component { id: recado; Recado { } }
    Component { id: fechar; Fechar { } }
    Component { id: guardado; Guardado { } }
    Component { id: celula; Celula { } }
    Component { id: grade; Grade { } }
    Component { id: bloco; Bloco { } }
    Component { id: disposicao; Disposicao { } }
    Component { id: carga; Carga { } }
    Component { id: espaco; Espaco { } }
    Component { id: telas; PartesTela { } }
    Component { id: volume; PartesVolume { } }
    Component { id: brilho; PartesBrilho { } }
    Component { id: cartaoChave; CartaoDaChave { } }
    Component { id: cartaoLista; CartaoDaLista { } }

    function tipo(i) {
        if (i instanceof T.Slider) return i.horizontal && i.background && i.handle ? "barra" : ""
        if (i instanceof T.Switch) return i.indicator && i.contentItem ? "chave" : ""
        if (i instanceof T.RadioButton) return i.indicator ? "escolha" : ""
        if (i instanceof T.TabButton) return "aba"
        if (i instanceof T.TabBar) return "abas"
        if ((i instanceof T.TextField) || (i instanceof T.TextArea)) return i.background ? "campo" : ""
        if (i instanceof T.Button) return i.background && i.contentItem && (icone(i.contentItem) || texto(i.contentItem)) ? "botao" : ""      // o ToolButton é um Button. Em outro estilo o símbolo mora no fundo: fica nativo
        if (("marginHints" in i) && ("hovered" in i) && ("pressed" in i)) return "realce"
        if ((i instanceof T.ItemDelegate) && ("label" in i) && i.background === null) return "secao"
        return ""
    }
    readonly property var fechados: ["barra", "chave", "escolha", "aba", "campo", "botao", "secao", "realce"]     // dentro deles não há outro controle
    function vestido(i) { for (const f of i.children) if (f.objectName === "serraos-traje") return true; return false }
    function vestir(molde, alvo, mais) {
        const t = moldes[molde].createObject(alvo, Object.assign({ alvo: alvo, roupa: roupa }, mais || {}))
        if (t) trajes.push(t)
        return t
    }
    function vigiar(i) {
        if (vigias.some((v) => v.target === i)) return
        const v = vigia.createObject(roupa, { target: i })
        if (v) vigias.push(v)
    }
    Component { id: vigia; Connections { function onChildrenChanged() { roupa.agendar() } } }
    // um traje sai junto com o controle em que mora; o que sobra na lista é só o invólucro, sem as funções
    function vivo(t) { return typeof t.despir === "function" }
    // As linhas de uma lista nascem no acerto que o Qt faz logo antes de cada quadro. Vesti-las no fim desse acerto, e só quando há algo novo,
    // evita que um quadro saia com o desenho nativo. Sem janela à vista não há quadro: vale a chamada comum.
    property bool pendente: false
    function agendar() { if (ligada) { pendente = true; Qt.callLater(varrerSePendente) } }
    function varrerSePendente() { if (pendente) varrer() }
    Connections {
        target: roupa.painel ? roupa.painel.Window.window : null
        enabled: roupa.pendente
        ignoreUnknownSignals: true
        function onAfterAnimating() { roupa.varrerSePendente() }
    }
    function varrer() {
        pendente = false
        if (!ligada || !painel) return
        ++passadas
        const t0 = Date.now()
        trajes = trajes.filter(vivo)
        vigias = vigias.filter((v) => { if (v.target) return true; v.destroy(); return false })
        visitar(painel, 0)
        console.debug(registro, "serraos-controles: passada", passadas, qual, "·", trajes.length, "trajes ·", vigias.length, "vigias ·", Date.now() - t0, "ms")
    }
    function visitar(i, n) {
        if (!i || n > 45 || i.objectName === "serraos-traje") return
        if (("showCloseButton" in i) && ("actions" in i)) {                          // as mensagens do Kirigami: só o aviso do volume; o resto é nativo
            if (qual !== "org.kde.plasma.volume" || !painel.footer || !dentro(i, painel.footer) || !i.background || !i.contentItem) return
            if (!vestido(i)) vestir("recado", i)
            const x = achar(i.contentItem, (f) => (f instanceof T.Button) && f.background, 1)
            if (x && !vestido(x)) vestir("fechar", x)
            return
        }
        if (("gradientThreshold" in i) && ("mainItem" in i)) {                       // um item do histórico. Por dentro, só as ações dele
            if (!vestido(i)) vestir("guardado", i)
            for (const f of i.children) if (f instanceof Loader) visitar(f, n + 1)
            return
        }
        if (("iconContainer" in i) && ("inHiddenLayout" in i)) { if (qual === "grade" && !vestido(i)) vestir("celula", i); return }      // e nunca o miniaplicativo que mora nele
        if (qual === "org.kde.plasma.battery" && (i instanceof T.ItemDelegate) && ("highlighted" in i) && i.background && i.contentItem) {      // perfil de energia, bateria, suspensão
            if (!vestido(i)) vestir("bloco", i)
            visitar(i.contentItem, n + 1)
            return
        }
        const t = tipo(i)
        if (t === "botao" && qual === "org.kde.kscreen" && i.modelData && ("iconName" in i.modelData) && !vestido(i)) vestir("disposicao", i, { botao: vestir("botao", i, { fundo: true }) })
        if (t !== "") {
            if (!vestido(i)) {
                const direita = t === "chave" && chaveADireita(i)
                vestir(t, i, t === "realce" ? { lista: i.ListView.view ?? i.GridView.view } : t === "campo" ? { sozinho: transferencia && painel.header !== null && dentro(i, painel.header) } : t === "abas" ? { embaixo: transferencia } : t === "chave" ? { aDireita: direita } : t === "secao" ? { recuada: qual !== "org.kde.plasma.volume" } : t === "botao" ? { noVidro: noVidro(i), daUnidade: qual === "org.kde.plasma.devicenotifier" && (i.parent?.parent instanceof ListView) } : {})
                if (direita && !aparelhos) vestir("cartaoChave", i, { enchimento: vazio(i), embaixo: qual === "org.kde.plasma.volume" ? 4 : 0, faixa: qual === "org.kde.plasma.bluetooth" ? painel.header : null })
            }
            if (fechados.indexOf(t) >= 0) return
        }
        // o que é próprio de cada painel
        if (qual === "org.kde.plasma.battery" && (i instanceof T.ProgressBar) && i.background && i.contentItem) { if (!vestido(i)) vestir("carga", i); return }
        if (qual === "cabecalho" && ("level" in i) && ("elide" in i)) { if (!vestido(i)) vestir("titulo", i) }
        else if (("upperModel" in i) && ("lowerModel" in i) && ("upperDelegate" in i)) { if (!vestido(i.contentItem.contentItem)) vestir("volume", i.contentItem.contentItem, { vista: i }) }
        else if (("isStream" in i) && ("fullNameToShowOnHover" in i)) { if (!vestido(i)) vestir("divisa", i) }
        else if (qual !== "cabecalho" && ("text" in i) && ("color" in i) && ("elide" in i) && i.opacity > 0.55 && i.opacity < 0.8) { if (!vestido(i)) vestir("legenda", i, { noVidro: noVidro(i) }) }
        else if (("subtitle" in i) && ("defaultActionButtonAction" in i)) { if (!vestido(i)) { vestir("divisa", i, { item: i }); if (("deviceFreeSpace" in i) && ("deviceSize" in i)) vestir("espaco", i) } }
        else if (("screenBrightnessControl" in i) && ("nightLightControl" in i)) { if (!vestido(i.contentItem)) vestir("brilho", i.contentItem) }
        else if ((i instanceof ListView) && (qual === "org.kde.plasma.bluetooth" || qual === "org.kde.plasma.networkmanagement") && i.section.property === "Section") { if (!vestido(i.contentItem)) vestir("cartaoLista", i.contentItem, { lista: i }) }
        else if (qual === "org.kde.plasma.devicenotifier" && (i instanceof ListView) && i.section.property === "deviceType") { if (!vestido(i.contentItem)) vestir("cartaoLista", i.contentItem, { lista: i }) }
        else if (qual === "org.kde.kscreen" && i === painel && i.children.length >= 3 && ("screenLayouts" in i.children[0])) { if (!vestido(i.children[2])) vestir("telas", i.children[2]) }
        else if (transferencia && (i instanceof ListView) && ("clipboardMenu" in i)) { if (!vestido(i.contentItem)) vestir("cartaoLista", i.contentItem, { lista: i, folgada: true }) }
        else if (qual === "grade" && i === painel) { if (!vestido(i)) vestir("grade", i) }
        // quem pode ganhar filhos depois
        if ((i instanceof ListView) || (i instanceof GridView) || (i instanceof Loader) || (i instanceof T.StackView) || i === painel) vigiar((i instanceof ListView) || (i instanceof GridView) ? i.contentItem : i)
        else for (const f of i.children) if (f instanceof Repeater) { vigiar(i); break }
        for (const f of i.children) visitar(f, n + 1)
    }
    // o item elástico e vazio que o Plasma põe ao lado de uma chave
    function vazio(i) { for (const f of i.parent.children) if (f !== i && f.children.length === 0 && !("text" in f) && f.Layout.fillWidth) return f; return null }
    // as chaves que têm a linha inteira para si: o rádio do Bluetooth, o limite do volume, e as de energia e de telas, que já moram num cartão
    function chaveADireita(i) { return aparelhos ? i.text !== "" : i.text !== "" && i.display !== T.AbstractButton.IconOnly && ((qual === "org.kde.plasma.bluetooth" && i === (painel.header ? painel.header.onSwitch : null)) || (qual === "org.kde.plasma.volume" && painel.footer !== null && dentro(i, painel.footer))) }
    // sem cartão por baixo: a barra de cima do painel e a mensagem de lista vazia
    function noVidro(i) { if (qual === "cabecalho" || (painel.header && dentro(i, painel.header))) return true; for (let p = i.parent; p && p !== painel; p = p.parent) if (("helpfulAction" in p) && ("explanation" in p)) return true; return false }
    function dentro(i, de) { for (let p = i; p; p = p.parent) if (p === de) return true; return false }

    Component.onCompleted: varrer()
    function despir() {
        if (!ligada) return
        ligada = false
        for (const v of vigias) v.destroy()
        const l = trajes.filter(vivo)
        for (const t of l) t.despir()
        for (const t of l) t.destroy()
        trajes = []; vigias = []
    }
}
