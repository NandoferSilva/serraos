// Piloto 02: leitura do que é novo (texto, símbolos, alertas e barra) sobre o vidro dos quatro níveis. node tests/piloto-02/tons.mjs
import fs from 'fs'
const raiz = new URL('../../pacotes/serraos-pure-glass/painel/qml/derivar.js', import.meta.url)
const D = new Function(fs.readFileSync(raiz, 'utf8').replace('.pragma library', '') + ';return {tons,fundos,trilhos,razao,compor,TEMAS,EXTREMOS,COMUNS}')()
const A = { claro: { off: 1, low: 1 - .65 * .24, medium: 1 - .65 * .38, high: 1 - .65 * .44 }, escuro: { off: 1, low: 1 - .65 * .24, medium: 1 - .65 * .32, high: 1 - .65 * .40 } }
// as cores de alerta saem do próprio Indicador.qml
const AL = eval('(' + fs.readFileSync(new URL('../../pacotes/serraos-pure-glass/indicadores/qml/Indicador.qml', import.meta.url), 'utf8').match(/alertas: \(([\s\S]*?)\)\n/)[1] + ')')
const C = { claro: { texto: () => '#172635', aviso: (nv) => AL.claro[nv][0], perigo: (nv) => AL.claro[nv][1] }, escuro: { texto: () => '#F3F7FC', aviso: (nv) => AL.escuro[nv][0], perigo: (nv) => AL.escuro[nv][1] } }
// o vidro puro, com e sem a luz do alto: o indicador não tem os cartões da Central
const vidros = (t, o, tras) => tras.flatMap((a) => { const v = D.compor(D.TEMAS[t].solido, o, [a, a, a]); return o < 1 ? [v, D.compor([255, 255, 255], 0.05, v)] : [v] })
const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)); let pior = 99, comum = 99, barra = 99
for (const t in A) for (const [n, c] of Object.entries(C[t])) {
    const l = Object.entries(A[t]).map(([nv, o]) => { const m = (q) => Math.min(...vidros(t, o, q).map((f) => D.razao(rgb(c(nv)), f))); const x = m(D.EXTREMOS); pior = Math.min(pior, x); comum = Math.min(comum, m(D.COMUNS)); return `${nv} ${m(D.COMUNS).toFixed(1)} (extremo ${x.toFixed(1)})` })
    console.log(t.padEnd(7), n.padEnd(7), l.join('  '))
}
for (const t in A) for (const [nv, o] of Object.entries(A[t])) for (const cor of [[177, 146, 47], [61, 174, 233], [224, 27, 36], [128, 128, 128]]) {
    const b = D.tons(cor, t === 'escuro', o).barra; for (const f of D.trilhos(t, vidros(t, o, D.EXTREMOS))) barra = Math.min(barra, D.razao(b, f))
}
console.log('texto, símbolo e alerta: pior em fundo comum', comum.toFixed(2), '· com preto ou branco puros atrás', pior.toFixed(2), '· pior barra contra o trilho', barra.toFixed(2))
if (comum < 4.5 || pior < 3.8 || barra < 3) { console.log('FALHOU'); process.exit(1) }
