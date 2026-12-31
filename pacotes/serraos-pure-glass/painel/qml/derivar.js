// SerraOS — Pure Glass: os tons que saem da cor de destaque, por função, com leitura garantida sobre o vidro.
//  - Os fundos são os do próprio material (Material.qml e Cartao.qml; o trilho das barras e o sinal são os de Cores.qml) no nível em uso. Barras, botões, chaves e foco valem
//    até com preto ou branco puros atrás do vidro: uma janela escura ou clara pode estar ali. A barra também se separa do
//    próprio trilho ali. O texto em destaque vale 4,5:1 numa faixa larga de fundos e, com preto ou branco puros atrás, o que
//    dá sem perder a cor (3,8:1 na conta mais dura). Sem fundo próprio atrás dele: Fernando preferiu assim (0.7.7).
//  - Só a luminosidade muda, um passo por vez a partir da cor recebida; o matiz e a saturação (HSL) ficam. Cinza continua cinza.
//  - As contas são com os valores finais, em 8 bits (luminância relativa sRGB, a da WCAG).
.pragma library
const PASSOS = 256, GRAFICO = 3.1, TEXTO = 4.6, TEXTO_EXTREMO = 3.8      // metas 3 e 4,5, com folga para o desfoque
const EXTREMOS = [0, 255], COMUNS = [48, 176]                // o que pode estar atrás do vidro, em cinza
const TEMAS = {
    claro: { solido: [240, 244, 247], cartao: [255, 255, 255, 0x61 / 255], trilho: [41, 66, 90, 0x24 / 255], sinal: [16, 37, 49, 0x14 / 255], luz: 0, sobre: [255, 255, 255] },
    escuro: { solido: [38, 51, 63], cartao: [203, 230, 255, 0x12 / 255], trilho: [203, 227, 255, 0x24 / 255], sinal: [255, 255, 255, 0x16 / 255], luz: 0.05, sobre: [17, 30, 41] }
}
const RESERVA = { claro: [21, 94, 153], escuro: [167, 213, 255] }
let guardados = {}

