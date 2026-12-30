// SerraOS — controles: o título do painel, com o peso dos títulos da Central de Controle.
import QtQuick

Traje {
    id: raiz
    Troca { de: raiz; target: raiz.alvo; property: "font.weight"; value: 625 }
    Troca { de: raiz; target: raiz.alvo; property: "font.letterSpacing"; value: -0.4 }
}
