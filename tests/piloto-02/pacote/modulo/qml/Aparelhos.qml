// SerraOS — indicadores: a saída e a entrada de som preferidas, pelo mesmo módulo do miniaplicativo de volume. Só leitura, por
// avisos. Num arquivo à parte: se o módulo do KDE faltar, só este deixa de carregar, e as mensagens do Plasma valem como vêm.
import QtQuick
import org.kde.plasma.private.volume

QtObject {
    id: raiz
    signal mexeu(string tipo)
    component Fonte: QtObject {
        id: fonte
        required property string tipo
        property var alvo: null
        readonly property int volume: alvo ? Math.round(alvo.volume / PulseAudio.NormalVolume * 100) : -1
        readonly property bool mudo: alvo ? alvo.muted : false
        property double nivelEm: 0           // quando o nível mudou pela última vez, e quando deixou de estar mudo
        property double reativadoEm: 0
        onVolumeChanged: { nivelEm = Date.now(); raiz.mexeu(tipo) }
        onMudoChanged: { if (mudo) nivelEm = 0; else reativadoEm = Date.now(); raiz.mexeu(tipo) }
        onAlvoChanged: { nivelEm = 0; reativadoEm = 0; raiz.mexeu(tipo) }
    }
    // sem o tipo na propriedade, como o KDE faz na barra de tarefas: o reprodutor de mídia tem outra classe com este mesmo nome,
    // e, quando ele carrega antes, o Qt recusaria esta
    readonly property QtObject ajustes: GlobalConfig { }
    readonly property int limite: ajustes.raiseMaximumVolume ? 150 : 100      // só para começar: cada mensagem traz o seu
    readonly property Fonte som: Fonte { tipo: "som"; alvo: PreferredDevice.sink }
    readonly property Fonte mic: Fonte { tipo: "mic"; alvo: PreferredDevice.source }
}
