// SerraOS — controles: a grade Notificações e status. Só a altura das linhas; as colunas, a ordem e quem aparece são do Plasma.
import QtQuick

Traje {
    id: raiz
    Troca { de: raiz; target: raiz.alvo; property: "cellHeight"; value: Math.max(raiz.alvo.delegateHeight || 0, Math.round(44 * raiz.escala)) }
}
