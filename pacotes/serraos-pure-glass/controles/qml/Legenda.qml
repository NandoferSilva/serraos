// SerraOS — controles: um texto auxiliar, que o Plasma esmaece por opacidade. Aqui ele só fica menos apagado, e só no quanto a leitura pede;
// a cor continua a dele, inclusive quando o Plasma a troca para avisar de uma falha.
import QtQuick

Traje {
    id: raiz
    property bool noVidro: false             // fora dos cartões
    property bool cheia: false               // a recusa de uma unidade, que precisa ser lida
    readonly property real minima: cheia ? 1 : noVidro ? cores.lidas.legendaNoVidro : cores.lidas.legenda
    Troca { de: raiz; target: raiz.minima > 0.76 ? raiz.alvo : null; property: "opacity"; value: raiz.minima }
}
