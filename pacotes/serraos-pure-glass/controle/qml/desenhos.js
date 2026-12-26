// SerraOS — Central de Controle (0.7): símbolos da Central de Controle, copiados das prévias r2a e r4 (viewBox 24, traço 1,85).
.pragma library
var desenhos = {
    controle: 'M3 7h8m6 0h4M3 17h4m6 0h8M17 7a3 3 0 1 1-6 0 3 3 0 1 1 6 0M13 17a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
    ethernet: 'M4 4h16q2 0 2 2v9q0 2-2 2H4q-2 0-2-2V6q0-2 2-2M12 17v3M8 20h8',
    wifi: 'M2 8q10-8 20 0M5.5 12q6.5-5 13 0M9 16q3-2 6 0M12 19h.01',
    semRede: 'M3 3l18 18M3 8l1.3-.85M9 5q6-2 13 3M5.5 12q1.7-1.4 4-1.8M15 10.3q1.6.4 3.5 1.7M9 16q3-2 6 0M12 19h.01',
    bluetooth: 'M6 6l12 11-7 5V2l7 5L6 18',
    naoPerturbe: 'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0M8 12h8',
    brilho: 'M16 12a4 4 0 1 1-8 0 4 4 0 1 1 8 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5',
    som: 'M3 9h4l5-4v14l-5-4H3ZM16 9q3 3 0 6m3-9q5 6 0 12',
    mudo: 'M3 9h4l5-4v14l-5-4H3ZM16 10l5 5m0-5-5 5',
    bloquear: 'M7 10V7a5 5 0 0 1 10 0v3M6 10h12q2 0 2 2v7q0 2-2 2H6q-2 0-2-2v-7q0-2 2-2M12 14v3',
    energia: 'M12 2v9M6 5.9a9 9 0 1 0 12 0',
    voltar: 'm14.5 5-7 7 7 7',
    avancar: 'm9 5 7 7-7 7',
    fechar: 'm6 6 12 12M18 6 6 18',
    encerrar: 'M10 4H5q-2 0-2 2v12q0 2 2 2h5M10 12h11m-5-5 5 5-5 5',
    suspender: 'M20.9 13A9 9 0 1 1 11 3a7.9 7.9 0 0 0 9.9 10Z',
    reiniciar: 'M4 10a8 8 0 1 1 1 7M4 4v6h6',
    recolher: 'm5 15 7-7 7 7',
    espera: 'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0 M12 7v5l3 2',
    alerta: 'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0 M12 7v6m0 3v.25',
    certo: 'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0 M8 12l3 3 5-6',
    desfazer: 'M9 5l-6 6 6 6M4 11h10a6 6 0 0 1 6 6v2'
}
function svg(nome, cor, traco) {
    return '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="' + cor
        + '" stroke-width="' + traco + '" stroke-linecap="round" stroke-linejoin="round"><path d="' + (desenhos[nome] || '') + '"/></svg>'
}
