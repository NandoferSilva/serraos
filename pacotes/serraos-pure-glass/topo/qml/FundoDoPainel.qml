// SerraOS — Pure Glass 0.6 · r6: topo livre. O próprio Plasma deixa de desenhar o fundo, a borda, a
// sombra e o desfoque do painel quando o contêiner pede "sem fundo" (Panel.qml e PanelView
// tratam esse caso). Nada de arquivos do KDE alterados: a dica vale só enquanto o miniaplicativo
// estiver no painel e não é gravada. Com uma janela encostada no painel (modo adaptativo), volta
// ao fundo sólido do tema, e os textos passam a usar a cor do tema.
import QtQuick
import org.kde.plasma.core as PlasmaCore

QtObject {
    id: raiz

    property var plasmoide
    property bool ativo: true
    readonly property bool opaco: plasmoide ? (plasmoide.containmentDisplayHints & PlasmaCore.Types.ContainmentPrefersOpaqueBackground) !== 0 : false

    function aplicar() {
        const c = plasmoide ? plasmoide.containment : null
        if (!c) {
            return
        }
        const h = (ativo && !opaco) ? PlasmaCore.Types.NoBackground : PlasmaCore.Types.StandardBackground
        if (c.backgroundHints !== h) {
            c.backgroundHints = h
        }
    }
    onOpacoChanged: aplicar()
    onAtivoChanged: aplicar()
    onPlasmoideChanged: aplicar()
    Component.onCompleted: aplicar()
}
