// SerraOS — Tempo: o fundo do cartão, com o céu e a serra (Vetores/serra.svg do Piloto 07). Um desenho parado: só é refeito quando o
// cartão muda de tamanho ou o tema troca. O céu acompanha o tema, e não a hora.
import QtQuick

Item {
    id: raiz
    property bool escuro: false
    property real raio: 14
    property real parte: 0.51                // quanto da altura a serra ocupa
    property string texto: "#F3F7FC"         // a camada mais ao fundo usa a cor do texto
    property color base: "#21303E"           // o lado do texto, por cima do céu
    property color fio: "transparent"

    // um gradiente do CSS (graus a partir do alto, no sentido do relógio) nas coordenadas do SVG
    function gradiente(id, graus, passos) {
        const a = graus * Math.PI / 180, s = Math.sin(a), c = Math.cos(a), m = (Math.abs(width * s) + Math.abs(height * c)) / 2
        return '<linearGradient id="' + id + '" gradientUnits="userSpaceOnUse" x1="' + (width / 2 - s * m) + '" y1="' + (height / 2 + c * m) + '" x2="' + (width / 2 + s * m) + '" y2="' + (height / 2 - c * m) + '">'
            + passos.map((p) => '<stop offset="' + p[0] + '" stop-color="' + p[1] + '" stop-opacity="' + p[2] + '"/>').join("") + '</linearGradient>'
    }
    // as camadas que chegam aos cantos de baixo terminam na curva do cartão
    function camada(alto, rx, ry) { return alto + "V" + (90 - ry) + "A" + rx + " " + ry + " 0 0 1 " + (350 - rx) + " 90H" + rx + "A" + rx + " " + ry + " 0 0 1 0 " + (90 - ry) + "Z" }
    function desenho() {
        const h = height * parte, rx = raio * 350 / width, ry = raio * 90 / h, b = String(base)
        const forma = '<rect width="' + width + '" height="' + height + '" rx="' + raio + '" fill="url(#'
        return '<svg xmlns="http://www.w3.org/2000/svg" width="' + width + '" height="' + height + '" viewBox="0 0 ' + width + ' ' + height + '"><defs>'
            + (escuro ? gradiente("c", 165, [[0, "#18365e", 0.667], [0.6, "#41648b", 0.588], [1, "#fdbb80", 0.549]]) + gradiente("l", 110, [[0.23, b, 0.58], [0.84, b, 0]])
                      : gradiente("c", 175, [[0, "#c4e1ff", 0.949], [0.52, "#dcebf9", 0.878], [1, "#ffdfbc", 0.871]]) + gradiente("l", 115, [[0.12, b, 0.8], [0.76, b, 0]]))
            + '</defs>' + forma + 'c)"/>' + forma + 'l)"/><g transform="translate(0 ' + (height - h) + ') scale(' + width / 350 + ' ' + h / 90 + ')">'
            + '<path fill="' + texto + '" opacity=".13" d="' + camada("M0 70L40 62 80 75 150 58 169 46 184 48 202 35 210 38 225 27 235 32 253 26 295 42 321 36 343 20 350 24", rx, ry) + '"/>'
            + '<path fill="#567d94" opacity=".62" d="' + camada("M0 82L55 66 86 73 141 68 172 55 189 57 214 41 221 43 229 39 257 50 284 39 293 29 303 24 314 10 327 18 335 17 350 25", rx, ry) + '"/>'
            + '<path fill="#325670" opacity=".83" d="' + camada("M0 69L45 77 78 72 109 79 149 74 183 63 208 60 240 39 249 36 264 19 275 14 285 25 293 40 302 38 310 44 325 45 350 54", rx, ry) + '"/>'
            + '<path fill="#7495aa" opacity=".64" d="M171 90L218 77 244 69 249 49 264 19 275 14 263 34 263 48 256 65 265 63 295 80 310 90Z"/>'
            + '<path fill="#182f44" d="' + camada("M0 78L45 83 79 78 123 84 165 77 194 79 221 73 252 70 275 61 300 62 331 44 350 42", rx, ry) + '"/></g></svg>'
    }
    Image {
        anchors.fill: parent
        source: raiz.visible && raiz.width > 0 && raiz.height > 0 ? "data:image/svg+xml;utf8," + encodeURIComponent(raiz.desenho()) : ""
        sourceSize: Qt.size(Math.ceil(raiz.width * 2), Math.ceil(raiz.height * 2))
    }
    Rectangle { anchors.fill: parent; radius: raiz.raio; color: "transparent"; border.width: 1; border.color: raiz.fio }
}
