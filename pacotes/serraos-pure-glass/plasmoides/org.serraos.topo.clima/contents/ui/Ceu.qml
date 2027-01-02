// SerraOS — Tempo: os desenhos do céu no painel, da prévia do Piloto 07 (SerraOS-Piloto-07-Tempo.html, aprovada em 02/01/2027).
// O símbolo do topo é outro (Glifo, de org.serraos.topo): menor, e com a cor que o papel de parede pede.
import QtQuick

Item {
    id: raiz
    property string icone                    // o nome que vem da fonte do tempo: weather-clear-night, weather-showers...
    property bool escuro: false
    property real tamanho: 29
    width: tamanho
    height: tamanho

    readonly property bool noite: icone.indexOf("night") >= 0
    readonly property string tipo: {
        const n = icone, tem = (...l) => l.some((x) => n.indexOf(x) >= 0)
        if (n === "" || tem("none")) return "nada"
        if (tem("storm")) return "trovoada"
        if (tem("snow", "hail", "freezing")) return "neve"
        if (tem("shower", "rain")) return "chuva"
        if (tem("fog", "mist", "haze")) return "nevoa"
        if (tem("overcast", "many-clouds")) return "nublado"
        if (tem("clouds")) return "parcial"
        return tem("clear") ? "limpo" : "nublado"
    }
    readonly property string chuva: escuro ? "#83d8ff" : "#1163ac"
    readonly property string ceu: noite
        ? '<path d="M41 6a17 17 0 1 0 16 21A17 17 0 0 1 41 6Z" fill="#ffe2a3"/><path fill="#fff3cf" d="m52 4 1.4 4.6L58 10l-4.6 1.4L52 16l-1.4-4.6L46 10l4.6-1.4Z"/>'
        : '<g stroke="#e59b19" stroke-width="2.7" stroke-linecap="round"><path d="M39 2v4m0 30v4M20 21h4m30 0h5M26 8l3 3m20 20 3 3m0-26-3 3M26 34l3-3"/></g><circle cx="39" cy="21" r="11" fill="#ffca54" stroke="#e49923" stroke-width="1.5"/>'
    readonly property string nuvem: '<path d="M16 46a10.5 10.5 0 0 1-1.8-20.8A15.1 15.1 0 0 1 43 27a9.7 9.7 0 1 1 2 19Z" fill="' + (escuro ? "#d7e7fa" : "#f5fbff") + '" stroke="' + (escuro ? "#f2f7ff" : "#4a647c")
        + '" stroke-width="2.3"/><path d="M9 40q20 4 44-2-2 7-9 7H16q-5 0-7-5" fill="#7fa6c0" opacity=".25"/>'
    function desenho() {
        switch (tipo) {
        case "limpo": return '<g transform="translate(-16 6) scale(1.22)">' + ceu + '</g>'
        case "parcial": return ceu + nuvem
        case "chuva": return nuvem + '<path d="M18 51l-3 6m16-6-3 6m16-6-3 6" stroke="' + chuva + '" stroke-width="3" stroke-linecap="round"/>'
        case "trovoada": return nuvem + '<path d="M30 37h10L30 49h6L21 62l6-12h-5Z" fill="#ffd469" stroke="#ae7616" stroke-width="1"/>'
        case "neve": return nuvem + '<g fill="' + chuva + '"><circle cx="17" cy="54" r="2.6"/><circle cx="30" cy="57" r="2.6"/><circle cx="43" cy="54" r="2.6"/></g>'
        case "nevoa": return nuvem + '<path d="M14 52h32M20 58h24" stroke="' + chuva + '" stroke-width="3" stroke-linecap="round"/>'
        case "nublado": return nuvem
        }
        return nuvem + '<path d="M12 54 52 10" stroke="' + chuva + '" stroke-width="3" stroke-linecap="round"/>'
    }
    Image {
        anchors.fill: parent
        source: raiz.visible ? "data:image/svg+xml;utf8," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">' + raiz.desenho() + '</svg>') : ""
        sourceSize: Qt.size(Math.ceil(raiz.tamanho * 2), Math.ceil(raiz.tamanho * 2))
    }
}
