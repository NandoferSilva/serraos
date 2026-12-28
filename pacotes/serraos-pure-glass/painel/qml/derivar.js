// SerraOS — Pure Glass: os tons que saem da cor de destaque, por função, com leitura garantida sobre o vidro.
//  - Os fundos são os do próprio material (Material.qml e Cartao.qml; o trilho das barras e o sinal são os de Cores.qml) no nível em uso. Barras, botões, chaves e foco valem
//    até com preto ou branco puros atrás do vidro: uma janela escura ou clara pode estar ali. A barra também se separa do
//    próprio trilho ali. O texto em destaque sozinho vale 4,5:1 numa faixa larga de fundos; para valer também nos extremos sem
//    virar preto ou branco, ele ganha um calço: um pouco mais do material do painel, só atrás dele.
//  - Só a luminosidade muda, um passo por vez a partir da cor recebida; o matiz e a saturação (HSL) ficam. Cinza continua cinza.
//  - As contas são com os valores finais, em 8 bits (luminância relativa sRGB, a da WCAG).
.pragma library
const PASSOS = 256, GRAFICO = 3.1, TEXTO = 4.6              // metas 3 e 4,5, com folga para o desfoque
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
// quanto do material pôr atrás do texto (0 a 1) para ele ter a meta em qualquer fundo; camada: o que ainda vem por cima dele
function calco(cor, tema, superficies, camada) {
    for (let a = 0; a < 100; ++a)
        if (superficies.every((f) => { const c = compor(TEMAS[tema].solido, a / 100, f); return razao(cor, camada ? compor(camada, camada[3], c) : c) >= TEXTO })) return a / 100
    return 1
}
// cor: [r, g, b] em 8 bits, ou null; opacidade: a do vidro no nível em uso (1 = sólido)
function tons(cor, escuro, opacidade) {
    const tema = escuro ? "escuro" : "claro", chave = tema + opacidade.toFixed(3) + (cor ? cor.join() : "")
    if (guardados[chave]) return guardados[chave]
    const extremos = fundos(tema, opacidade, EXTREMOS), comuns = fundos(tema, opacidade, COMUNS), sobre = TEMAS[tema].sobre
    const base = cor || RESERVA[tema], todos = (c, f, meta) => f.every((x) => razao(c, x) >= meta)
    if (Object.keys(guardados).length > 60) guardados = {}
    const texto = ajustar(base, tema, (c) => todos(c, comuns, TEXTO) && todos(c, extremos, GRAFICO)), tudo = extremos.concat(comuns)
    const s = TEMAS[tema].sinal, noSinal = ajustar(texto, tema, (c) => tudo.every((f) => razao(c, compor(s, s[3], compor(TEMAS[tema].solido, 0.5, f))) >= TEXTO))   // com calço de até metade
    return guardados[chave] = {
        cheio: ajustar(base, tema, (c) => razao(c, sobre) >= TEXTO && todos(c, extremos, GRAFICO)),
        // a parte cheia da barra também se separa do trilho, inclusive nos extremos
        barra: ajustar(base, tema, (c) => todos(c, extremos, GRAFICO) && todos(c, trilhos(tema, tudo), GRAFICO)),
        texto: texto,
        calco: calco(texto, tema, tudo, null),
        noSinal: noSinal,                                            // o símbolo dos botões marcados, que têm fundo próprio
        calcoSinal: calco(noSinal, tema, tudo, TEMAS[tema].sinal),
        sobre: sobre
    }
}
