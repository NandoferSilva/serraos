// SerraOS — controles: o desenho do SerraOS sobre um controle nativo. O controle continua dono de tudo (valor, clique, teclado, leitor de
// tela, medidas): aqui se encobre só o desenho dele, por opacidade, e se pinta no mesmo lugar. Ao sair, cada peça volta ao que era.
import QtQuick
import org.serraos.painel

Item {
    id: traje
    objectName: "serraos-traje"
    property Item alvo: null
    property var roupa: null                 // Roupa.qml: cores e escala
    readonly property Cores cores: roupa ? roupa.cores : null
    readonly property real escala: roupa ? roupa.escala : 1
    property bool ligado: true
    // o Plasma mantém o foco onde o teclado o deixou, e ele continua valendo. Só o desenho do anel some quando o ponteiro anda, e volta com o Tab ou as setas
    readonly property bool comAnel: alvo !== null && alvo.visualFocus === true && roupa !== null && roupa.entrada.teclado
    function hex(c) { const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2); return "%23" + h(c.r) + h(c.g) + h(c.b) }      // para os desenhos em SVG
    enabled: false                           // nunca recebe o mouse nem o foco
    function despir() { if (!ligado) return; ligado = false; visible = false }
    Component.onDestruction: despir()
}
