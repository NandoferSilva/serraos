// SerraOS — apoio de leitura: mancha clara e difusa atrás de um texto, para manter o
// contraste quando o vidro deixa passar um fundo escuro. Sem contorno marcado e sem caixa
// permanente: some quando a intensidade é zero (tema escuro, vidro baixo ou desligado).
import QtQuick
import QtQuick.Effects

RectangularShadow {
    property real intensidade: 0
    property int difusao: 0
    visible: intensidade > 0
    color: Qt.rgba(1, 1, 1, intensidade)
    blur: difusao
    radius: height / 2
}