function linear(v) { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4) }
function luminancia(c) { return 0.2126 * linear(c[0]) + 0.7152 * linear(c[1]) + 0.0722 * linear(c[2]) }
function razao(a, b) { const x = luminancia(a) + 0.05, y = luminancia(b) + 0.05; return Math.max(x / y, y / x) }
function compor(cor, a, fundo) { return [0, 1, 2].map((i) => Math.round(cor[i] * a + fundo[i] * (1 - a))) }
function tom(c, l) {                                         // a mesma cor (HSL) com outra luminosidade, de 0 a 1
    const maior = Math.max(...c) / 255, menor = Math.min(...c) / 255, meio = (maior + menor) / 2
    const f = maior === menor ? 0 : Math.min(l, 1 - l) / Math.min(meio, 1 - meio)
    return c.map((v) => Math.round(Math.max(0, Math.min(1, l + (v / 255 - meio) * f)) * 255))
}
function fundos(tema, opacidade, tras) {
    const t = TEMAS[tema], r = []
    for (const atras of tras) {
        const vidro = compor(t.solido, opacidade, [atras, atras, atras])
        const alto = opacidade < 1 ? compor([255, 255, 255], t.luz, vidro) : vidro       // a luz no alto do vidro
        for (const f of [vidro, alto]) r.push(f, compor(t.cartao, t.cartao[3], f))
    }
    return r
}
// o trilho das barras, por cima de cada fundo
function trilhos(tema, superficies) { const t = TEMAS[tema].trilho; return superficies.map((f) => compor(t, t[3], f)) }
function ajustar(cor, tema, serve) {
    const inicio = (Math.max(...cor) + Math.min(...cor)) / 510, sentido = tema === "claro" ? -1 : 1
    for (let k = 0; k <= PASSOS; ++k) {
        const l = Math.max(0, Math.min(1, inicio + sentido * k / PASSOS)), c = k ? tom(cor, l) : cor
        if (serve(c)) return c
    }
    return tema === "claro" ? [0, 0, 0] : [255, 255, 255]
}
// ---- leitura nos painéis da bandeja (0.7.14), onde há textos pequenos em cartões sobre o vidro. Vale 4,5:1 também com preto ou branco puros atrás.
// A paleta de cima não muda: aqui sai só o ajuste local, o menor que serve. Primeiro o texto auxiliar se aproxima do principal; o que ainda faltar
// vem de um véu no próprio cartão. Onde a leitura já é boa (sólido, tema claro) nada muda. Nenhum pixel da tela é lido: é conta com o nível em uso.
const LEITURA = {
    claro: { texto: [23, 38, 53], apoio: [62, 79, 94], veu: [255, 255, 255], botao: [16, 37, 49, 0x14 / 255] },
    escuro: { texto: [243, 247, 252], apoio: [197, 211, 225], veu: [8, 18, 28], botao: [255, 255, 255, 0.055] }
}
const MISTURA = 0.75, FUNDO = [2, 12, 22, 0.24]              // até onde o auxiliar chega perto do principal; o fundo dos botões e campos quando o claro não serve
function misturar(a, b, k) { return a.map((v, i) => Math.round(v * (1 - k) + b[i] * k)) }
function vivo(c, l) {                                        // o mesmo matiz com outra luminosidade, sem desbotar perto do branco. Cinza continua cinza
    const x = c.map((v) => v / 255), M = Math.max(...x), m = Math.min(...x), d = M - m
    if (d < 0.02) return [0, 1, 2].map(() => Math.round(l * 255))
    const meio = (M + m) / 2, s = Math.min(1, 1.7 * d / (1 - Math.abs(2 * meio - 1))), croma = (1 - Math.abs(2 * l - 1)) * s
    return x.map((v) => Math.round((l + ((v - m) / d - 0.5) * croma) * 255))
}
function leitura(cor, escuro, opacidade) {
    const tema = escuro ? "escuro" : "claro", chave = "L" + tema + opacidade.toFixed(3) + (cor ? cor.join() : "")
    if (guardados[chave]) return guardados[chave]
    const T = TEMAS[tema], L = LEITURA[tema], base = tons(cor, escuro, opacidade)
    let nu = []
    for (const atras of EXTREMOS) { const v = compor(T.solido, opacidade, [atras, atras, atras]); nu.push(v, opacidade < 1 ? compor([255, 255, 255], T.luz, v) : v) }
    const serve = (c, l) => l.every((f) => razao(c, f) >= TEXTO), passos = [0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75]
    const destacar = (l, fim) => {                           // o primeiro tom do destaque que se lê em todos, sem passar de fim
        for (const c of [base.texto, base.noSinal]) if (serve(c, l)) return c
        const de = (Math.max(...base.texto) + Math.min(...base.texto)) / 510
        for (let x = de; escuro ? x <= fim : x >= 1 - fim; x += escuro ? 0.01 : -0.01) { const c = vivo(cor || RESERVA[tema], x); if (serve(c, l)) return c }
        return null
    }
    const apagado = (l) => { for (let o = 0.75; o < 1; o += 0.05) if (l.every((f) => razao(compor(L.texto, o, f), f) >= TEXTO)) return o; return 1 }
    let r = null
    for (let veu = 0; veu <= 0.4 && !r; veu += 0.02) {
        const cartoes = nu.map((f) => compor(L.veu, veu, compor(T.cartao, T.cartao[3], f)))
        const k = passos.find((p) => p <= MISTURA && serve(misturar(L.apoio, L.texto, p), cartoes)); if (k === undefined) continue
        const claros = cartoes.map((f) => compor(L.botao, L.botao[3], f)), fundos_ = cartoes.map((f) => compor(FUNDO, FUNDO[3], f))
        const acao = destacar(cartoes, 0.9); if (!acao) continue
        let noBotao = destacar(claros, 0.9), escurecer = false
        if (!noBotao && escuro) { noBotao = destacar(fundos_, 0.9); escurecer = true }
        if (noBotao) r = { veu: veu, apoio: misturar(L.apoio, L.texto, k), legenda: apagado(cartoes), acao: acao, acaoNoBotao: noBotao, escurecer: escurecer }
    }
    r = r || { veu: 0.4, apoio: L.texto, legenda: 1, acao: L.texto, acaoNoBotao: L.texto, escurecer: escuro }
    r.acaoNoVidro = destacar(nu, 0.9) || L.texto             // sem cartão por baixo: o destaque enquanto ainda parece cor; depois, a cor do texto
    r.legendaNoVidro = apagado(nu)
    return guardados[chave] = r
}
// cor: [r, g, b] em 8 bits, ou null; opacidade: a do vidro no nível em uso (1 = sólido)
function tons(cor, escuro, opacidade) {
    const tema = escuro ? "escuro" : "claro", chave = tema + opacidade.toFixed(3) + (cor ? cor.join() : "")
    if (guardados[chave]) return guardados[chave]
    const extremos = fundos(tema, opacidade, EXTREMOS), comuns = fundos(tema, opacidade, COMUNS), sobre = TEMAS[tema].sobre
    const base = cor || RESERVA[tema], todos = (c, f, meta) => f.every((x) => razao(c, x) >= meta)
    if (Object.keys(guardados).length > 60) guardados = {}
    const texto = ajustar(base, tema, (c) => todos(c, comuns, TEXTO) && todos(c, extremos, TEXTO_EXTREMO)), tudo = extremos.concat(comuns)
    // o símbolo dos botões marcados fica sobre o fundo deles: um pouco mais de luminosidade, na mesma cor
    const s = TEMAS[tema].sinal, sob = (l) => l.map((f) => compor(s, s[3], f))
    const noSinal = ajustar(texto, tema, (c) => razao(c, compor(s, s[3], TEMAS[tema].solido)) >= TEXTO && todos(c, sob(comuns), 4.2) && todos(c, sob(extremos), GRAFICO))
    return guardados[chave] = {
        cheio: ajustar(base, tema, (c) => razao(c, sobre) >= TEXTO && todos(c, extremos, GRAFICO)),
        // a parte cheia da barra também se separa do trilho, inclusive nos extremos
        barra: ajustar(base, tema, (c) => todos(c, extremos, GRAFICO) && todos(c, trilhos(tema, tudo), GRAFICO)),
        texto: texto,
        noSinal: noSinal,
        sobre: sobre
    }
}
