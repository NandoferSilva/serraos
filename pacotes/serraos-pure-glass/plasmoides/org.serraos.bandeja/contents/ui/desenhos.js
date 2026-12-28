// SerraOS — bandeja do topo (0.7.6): símbolos da prévia aprovada (viewBox 24).
.pragma library
var tracos = {
    aleatorio: 'M3 6h2c6 0 7 12 13 12h3m-3-3 3 3-3 3M3 18h2q2.5 0 4-2.5M14 8q2-2 4-2h3m-3-3 3 3-3 3',
    repetir: 'M4 11V9a3 3 0 0 1 3-3h13l-3-3m3 3-3 3m3 4v2a3 3 0 0 1-3 3H4l3 3m-3-3 3-3',
    descer: 'M5 9l7 7 7-7', certo: 'M5 12l4 4L19 6', mais: 'M5 12h.2M12 12h.2M19 12h.2',
    musica: 'M10 17V6l10-3v12M10 17a3 2.6 0 1 1-6 0 3 2.6 0 1 1 6 0M20 15a3 2.6 0 1 1-6 0 3 2.6 0 1 1 6 0'
}
var cheios = {
    tocar: 'M6 4Q6 2 8 3l13 8q1 1 0 2L8 21q-2 1-2-1Z', pausar: 'M5.5 4h4.7v16H5.5Zm8.3 0h4.7v16h-4.7Z',
    proximo: 'M4 5l12 7-12 7Zm13 0h3v14h-3Z'
}
function svg(nome, cor) {
    var corpo
    if (nome === 'anterior') corpo = '<path fill="' + cor + '" transform="translate(24 0) scale(-1 1)" d="' + cheios.proximo + '"/>'
    else if (cheios[nome]) corpo = '<path fill="' + cor + '" d="' + cheios[nome] + '"/>'
    else corpo = '<path fill="none" stroke="' + cor + '" stroke-width="' + (nome === 'mais' ? 3 : 1.8) + '" stroke-linecap="round" stroke-linejoin="round" d="' + tracos[nome] + '"/>'
    return '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">' + corpo + '</svg>'
}
