// SerraOS — indicadores: símbolos. O som é o do estudo Volume Geral 01 (caixa 20); o sol, o da Central de Controle (caixa 24).
// O microfone não existia na família: foi desenhado para esta prova, com o mesmo traço e as mesmas pontas.
.pragma library
const CAIXA_SOM = 'M2 7h3l4.6-4v14L5 13H2Z'
var desenhos = {
    som0: [20, CAIXA_SOM],
    som1: [20, CAIXA_SOM + 'M13.4 6.7a4.5 4.5 0 0 1 0 6.6'],
    som2: [20, CAIXA_SOM + 'M12.9 6.8a4.4 4.4 0 0 1 0 6.4M15.5 4a8.2 8.2 0 0 1 0 12'],
    mudo: [20, CAIXA_SOM + 'M13.2 7.55l4.9 4.9m0-4.9-4.9 4.9'],
    brilho: [24, 'M16 12a4 4 0 1 1-8 0 4 4 0 1 1 8 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5'],
    mic: [24, 'M12 2.5a3.2 3.2 0 0 1 3.2 3.2v5.6a3.2 3.2 0 0 1-6.4 0V5.7A3.2 3.2 0 0 1 12 2.5M5.6 11a6.4 6.4 0 0 0 12.8 0M12 17.4v4M8.8 21.4h6.4'],
    micMudo: [24, 'M3.5 3.5l17 17M8.8 8.8v2.5a3.2 3.2 0 0 0 4.9 2.7M15.2 10.6V5.7a3.2 3.2 0 0 0-6.1-1.4M5.6 11a6.4 6.4 0 0 0 10.2 5.1M18.4 11q0 1.1-.3 2.1M12 17.4v4M8.8 21.4h6.4']
}
// traco: na tela, em px de um símbolo de 19 px, igual para as duas caixas
function svg(nome, cor, traco) {
    const d = desenhos[nome]
    return '<svg xmlns="http://www.w3.org/2000/svg" width="' + d[0] + '" height="' + d[0] + '" viewBox="0 0 ' + d[0] + ' ' + d[0] + '" fill="none" stroke="' + cor
        + '" stroke-width="' + (traco * d[0] / 20).toFixed(3) + '" stroke-linecap="round" stroke-linejoin="round"><path d="' + d[1] + '"/></svg>'
}
