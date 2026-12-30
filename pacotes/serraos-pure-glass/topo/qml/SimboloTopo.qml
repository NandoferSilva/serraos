// SerraOS — Pure Glass 0.6 · r10: símbolo aprovado por cima do ícone nativo da bandeja. O ícone
// nativo continua lá, com as ligações dele (estado, clique, dica): só deixa de aparecer
// (uma transformação, à parte da escala dele) enquanto houver um desenho para o nome que ele está usando. Se o estado mudar
// para um sem desenho (sem dispositivo, desconectado…), o nativo volta sozinho.
import QtQuick
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.workspace.components as PlasmaWorkspace
import org.serraos.topo
import "simbolos.js" as Simbolos

Item {
    id: raiz

    property Item icone: null        // Kirigami.Icon nativo
    property var entrega: null       // delegado do item da bandeja (para o nome publicado pelo app)
    property color cor: "white"
    property real escala: 1

    readonly property string nomeNativo: {
        // o delegado pode ser destruído antes deste item (app que sai da bandeja)
        try {
            const m = entrega ? entrega.model : null
            if (m && m.IconName) {
                return String(m.IconName)
            }
        } catch (e) {
            return ""
        }
        try {
            const s = icone ? icone.source : ""
            return typeof s === "string" ? s : String(s)
        } catch (e) {
            return ""
        }
    }
    // de quem é o ícone (nome do miniaplicativo do Plasma, ou o Id do app)
    readonly property string origem: {
        try {
            return entrega ? String(entrega.itemId) : ""
        } catch (e) {
            return ""
        }
    }
    // o áudio do Plasma usa o mesmo ícone "mudo" quando não há dispositivo de saída; ali a dica
    // vira só o nome do miniaplicativo. Sem dispositivo (ou sem como saber), fica o nativo.
    readonly property bool mudoDeVerdade: {
        try {
            const a = entrega ? entrega.applet : null
            return origem === "org.kde.plasma.volume" && a !== null && ("displayName" in a) && a.toolTipMainText !== a.displayName
        } catch (e) {
            return false
        }
    }
    // o Plasma usa o ícone de Caps Lock também para Shift, Ctrl, Alt… presos (teclas de aderência)
    readonly property bool soCapsLock: {
        try {
            const a = entrega ? entrega.applet : null
            return a !== null && ("capsLockState" in a) && a.capsLockState && a.capsLockState.locked === true && a.anyModifierActive === false
        } catch (e) {
            return false
        }
    }
    // desenhos que valem só em parte dos estados em que o Plasma usa o mesmo ícone. Na dúvida, o nativo.
    readonly property bool estadoClaro: {
        try {
            const a = entrega ? entrega.applet : null
            const n = Simbolos.paraNome(nomeNativo, origem)
            if (n === "serra-vault-open") return a.plasmoid.status === PlasmaCore.Types.ActiveStatus   // há cofre aberto
            if (n === "serra-virtual-keyboard-off") return a.state === "disabled"   // e não "abre sozinho" ou indisponível
            if (n.indexOf("serra-wifi-") === 0 || n === "serra-network-wired-disconnected") return a.plasmoid.busy === false
            return true
        } catch (e) {
            return false
        }
    }
    // número sobre o ícone (trabalhos na impressora): o do Plasma é filho do ícone nativo e some com ele
    readonly property string numero: {
        try {
            const a = entrega ? entrega.applet : null
            return a !== null && ("badgeText" in a) ? String(a.badgeText) : ""
        } catch (e) {
            return ""
        }
    }
    readonly property string desenho: {
        const d = Simbolos.paraNome(nomeNativo, origem)
        if (d === "serra-volume-muted" && !mudoDeVerdade) return ""
        if (d === "serra-caps-lock" && !soCapsLock) return ""
        if (d !== "" && !estadoClaro) return ""
        return d
    }
    readonly property bool usado: desenho !== ""

    // o peso do traço segue a cor que aparece na tela, não o tema
    readonly property bool corEscura: 0.2126 * cor.r + 0.7152 * cor.g + 0.0722 * cor.b < 0.4

    function hex(c) {
        const h = (v) => ("0" + Math.round(v * 255).toString(16)).slice(-2)
        return "#" + h(c.r) + h(c.g) + h(c.b)
    }
    // 0.7.11: não é na "scale" do ícone. O Plasma também mexe nela (Não perturbe) e guarda o valor que encontrou: com o sino
    // já à vista ele guardava o nosso zero e o devolvia ao anel de uma cópia, que não aparecia
    Scale {
        id: esconder
        xScale: raiz.usado ? 0 : 1
        yScale: xScale
    }
    // só nos ícones que têm desenho: no do Não perturbe quem esconde é a Central (NaoPerturbe.qml), do mesmo jeito
    property bool preso: false
    function esconderNativo() {
        if (icone && usado && !preso) {
            preso = true
            icone.transform = [esconder]
        }
    }
    onUsadoChanged: esconderNativo()
    onIconeChanged: esconderNativo()
    function anotar() {
        console.info("serraos-topo: símbolo", nomeNativo, "→", desenho || "(nativo)", "· de", origem || "?")
    }
    Component.onCompleted: {
        esconderNativo()
        anotar()
    }
    onNomeNativoChanged: Qt.callLater(anotar)
    onDesenhoChanged: Qt.callLater(anotar)
    Component.onDestruction: {
        try {
            if (icone && preso) icone.transform = []
        } catch (e) {}   // o ícone nativo já se foi com o item da bandeja
    }

    x: icone ? icone.x : 0
    y: icone ? icone.y : 0
    width: icone ? icone.width : 0
    height: icone ? icone.height : 0
    opacity: icone ? icone.opacity : 0
    rotation: icone ? icone.rotation : 0
    visible: usado && icone !== null && icone.visible

    Image {
        // 18 px alinhados ao pixel, no centro da caixa do ícone nativo
        width: Math.round(18 * raiz.escala)
        height: width
        x: Math.round((parent.width - width) / 2)
        y: Math.round((parent.height - height) / 2)
        rotation: raiz.nomeNativo.indexOf("arrow-up") === 0 ? 180 : 0
        source: raiz.usado ? "data:image/svg+xml;utf8," + encodeURIComponent(Simbolos.svg(raiz.desenho, raiz.hex(raiz.cor), raiz.corEscura)) : ""
        sourceSize: Qt.size(width, height)
        smooth: true
    }
    Loader {
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        active: raiz.usado && raiz.numero !== ""
        sourceComponent: PlasmaWorkspace.BadgeOverlay {   // o mesmo do Plasma
            text: raiz.numero
            icon: raiz
        }
    }
}
