// SerraOS — prova 0.6 r6: texto do topo livre (hora e temperatura).
// Branco ou grafite conforme o fundo, com as sombras curtas da prévia r6; com uma janela
// encostada no painel ("tema"), usa a cor de texto do tema e nenhuma sombra.
// Fonte: Noto Sans Medium. A prévia pede peso 550; o Noto Sans do Arch só traz pesos
// distribuídos (400, 500, 700...), então vale o mais próximo, 500. Corpo 16,5 px a 100%,
// crescendo junto com o texto do sistema; números tabulares.
import QtQuick
import QtQuick.Effects
import org.kde.kirigami as Kirigami
import org.serraos.topo

Item {
    id: raiz

    property string texto
    property string tinta: "branco"   // branco | grafite | tema
    property string guarda: "normal"   // normal | funda | borda
    // Tamanho do texto do sistema. No Plasma, Kirigami.Theme.defaultFont é lido uma vez, quando o
    // painel nasce; Qt.application.font acompanha a troca na hora (o aviso refreshFonts).
    readonly property real escala: Math.max(1, Qt.application.font.pointSize / 10, Kirigami.Theme.defaultFont.pointSize / 10)

    readonly property bool escuroTema: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property color cor: tinta === "tema" ? Kirigami.Theme.textColor
        : tinta === "branco" ? "#FFFFFF" : (guarda === "funda" ? "#061422" : "#1C1D20")

    // prévia r6: branco 2 · Nítido = 0 1px .65px #03101f a 46% + 0 1.5px 2.5px #020b18 a 31%;
    // branco 1 · Anterior (r5) = 0 1px 3px #07121e a 56%;
    // grafite (opção 4) = 0 1px .45px branco a 35% + 0 1px 1px #16120e a 10%
    readonly property var sombras: tinta === "tema" ? []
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

    implicitWidth: principal.implicitWidth
    implicitHeight: principal.implicitHeight

    Repeater {
        model: raiz.sombras
        delegate: Item {
            required property var modelData
            anchors.fill: parent
            Text {
                id: forma
                visible: false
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
        text: raiz.texto
        font: raiz.fonte
        color: raiz.cor
        renderType: Text.NativeRendering
        // fundo irregular (a melhor tinta não chega a 4,5:1): contorno fino localizado,
        // hipótese de teste da prévia
        style: raiz.guarda === "borda" && raiz.tinta !== "tema" ? Text.Outline : Text.Normal
        styleColor: raiz.tinta === "branco" ? Qt.rgba(3 / 255, 19 / 255, 32 / 255, 0.76) : Qt.rgba(1, 1, 1, 0.74)
    }
}
