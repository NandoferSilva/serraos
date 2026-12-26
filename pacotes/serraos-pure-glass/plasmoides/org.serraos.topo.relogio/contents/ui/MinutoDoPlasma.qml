// SerraOS — hora do topo: o minuto pelo relógio do Plasma.
//
// ÚNICO lugar do SerraOS que usa org.kde.plasma.clock. É um módulo do plasma-workspace, interno: o KDE não
// promete mantê-lo igual. Ele dá três coisas: o virar do minuto, o acerto na volta da suspensão e o aviso de
// mudança de fuso. Usamos só o tipo Clock e os sinais timeChanged e timeZoneChanged (conferidos no 6.8.4).
// Se um Plasma novo o mudar ou retirar, este arquivo deixa de carregar e a hora passa sozinha para
// MinutoProprio.qml. A cada atualização do Plasma: conferir hora, fuso e retomada na VM.
import QtQuick
import org.kde.plasma.clock as PlasmaClock

Item {
    signal virou()
    PlasmaClock.Clock {
        onTimeZoneChanged: Date.timeZoneUpdated()    // o JavaScript guarda o fuso; o Plasma avisa que mudou
        onTimeChanged: virou()
    }
}
