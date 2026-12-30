// SerraOS — avisos: símbolos do estudo 02 (viewBox 24), os mesmos da Central e do reprodutor.
.pragma library
var tracos = {
    ajustes: 'M3 7h8m6 0h4M3 17h4m6 0h8M17 7a3 3 0 1 1-6 0 3 3 0 1 1 6 0M13 17a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
    fechar: 'm6 6 12 12M18 6 6 18', recolher: 'M5 15l7-7 7 7', descer: 'M5 9l7 7 7-7', restaurar: 'M7 17 17 7M9 7h8v8', minimizar: 'M6 12h12',
    mais: 'M5 12h.2M12 12h.2M19 12h.2', alerta: 'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 7v6m0 3v.25', enviar: 'M4 12 20 4l-5 16-3.5-6.5ZM11.5 13.5 20 4'
}
var cheios = { tocar: 'M6 4Q6 2 8 3l13 8q1 1 0 2L8 21q-2 1-2-1Z', pausar: 'M5.5 4h4.7v16H5.5Zm8.3 0h4.7v16h-4.7Z', parar: 'M7.5 5.5h9q2 0 2 2v9q0 2-2 2h-9q-2 0-2-2v-9q0-2 2-2Z' }
function svg(nome, cor) {
    var corpo = cheios[nome] ? '<path fill="' + cor + '" d="' + cheios[nome] + '"/>'
        : '<path fill="none" stroke="' + cor + '" stroke-width="' + (nome === 'mais' ? 3 : 1.85) + '" stroke-linecap="round" stroke-linejoin="round" d="' + (tracos[nome] || '') + '"/>'
    return '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">' + corpo + '</svg>'
}
