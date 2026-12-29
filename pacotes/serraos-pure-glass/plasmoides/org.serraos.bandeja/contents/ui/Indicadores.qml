// SerraOS — indicadores de volume, brilho, microfone e avisos rápidos (0.7.9): o conteúdo do SerraOS na janela nativa do Plasma.
// Num arquivo à parte: se o módulo faltar, só isto deixa de carregar, e o indicador e a bandeja seguem como estão.
import org.serraos.indicadores

Ligacao {
    ligado: !Nativo.doPlasma
    // os textos do próprio Plasma, para reconhecer quando ele diz "zero ou mudo"
    somMudo: i18ndc("plasmashell", "OSD informing that the system is muted, keep short", "Audio Muted")
    micMudo: i18ndc("plasmashell", "OSD informing that the microphone is muted, keep short", "Microphone Muted")
}
