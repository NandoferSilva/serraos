// SerraOS — Pure Glass: cores dos painéis do topo nos dois temas (valores da prévia r2a). O destaque é o do sistema,
// com o tom de cada função calculado em derivar.js; o vidro, os textos, os cartões e os alertas não mudam com ele.
import QtQuick
import org.serraos.topo
import "derivar.js" as Derivar

QtObject {
    property bool escuro: false
    function rgba(r, g, b, a) { return Qt.rgba(r / 255, g / 255, b / 255, a / 255) }

    readonly property color texto: escuro ? "#F3F7FC" : "#172635"
    readonly property color apoio: escuro ? "#C5D3E1" : "#3E4F5E"
    readonly property color cartao: escuro ? rgba(203, 230, 255, 0x12) : rgba(255, 255, 255, 0x61)
    readonly property color cartaoSobre: escuro ? rgba(207, 231, 255, 0x28) : rgba(206, 211, 215, 0x70)
    readonly property color cartaoBorda: rgba(188, 213, 229, 0x1f)
    readonly property color solido: escuro ? "#26333F" : "#F0F4F7"
    // ---- do destaque do sistema
    readonly property real opacidade: !Vidro.desfoque ? 1 : 1 - 0.65 * ({ low: 0.24, medium: escuro ? 0.32 : 0.38, high: escuro ? 0.40 : 0.44 }[Vidro.nivel] || 0)
    readonly property var recebida: Destaque.cor.valid ? [Destaque.cor.r, Destaque.cor.g, Destaque.cor.b].map((v) => Math.round(v * 255)) : null
    readonly property var tons: Derivar.tons(recebida, escuro, opacidade)
    function leitura() { return Derivar.leitura(recebida, escuro, opacidade) }       // só para os painéis da bandeja (org.serraos.controles)
    function de(t) { return rgba(t[0], t[1], t[2], 255) }
    readonly property color destaque: de(tons.cheio)            // anel de foco e chave ligada: 3:1 com o painel
    readonly property color destaqueBarra: de(tons.barra)       // barras: 3:1 com o painel e com o trilho
    readonly property color destaqueTexto: de(tons.texto)       // textos e símbolos finos: 4,5:1
    readonly property color destaqueSinal: de(tons.noSinal)     // o mesmo, sobre o fundo de um botão marcado
    readonly property color acao: destaque                      // botão principal, disco ligado, dia escolhido
    readonly property color sobreAcao: de(tons.sobre)           // o símbolo ou o texto em cima deles: 4,5:1
    readonly property color simbolo: escuro ? "#DFEBFA" : "#233745"
    readonly property color alerta: escuro ? "#FFCF83" : "#945009"                       // aviso de saída (r4)
    readonly property color alertaFundo: escuro ? Qt.rgba(246 / 255, 190 / 255, 89 / 255, 0.12) : Qt.rgba(216 / 255, 157 / 255, 37 / 255, 0.16)
    readonly property color trilho: escuro ? rgba(203, 227, 255, 0x32) : rgba(41, 66, 90, 0x30)
    readonly property color trilhoBarra: escuro ? rgba(203, 227, 255, 0x24) : rgba(41, 66, 90, 0x24)    // só o das barras
    readonly property color moldura: rgba(255, 255, 255, escuro ? 0x34 : 0x85)
    readonly property color linha: escuro ? rgba(255, 255, 255, 0x26) : rgba(23, 41, 60, 0x24)
    readonly property color sobre: escuro ? rgba(255, 255, 255, 0x16) : rgba(16, 37, 49, 0x14)
}
