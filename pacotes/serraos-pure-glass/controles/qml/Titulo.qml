// SerraOS — controles: o título do painel, com o peso dos títulos da Central de Controle.
import QtQuick

Traje {
    id: raiz
    Troca { de: raiz; target: raiz.alvo; property: "font.weight"; value: 625 }
    Troca { de: raiz; target: raiz.alvo; property: "font.letterSpacing"; value: -0.4 }
    // o Qt não devolve sozinho o espaço entre letras: um título já aberto ficava 7 px mais estreito depois de "controles voltar"
    function despir() { if (!ligado) return; ligado = false; visible = false; if (alvo) alvo.font.letterSpacing = 0 }
}
