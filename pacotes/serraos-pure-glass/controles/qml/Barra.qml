// SerraOS — controles: barra de volume e de brilho. Trilho de 6 e botão de 16, como na Central de Controle.
import QtQuick

Traje {
    id: raiz
    anchors.fill: parent
    Encobre { de: raiz; target: raiz.alvo.background }
    Encobre { de: raiz; target: raiz.alvo.handle }
    readonly property Item pega: alvo.handle
    readonly property real meio: pega ? pega.x + pega.width / 2 : 0
    readonly property real borda: pega ? pega.width / 2 - 8 : 0       // o botão nativo é maior: o nosso anda no mesmo centro
    readonly property real x0: alvo.leftPadding + Math.max(0, borda)
    readonly property real largura: alvo.availableWidth - 2 * Math.max(0, borda)
    readonly property bool volume: ("volumeObject" in alvo) && ("showVolumeIndicator" in alvo)
    // A linha do som. O Plasma entrega a amplitude do instante, de 0 a 1, e a escala do volume é cúbica: a raiz cúbica põe as duas na mesma régua,
    // a da barra inteira. O som de um aplicativo já chega com o volume dele aplicado. O de uma saída física, não (monitor.channel-volumes, do
    // PipeWire, vem desligado; as saídas virtuais o ligam), nem o de quem está gravando: aí o volume da barra entra aqui, uma vez só.
    readonly property var som: volume ? alvo.volumeObject : null
    // O Plasma só tenta ouvir um aplicativo quando a barra dele aparece. Se o som começou com o painel aberto, muitas vezes ainda não se sabe em
    // que saída ele está, e a leitura não se liga mais. Quando a saída fica conhecida, religa-se a mesma leitura do Plasma, sem abrir outra
    property QtObject leitor: null
    function religar() {
        if (!leitor || leitor.available || Preferencia.linhaDoPlasma || !alvo.visible || !alvo.showVolumeIndicator) return
        alvo.showVolumeIndicator = false
        alvo.showVolumeIndicator = true
    }
    Connections { target: raiz.som && ("deviceIndex" in raiz.som) ? raiz.som : null; function onDeviceIndexChanged() { raiz.religar() } }
    Component.onCompleted: {
        if (!volume) return
        for (const x of alvo.data) if (x && ("available" in x) && ("target" in x)) leitor = x
        religar()
    }
    readonly property real cem: volume && alvo.to > 0 ? 65536 / alvo.to : 1                  // onde fica o 100%: no fim da barra, ou a dois terços com o limite ampliado
    readonly property real ganho: volume ? alvo.value / 65536 : 0
    readonly property bool semGanho: {
        const p = som && som.properties ? som.properties : {}, c = String(p["media.class"] || "")
        return c.indexOf("Stream/Input") === 0 || (c.indexOf("Audio/Sink") === 0 && String(p["monitor.channel-volumes"]) !== "true")
    }
    // Um aplicativo em pausa deixa o fluxo parado, e o Plasma para de receber amostras sem avisar: o último nível ficaria na tela. O próprio fluxo diz
    // que está parado (corked). Na volta, espera-se a primeira amostra nova: a que ficou guardada é a de antes da pausa
    readonly property bool parado: som !== null && som.corked === true
    property bool guardada: false
    onParadoChanged: if (parado) guardada = true
    Connections { target: raiz.volume ? raiz.alvo : null; function onVolumeChanged() { if (!raiz.parado) raiz.guardada = false } }
    readonly property bool mudo: volume && (alvo.muted || (som !== null && som.muted === true))
    readonly property real linha: {
        const n = volume && !mudo && !parado && !guardada && ganho > 0 && alvo.showVolumeIndicator ? alvo.volume : 0
        if (!(n > 0)) return 0
        const s = semGanho ? n : n / Math.pow(ganho, 3), k = Math.max(0, Math.min(1, (s - 0.001) / 0.003))      // o sinal antes do volume: chiado abaixo de -60 dB não conta
        return Math.cbrt(n) * (semGanho ? ganho : 1) * cem * k * k * (3 - 2 * k)
    }
    Rectangle {
        x: raiz.x0
        y: Math.round((raiz.height - height) / 2)
        width: raiz.largura; height: 6; radius: 3
        color: raiz.cores.trilhoBarra
        Rectangle {
            id: cheio
            x: raiz.alvo.mirrored ? parent.width - width : 0
            width: Math.max(6, raiz.alvo.position * (parent.width - 16) + 8); height: 6; radius: 3
            color: raiz.cores.destaqueBarra
            // o nível do som que está saindo, que o Plasma mostra dentro da barra
            Rectangle {
                objectName: "serraos-linha"
                readonly property real doPlasma: raiz.alvo.volume * parent.width
                readonly property real certa: Math.min(raiz.linha * parent.parent.width, parent.width - 10)          // o limite, só no fim: a beirada do botão
                readonly property real medida: Preferencia.linhaDoPlasma ? (raiz.volume && raiz.alvo.showVolumeIndicator && raiz.alvo.volume > 0 ? Math.max(2, Math.min(parent.width, doPlasma)) : 0) : certa
                visible: medida >= 1
                x: raiz.alvo.mirrored ? parent.width - width : 0
                y: 2
                width: Math.max(0, medida)
                height: 2; radius: 1
                color: raiz.cores.sobreAcao
                opacity: 0.75
            }
        }
    }
    Rectangle {
        x: raiz.meio - 8
        y: Math.round((raiz.height - 16) / 2)
        width: 16; height: 16; radius: 8
        color: "#F7FBFF"
        border.width: 1
        border.color: Qt.rgba(24 / 255, 55 / 255, 80 / 255, raiz.alvo.enabled && (raiz.alvo.hovered || raiz.alvo.pressed) ? 0.45 : 0.16)
        Anel { cores: raiz.cores; anchors.fill: parent; anchors.margins: -4; radius: 12; visible: raiz.alvo.visualFocus }
    }
}
