// SerraOS — Central de Controle (0.7): cores da Central de Controle nos dois temas (valores da prévia r2a).
import QtQuick

QtObject {
    property bool escuro: false
    function rgba(r, g, b, a) { return Qt.rgba(r / 255, g / 255, b / 255, a / 255) }

    readonly property color texto: escuro ? "#F3F7FC" : "#172635"
    readonly property color apoio: escuro ? "#C5D3E1" : "#3E4F5E"
    readonly property color cartao: escuro ? rgba(203, 230, 255, 0x12) : rgba(255, 255, 255, 0x61)
    readonly property color cartaoSobre: escuro ? rgba(207, 231, 255, 0x28) : rgba(206, 211, 215, 0x70)
    readonly property color cartaoBorda: rgba(188, 213, 229, 0x1f)
    readonly property color solido: escuro ? "#26333F" : "#F0F4F7"
    readonly property color destaque: escuro ? "#A7D5FF" : "#155E99"
    readonly property color simbolo: escuro ? "#DFEBFA" : "#233745"
    readonly property color discoAtivo: escuro ? "#A7D5FF" : "#216DA5"
    readonly property color simboloAtivo: escuro ? "#194D76" : "#D7EDFF"
    readonly property color alerta: escuro ? "#FFCF83" : "#945009"                       // aviso de saída (r4)
    readonly property color alertaFundo: escuro ? Qt.rgba(246 / 255, 190 / 255, 89 / 255, 0.12) : Qt.rgba(216 / 255, 157 / 255, 37 / 255, 0.16)
    readonly property color acao: escuro ? "#A7D5FF" : "#216DA5"
    readonly property color sobreAcao: escuro ? "#112F48" : "#FFFFFF"
    readonly property color trilho: escuro ? rgba(203, 227, 255, 0x32) : rgba(41, 66, 90, 0x30)
    readonly property color moldura: rgba(255, 255, 255, escuro ? 0x34 : 0x85)
    readonly property color linha: escuro ? rgba(255, 255, 255, 0x26) : rgba(23, 41, 60, 0x24)
    readonly property color sobre: escuro ? rgba(255, 255, 255, 0x16) : rgba(16, 37, 49, 0x14)
}
