// SerraOS — apoio de leitura: mancha difusa (clara no tema claro, escura no escuro) atrás de um texto, para manter o
// contraste quando o vidro deixa passar um fundo escuro. Sem contorno marcado e sem caixa
// permanente: some quando a intensidade é zero (tema escuro, vidro baixo ou desligado).
import QtQuick
import QtQuick.Effects

RectangularShadow {
    property real intensidade: 0
    property int difusao: 0
    property bool escuro: false   // no tema escuro o apoio é escuro (preto), no claro é branco
    visible: intensidade > 0
    color: escuro ? Qt.rgba(0, 0, 0, intensidade) : Qt.rgba(1, 1, 1, intensidade)
    blur: difusao
    radius: height / 2
}
