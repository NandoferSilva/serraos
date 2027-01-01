// SerraOS — controles: a grade Notificações e status. A altura das linhas e, com texto grande, uma coluna só,
// para os nomes caberem. A ordem e quem aparece são do Plasma.
import QtQuick

Traje {
    id: raiz
    readonly property bool larga: escala >= 1.3
    readonly property Item vista: alvo ? alvo.parent : null
    Troca { de: raiz; target: raiz.alvo; property: "cellHeight"; value: raiz.larga ? Math.round(36 * raiz.escala) : Math.max(raiz.alvo.delegateHeight || 0, Math.round(44 * raiz.escala)) }
    Troca { de: raiz; target: raiz.larga ? raiz.alvo : null; property: "cellWidth"; value: raiz.vista && raiz.vista.availableWidth !== undefined ? Math.floor(raiz.vista.availableWidth) : raiz.alvo.width }
}
