// SerraOS — indicadores: o que cada mensagem do Plasma quer dizer. A mensagem chega antes de o servidor de som confirmar a mudança,
// e "0" e "mudo" chegam iguais. Por isso:
//  - a mensagem manda no desenho na hora; o estado do aparelho completa o que ela não diz (mudo ou zero, nível guardado, reativado);
//  - até o estado confirmar, avisos de valores anteriores não fazem o número voltar atrás;
//  - 150 ms depois da última mensagem, uma única vez, vale o estado. Se ele não explicar um "0", fica o texto do Plasma.
// Não pede nada a ninguém: só lê.
import QtQuick

Item {
    id: raiz
    visible: false
    property var aparelhos: null             // Aparelhos.qml, ou null
    property string somMudo                  // os textos do próprio Plasma, já traduzidos
    property string micMudo
    property bool aparente: false            // a janela está na tela
    property var atual: ({ tipo: "", forma: "nada" })
    property int limiteSom: 100
    onAparelhosChanged: if (aparelhos) limiteSom = aparelhos.limite
    readonly property int recente: 400

    property var espera: null                // { tipo, valor, zero, icone, texto, mexeu }
    property var zerou: ({ som: false, mic: false })      // a última mensagem de cada um foi o "0 ou mudo"
    Timer { id: assentar; interval: 150; onTriggered: raiz.assentou() }
    Connections {
        target: raiz.aparelhos
        ignoreUnknownSignals: true
        function onMexeu(tipo) { raiz.mexeu(tipo) }
    }
    function estado(tipo) {
        const e = aparelhos ? (tipo === "som" ? aparelhos.som : aparelhos.mic) : null
        return e && e.volume >= 0 ? e : null
    }
    function esperar(o) { espera = o; assentar.restart() }
    function pronto() { espera = null; assentar.stop() }

    // ---- formas
    function barra(tipo, x) {
        atual = Object.assign({ tipo: tipo, forma: "barra", simbolo: "", icone: "", rotulo: "", texto: "", apagado: false, alerta: 0, mudo: false, nivel: 0, maximo: 100, numero: x.nivel + "%" }, x)
    }
    function mensagem(tipo, x) {
        atual = Object.assign({ tipo: tipo, forma: "texto", simbolo: "", icone: "", rotulo: "", texto: "", apagado: false, alerta: 0, mudo: false, nivel: -1, maximo: 100, numero: "" }, x)
    }
    function som(nivel, mudo) {
        barra("som", { nivel: nivel, maximo: limiteSom, mudo: mudo, apagado: mudo, numero: mudo ? "Mudo" : nivel + "%",
                       simbolo: mudo ? "mudo" : nivel === 0 ? "som0" : nivel <= 65 ? "som1" : "som2",
                       alerta: mudo || nivel <= 100 ? 0 : nivel <= 125 ? 1 : 2 })
    }
    function microfone(nivel, mudo, reativado) {
        if (mudo) mensagem("mic", { simbolo: "micMudo", texto: "Microfone silenciado", mudo: true, nivel: nivel })
        else if (reativado) mensagem("mic", { simbolo: "mic", texto: "Microfone ativado", nivel: nivel, reativado: true })
        else barra("mic", { simbolo: "mic", nivel: nivel })
    }
    function mostrar(tipo, nivel, mudo, reativado) { if (tipo === "som") som(nivel, mudo); else microfone(nivel, mudo, reativado) }

    // ---- mensagens do Plasma
    function progresso(icone, valor, maximo, extra) {
        const tipo = icone.startsWith("audio-volume") ? "som" : icone.startsWith("microphone-sensitivity") ? "mic" : icone === "video-display-brightness" ? "brilho" : "outro"
        if (tipo === "brilho" || tipo === "outro") {
            pronto()
            barra(tipo, { simbolo: tipo === "brilho" ? "brilho" : "", icone: icone, nivel: valor, maximo: maximo, rotulo: extra })
            return
        }
        if (tipo === "som") limiteSom = maximo
        const e = estado(tipo), agora = Date.now()
        if (!e) { pronto(); mostrar(tipo, valor, false, false); return }
        const voltando = e.mudo || zerou[tipo] || agora - e.reativadoEm < recente      // zerou: o estado pode nem ter chegado ainda
        zerou[tipo] = false
        // amplificado por fora, além do limite: o Plasma corta o número no limite e só o ícone conta
        const alem = valor === maximo && maximo === 100 && (icone.endsWith("-warning") || icone.endsWith("-danger"))
        const nivel = alem && e.volume > maximo ? e.volume : valor
        // o nível acabou de mudar e continua mudo: alguém ajustou sem reativar
        const seguiuMudo = e.mudo && nivel === e.volume && agora - e.nivelEm < recente
        const reativado = tipo === "mic" && voltando && nivel === e.volume && agora - e.nivelEm >= recente
        mostrar(tipo, nivel, seguiuMudo, reativado)
        esperar({ tipo: tipo, valor: nivel, zero: false, mexeu: false })
    }
    function recado(icone, texto) {
        const tipo = icone === "audio-volume-muted" && texto === somMudo ? "som" : icone === "microphone-sensitivity-muted" && texto === micMudo ? "mic" : ""
        const e = tipo ? estado(tipo) : null
        if (!e) {
            pronto()
            const simbolo = tipo === "som" ? "mudo" : tipo === "mic" ? "micMudo" : icone === "video-display-brightness" ? "brilho" : ""
            mensagem(icone === "video-display-brightness" ? "brilho" : "outro", { simbolo: simbolo, icone: icone, texto: texto })
            return
        }
        zerou[tipo] = true
        mostrar(tipo, e.volume, e.mudo || e.volume > 0, false)
        esperar({ tipo: tipo, valor: 0, zero: true, icone: icone, texto: texto, mexeu: false })
    }
    function escondeu() { pronto(); atual = { tipo: "", forma: "nada" } }

    // ---- estado do aparelho
    function adotar(tipo) {
        const e = estado(tipo)
        if (!e) return
        const reativado = !e.mudo && tipo === "mic" && atual.forma === "texto" && atual.nivel === e.volume      // silenciado → ativado, ou já ativado
        mostrar(tipo, e.volume, e.mudo, reativado)
    }
    function mexeu(tipo) {
        if (atual.tipo !== tipo) return
        const e = estado(tipo)
        if (!e) return
        if (!espera) { esperar({ tipo: tipo, valor: -1, zero: false, mexeu: true }); return }      // a mensagem costuma vir logo atrás e diz mais
        espera.mexeu = true
        if (espera.zero ? e.mudo || e.volume === 0 : e.volume === espera.valor) adotar(tipo)
    }
    function assentou() {
        const p = espera
        espera = null
        if (!p || atual.tipo !== p.tipo) return
        const e = estado(p.tipo)
        if (p.zero && !(e && (e.mudo || e.volume === 0))) mensagem("outro", { simbolo: p.tipo === "som" ? "mudo" : "micMudo", icone: p.icone, texto: p.texto })
        else if (e && (p.mexeu || e.mudo)) adotar(p.tipo)
    }
}
