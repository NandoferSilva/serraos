// SerraOS — indicadores (prova): não aparece no topo; só mantém ligado o conteúdo do SerraOS na janela nativa de volume, brilho e avisos rápidos.
import QtQuick
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.serraos.indicadores

PlasmoidItem {
    Plasmoid.status: PlasmaCore.Types.HiddenStatus
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    Ligacao {
        somMudo: i18ndc("plasmashell", "OSD informing that the system is muted, keep short", "Audio Muted")
        micMudo: i18ndc("plasmashell", "OSD informing that the microphone is muted, keep short", "Microphone Muted")
    }
}
