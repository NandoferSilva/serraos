// a leitura dos painéis da bandeja: em qualquer cor de destaque, tema e nível de vidro, 4,5:1 na conta, com preto ou branco puros atrás. node tests/piloto-04/leitura.mjs
import fs from 'node:fs'; import vm from 'node:vm'; import { fileURLToPath } from 'node:url'
const c = {}; vm.createContext(c); vm.runInContext(fs.readFileSync(fileURLToPath(new URL('../../pacotes/serraos-pure-glass/painel/qml/derivar.js', import.meta.url)), 'utf8').replace('.pragma library', '') + ';Object.assign(this,{leitura,tons,razao,compor,fundos,TEMAS,LEITURA,FUNDO})', c)
let n = 0, ruim = [], pior = 99, veus = new Set()
const cores = [[177, 145, 44], [177, 146, 47], [58, 123, 213], [0, 211, 184], [128, 128, 128], [0, 0, 0], [255, 255, 255]]
for (let h = 0; h < 360; h += 15) for (const s of [0.35, 0.7, 1]) for (const l of [0.3, 0.5, 0.75]) { const a = s * Math.min(l, 1 - l), f = (k) => { const x = (k + h / 30) % 12; return Math.round(255 * (l - a * Math.max(-1, Math.min(x - 3, 9 - x, 1)))) }; cores.push([f(0), f(8), f(4)]) }
for (const cor of [null, ...cores]) for (const escuro of [true, false]) for (const k of [0, 0.24, escuro ? 0.32 : 0.38, escuro ? 0.40 : 0.44]) {
    const o = 1 - 0.65 * k, tema = escuro ? 'escuro' : 'claro', T = c.TEMAS[tema], L = c.LEITURA[tema], r = c.leitura(cor, escuro, o); veus.add(`${tema} ${k} véu ${r.veu.toFixed(2)}`)
    for (const atras of [0, 255]) { const v = c.compor(T.solido, o, [atras, atras, atras])
        for (const f of [v, o < 1 ? c.compor([255, 255, 255], T.luz, v) : v]) {
            const cartao = c.compor(L.veu, r.veu, c.compor(T.cartao, T.cartao[3], f)), botao = r.escurecer ? c.compor(c.FUNDO, c.FUNDO[3], cartao) : c.compor(L.botao, L.botao[3], cartao)
            for (const [q, a, b] of [['título', r.apoio, cartao], ['texto', L.texto, cartao], ['ação', r.acao, cartao], ['botão', r.acaoNoBotao, botao], ['fora do cartão', r.acaoNoVidro, f], ['legenda', c.compor(L.texto, r.legenda, cartao), cartao]]) { ++n; const x = c.razao(a, b); pior = Math.min(pior, x); if (x < 4.5) ruim.push([q, x.toFixed(2), tema, k, String(cor), atras]) }
        } }
}
console.log(n, 'pares · menor', pior.toFixed(2), '· abaixo de 4,5:', ruim.length, ruim.slice(0, 8)); console.log([...veus].sort().join('\n')); if (ruim.length) process.exit(1)
