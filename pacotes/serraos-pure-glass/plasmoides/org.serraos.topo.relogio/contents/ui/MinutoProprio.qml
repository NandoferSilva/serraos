// SerraOS — hora do topo: reserva, para o caso de o relógio do Plasma não carregar (ver MinutoDoPlasma.qml).
// É o cronômetro que a hora usou até a 0.7.1: acerta no virar do minuto; na volta da suspensão pode levar
// até um minuto, e uma mudança de fuso também vale no minuto seguinte.
import QtQuick

Item {
    id: raiz
    signal virou()
    Timer {
        running: true
        interval: 1000
        onTriggered: {
            Date.timeZoneUpdated()
            raiz.virou()
            const d = new Date()
            interval = 60000 - (d.getSeconds() * 1000 + d.getMilliseconds()) + 50
            start()
        }
    }
}
