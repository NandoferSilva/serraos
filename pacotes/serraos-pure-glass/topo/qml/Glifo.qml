// SerraOS — Pure Glass 0.6 · r7: símbolo do clima no topo (desenhos da prévia, viewBox 28,
// traço-base 1,95). Mantém os detalhes coloridos (sol, lua) e troca só o traço e a nuvem
// conforme a tinta. Com "borda", uma silhueta do mesmo desenho, na cor oposta e com o traço
// 2,4 unidades mais grosso (~1 px de cada lado a 23 px), vai por baixo do símbolo.
import QtQuick
import QtQuick.Effects
import org.kde.kirigami as Kirigami
import org.serraos.topo

Item {
    id: raiz

    property string tipo: "sol-nuvem"  // sol | sol-nuvem | nuvem | lua | chuva | trovoada | neve | sem-dados
    property string tinta: "branco"
    property string guarda: "normal"
    property color cor: tinta === "branco" ? "#FFFFFF" : "#1C1D20"
    property string acabamento: "normal"
    property color corBorda: "transparent"
    property real opacidadeBorda: 0
    readonly property bool comBorda: acabamento === "borda" && tinta !== "tema" && opacidadeBorda > 0 && !Paisagem.semEfeitos
    readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
    property real tamanho: 23 * escala

    implicitWidth: tamanho
    implicitHeight: tamanho

    readonly property bool claroSobre: tinta === "branco"
        || (tinta === "tema" && Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark)
    readonly property string traco: tinta === "tema" ? hex(Kirigami.Theme.textColor)
        : hex(cor)
    readonly property string raio: claroSobre ? "#ffd48c" : "#633500"
    readonly property string nuvemCor: claroSobre ? "#48617d" : "#f4f9fe"
    readonly property string destaque: traco

    function hex(c) {
        const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2)
        return "#" + h(c.r) + h(c.g) + h(c.b)
    }

    readonly property string nuvem: "M10.5 23a4.6 4.6 0 1 1 0-9.2 6 6 0 0 1 11.4 1.7A3.8 3.8 0 0 1 22 23Z"

    function desenho() {
        const sol = '<circle cx="10" cy="10" r="5.3" fill="#ffb32e" stroke="none"/>'
            + '<path stroke="' + raio + '" stroke-width="1.8" d="M10 1v1.6M1 10h1.6M3.6 3.6 4.8 4.8M16.4 3.6l-1.2 1.2M3.6 16.4l1.2-1.2M17.6 10H19"/>'
        const nuv = (x, y) => '<path transform="translate(' + x + ' ' + y + ')" d="' + nuvem + '" fill="' + nuvemCor + '" stroke-width="1.65"/>'
        switch (tipo) {
        case "sol": return '<g transform="translate(4 4)">' + sol + '</g>'
        case "sol-nuvem": return sol + nuv(0, 0)
        case "nuvem": return nuv(-2, -4.5)
        case "lua": return '<path fill="#ffd691" stroke="none" d="M14 2A10.4 10.4 0 1 0 25 16Q11 18 14 2Z"/>'
            + '<path stroke="none" fill="' + traco + '" d="m20 2 1.2 3.4L24.5 7l-3.3 1.2L20 12l-1.2-3.8L15.5 7l3.3-1.6Z"/>'
        case "chuva": return nuv(-2, -6) + '<path d="m9 20-2 4m8-4-2 4m8-4-2 4" stroke="' + destaque + '" stroke-width="2.2"/>'
        case "trovoada": return nuv(-2, -6) + '<path d="m15 18-3 4.5h4l-2 4" stroke="' + destaque + '" stroke-width="2"/>'
        case "neve": return nuv(-2, -6) + '<g fill="' + destaque + '" stroke="none"><circle cx="8" cy="23" r="1.4"/><circle cx="14" cy="24.5" r="1.4"/><circle cx="20" cy="23" r="1.4"/></g>'
        default: return '<path d="M5 18a5 5 0 0 1 2-9m5-4a7 7 0 0 1 9 6 5 5 0 0 1 3 8M10 20h6M3 3l22 22" stroke-width="2"/>'
        }
    }

    readonly property string svg: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="none" stroke="' + traco
        + '" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round">' + desenho() + '</svg>'

    // silhueta para a borda externa (todas as cores trocadas pela da borda, traço +2,4)
    readonly property string svgBorda: {
        const c = hex(corBorda)
        return svg.replace(/#[0-9a-fA-F]{6}/g, c)
                  .replace(/stroke="none"/g, 'stroke="' + c + '"')
                  .replace(/stroke-width="([0-9.]+)"/g, (m, w) => 'stroke-width="' + (parseFloat(w) + 2.4).toFixed(2) + '"')
    }
    Image {
        anchors.fill: parent
        visible: raiz.comBorda
        opacity: raiz.opacidadeBorda
        source: visible ? "data:image/svg+xml;utf8," + encodeURIComponent(raiz.svgBorda) : ""
        sourceSize: Qt.size(raiz.tamanho * 2, raiz.tamanho * 2)
        smooth: true
    }
    Image {
        id: imagem
        anchors.fill: parent
        source: "data:image/svg+xml;utf8," + encodeURIComponent(raiz.svg)
        sourceSize: Qt.size(raiz.tamanho * 2, raiz.tamanho * 2)
        smooth: true
        visible: raiz.tinta === "tema" || raiz.comBorda || Paisagem.semEfeitos || raiz.semReflexo
    }
    // prévia r6: branco = drop-shadow(0 1px .8px #020e1c a 61%)
    // o grafite não leva sombra: o reflexo branco previsto a 39% saía quase branco na tela e
    // duplicava a base da nuvem (r13; aprovado sem ele na r14)
    readonly property bool semReflexo: tinta === "grafite"
    MultiEffect {
        anchors.fill: imagem
        source: imagem
        visible: raiz.tinta !== "tema" && !raiz.comBorda && !Paisagem.semEfeitos && !raiz.semReflexo
        autoPaddingEnabled: true
        shadowEnabled: true
        blurMax: 4
        shadowBlur: raiz.guarda === "borda" ? 0.3 : (raiz.tinta === "branco" ? (Paisagem.branco === 1 ? 0.31 : 0.2) : 0.11)
        shadowVerticalOffset: raiz.guarda === "borda" ? 0 : (raiz.tinta === "branco" ? 1 : 0.6)
        shadowHorizontalOffset: 0
        shadowColor: raiz.tinta === "branco" ? (Paisagem.branco === 1 && raiz.guarda !== "borda" ? Qt.rgba(6 / 255, 18 / 255, 33 / 255, 0.44)
                                                                      : Qt.rgba(2 / 255, 14 / 255, 28 / 255, raiz.guarda === "borda" ? 0.9 : 0.61))
                                             : Qt.rgba(1, 1, 1, raiz.guarda === "borda" ? 0.9 : 0.39)
        shadowOpacity: 1
    }

    // nome do símbolo a partir do ícone que a fonte de clima informa (ícones do Breeze)
    function tipoDoIcone(nome) {
        nome = nome || ""
        if (!nome || nome.indexOf("none") >= 0) return "sem-dados"
        if (nome.indexOf("storm") >= 0) return "trovoada"
        if (nome.indexOf("snow") >= 0 || nome.indexOf("hail") >= 0 || nome.indexOf("flurries") >= 0) return "neve"
        if (nome.indexOf("shower") >= 0 || nome.indexOf("rain") >= 0 || nome.indexOf("drizzle") >= 0) return "chuva"
        if (nome.indexOf("fog") >= 0 || nome.indexOf("mist") >= 0 || nome.indexOf("haze") >= 0) return "nuvem"
        if (nome.indexOf("night") >= 0) return "lua"
        if (nome.indexOf("many-clouds") >= 0 || nome.indexOf("overcast") >= 0) return "nuvem"
        if (nome.indexOf("clouds") >= 0) return "sol-nuvem"
        if (nome.indexOf("clear") >= 0) return "sol"
        return "sol-nuvem"
    }
}
