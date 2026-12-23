// SerraOS — Pure Glass 0.6 · r7: texto do topo livre (hora e temperatura).
// Cor e acabamento vêm da regra única (Regiao/Paisagem): branco 2 · Nítido ou grafite 4 · Nítido
// com as sombras curtas aprovadas; grafite mais escuro (até o preto) mantendo o acabamento do
// grafite; ou o melhor tom com uma borda externa fina e contínua da cor oposta (8 cópias
// deslocadas 1 px, numa camada só, com a opacidade escolhida; o texto vai por cima, então a borda
// não engrossa o traço para dentro). Com uma janela encostada no painel ("tema"), a cor do tema.
// Fonte: Noto Sans Medium (o Noto do Arch não tem o 550 pedido; 500 é o mais próximo), 16,5 px a
// 10 pt, acompanhando o tamanho do texto do sistema; números tabulares. A caixa usada para medir
// o fundo é a do "modelo" (ex.: 88:88), estável de minuto a minuto.
import QtQuick
import QtQuick.Effects
import org.kde.kirigami as Kirigami
import org.serraos.topo

Item {
    id: raiz

    property string texto
    property string modelo: texto          // caixa estável (algarismos tabulares)
    property int alinhamento: Text.AlignHCenter
    property string tinta: "branco"        // branco | grafite | tema
    property color cor: tinta === "branco" ? "#FFFFFF" : "#1C1D20"
    property string acabamento: "normal"   // normal | escurecido | borda
    property color corBorda: "transparent"
    property real opacidadeBorda: 0

    // tamanho do texto do sistema, pelo aviso do KConfig (o Plasma só lê a fonte quando o painel nasce)
    readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)

    readonly property color corFinal: tinta === "tema" ? Kirigami.Theme.textColor : cor
    readonly property bool comBorda: acabamento === "borda" && tinta !== "tema" && opacidadeBorda > 0 && !Paisagem.semEfeitos

    // prévia r6: branco 2 · Nítido = 0 1px .65px #03101f a 46% + 0 1.5px 2.5px #020b18 a 31%;
    // branco 1 · Anterior (r5) = 0 1px 3px #07121e a 56%;
    // grafite (opção 4) = 0 1px .45px branco a 35% + 0 1px 1px #16120e a 10%
    readonly property var sombras: (tinta === "tema" || comBorda || Paisagem.semEfeitos) ? []
        : (tinta === "branco" && Paisagem.branco === 1) ? [{ c: Qt.rgba(7 / 255, 18 / 255, 30 / 255, 0.56), dy: 1, r: 3 }]
        : tinta === "branco" ? [{ c: Qt.rgba(3 / 255, 16 / 255, 31 / 255, 0.46), dy: 1, r: 0.65 },
                                { c: Qt.rgba(2 / 255, 11 / 255, 24 / 255, 0.31), dy: 1.5, r: 2.5 }]
        : [{ c: Qt.rgba(1, 1, 1, 0.345), dy: 1, r: 0.45 },
           { c: Qt.rgba(22 / 255, 18 / 255, 14 / 255, 0.10), dy: 1, r: 1 }]

    readonly property font fonte: Qt.font({
        family: "Noto Sans",
        weight: Font.Medium,
        pointSize: 16.5 * 0.75 * escala,
        letterSpacing: 0.08 * escala,
        features: { "tnum": 1 }
    })

    TextMetrics {
        id: medidaModelo
        font: raiz.fonte
        text: raiz.modelo
    }
    readonly property real larguraModelo: Math.ceil(Math.max(medidaModelo.advanceWidth, principal.implicitWidth))

    implicitWidth: larguraModelo
    implicitHeight: principal.implicitHeight

    // células para a regra de contraste: uma por caractere do modelo, na altura real dos
    // algarismos (+1 px de cada lado, onde ficam a sombra ou a borda)
    TextMetrics { id: prefixo; font: raiz.fonte }
    function celulas(limite, nome) {
        const lista = []
        const caixa = medidaModelo.tightBoundingRect
        const topo = principal.y + principal.baselineOffset + caixa.y - 1
        const altura = caixa.height + 2
        const x0 = principal.x + (alinhamento === Text.AlignLeft ? 0 : (principal.width - medidaModelo.advanceWidth) / 2)
        let anterior = 0
        for (let i = 1; i <= modelo.length; ++i) {
            prefixo.text = modelo.substring(0, i)
            const fim = prefixo.advanceWidth
            if (modelo.charAt(i - 1) !== " ") {
                lista.push({ item: raiz, x: x0 + anterior - 1, y: topo, w: fim - anterior + 2, h: altura,
                             limite: limite, nome: nome + "[" + modelo.charAt(i - 1) + (i) + "]" })
            }
            anterior = fim
        }
        return lista
    }

    // borda externa fina: 8 cópias deslocadas 1 px numa camada, com uma opacidade só
    Item {
        anchors.fill: principal
        visible: raiz.comBorda
        opacity: raiz.opacidadeBorda
        layer.enabled: visible
        Repeater {
            model: [[-1, -1], [0, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [0, 1], [1, 1]]
            delegate: Text {
                required property var modelData
                x: modelData[0]
                y: modelData[1]
                width: principal.width
                horizontalAlignment: principal.horizontalAlignment
                text: raiz.texto
                font: raiz.fonte
                color: raiz.corBorda
                renderType: Text.NativeRendering
            }
        }
    }

    Repeater {
        model: raiz.sombras
        delegate: Item {
            required property var modelData
            anchors.fill: principal
            Text {
                id: forma
                visible: false
                width: principal.width
                horizontalAlignment: principal.horizontalAlignment
                text: raiz.texto
                font: raiz.fonte
                color: modelData.c
                renderType: Text.NativeRendering
            }
            MultiEffect {
                source: forma
                width: forma.width
                height: forma.height
                y: modelData.dy
                autoPaddingEnabled: true
                blurEnabled: true
                blurMax: 4
                blur: Math.min(1, modelData.r / 4)
            }
        }
    }

    Text {
        id: principal
        width: raiz.larguraModelo
        horizontalAlignment: raiz.alinhamento
        text: raiz.texto
        font: raiz.fonte
        color: raiz.corFinal
        renderType: Text.NativeRendering
    }
}
