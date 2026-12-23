// SerraOS — prova 0.6 r10: símbolo aprovado por cima do ícone nativo da bandeja. O ícone
// nativo continua lá, com as ligações dele (estado, clique, dica): só deixa de aparecer
// (escala 0) enquanto houver um desenho para o nome que ele está usando. Se o estado mudar
// para um sem desenho (mudo, desconectado…), o nativo volta sozinho.
import QtQuick
import org.serraos.topo
import "simbolos.js" as Simbolos

Item {
    id: raiz

    property Item icone: null        // Kirigami.Icon nativo
    property var entrega: null       // delegado do item da bandeja (para o nome publicado pelo app)
    property color cor: "white"
    property real escala: 1

    readonly property string nomeNativo: {
        // o delegado pode ser destruído antes deste item (app que sai da bandeja)
        try {
            const m = entrega ? entrega.model : null
            if (m && m.IconName) {
                return String(m.IconName)
            }
        } catch (e) {
            return ""
        }
        try {
            const s = icone ? icone.source : ""
            return typeof s === "string" ? s : String(s)
        } catch (e) {
            return ""
        }
    }
    readonly property string desenho: Vidro.simbolosSerra ? Simbolos.paraNome(nomeNativo) : ""
    readonly property bool usado: desenho !== ""

    function hex(c) {
        const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2)
        return "#" + h(c.r) + h(c.g) + h(c.b)
    }
    function esconderNativo() {
        if (icone) {
            icone.scale = usado ? 0 : 1
        }
    }
    onUsadoChanged: esconderNativo()
    onIconeChanged: esconderNativo()
    function anotar() {
        console.info("serraos-prova-06: símbolo", nomeNativo, "→", desenho || "(nativo)")
    }
    Component.onCompleted: {
        esconderNativo()
        anotar()
    }
    onNomeNativoChanged: Qt.callLater(anotar)
    Component.onDestruction: {
        try {
            if (icone) icone.scale = 1
        } catch (e) {}   // o ícone nativo já se foi com o item da bandeja
    }

    x: icone ? icone.x : 0
    y: icone ? icone.y : 0
    width: icone ? icone.width : 0
    height: icone ? icone.height : 0
    opacity: icone ? icone.opacity : 0
    rotation: icone ? icone.rotation : 0
    visible: usado && icone !== null && icone.visible

    Image {
        // 18 px alinhados ao pixel, no centro da caixa do ícone nativo
        width: Math.round(18 * raiz.escala)
        height: width
        x: Math.round((parent.width - width) / 2)
        y: Math.round((parent.height - height) / 2)
        rotation: raiz.nomeNativo.indexOf("arrow-up") === 0 ? 180 : 0
        source: raiz.usado ? "data:image/svg+xml;utf8," + encodeURIComponent(Simbolos.svg(raiz.desenho, raiz.hex(raiz.cor))) : ""
        sourceSize: Qt.size(width, height)
        smooth: true
    }
}
