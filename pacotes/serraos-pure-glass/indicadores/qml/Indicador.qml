// SerraOS — indicadores: o conteúdo que entra na janela nativa. Uma linha: símbolo, trilha e valor; ou símbolo e mensagem.
// Só desenha. As medidas são as do estudo (296 × 46, símbolo 20, intervalo 12, 17 à esquerda e 15 à direita) e crescem com o texto.
import QtQuick
import org.kde.kirigami as Kirigami
import org.serraos.topo
import org.serraos.painel

Item {
    id: raiz
    property var leitura: ({ tipo: "", forma: "nada" })
    property var margens: ({ e: 8, c: 8, d: 8, b: 8 })       // as da janela nativa, já descontadas do conteúdo
    property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)
    property bool animar: false
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property Cores cores: Cores { escuro: raiz.escuro }
    readonly property real raio: Math.round(17 * escala)

    readonly property var m: leitura
    readonly property bool emBarra: m.forma === "barra"
    readonly property bool temSimbolo: !!m.simbolo || nativo.valid
    // o laranja e o vermelho com que o Plasma avisa acima de 100 % e de 125 %, com a luminosidade que cada nível de vidro pede
    readonly property var alertas: ({ claro: { off: ["#b05300", "#d1293a"], low: ["#924500", "#ae2230"], medium: ["#803d00", "#9a1e2b"], high: ["#783900", "#901c28"] },
                                      escuro: { off: ["#f87500", "#e57b85"], low: ["#ffb26d", "#f0b3b9"], medium: ["#ffc692", "#f4c6ca"], high: ["#ffdbba", "#f8dadd"] } })
    readonly property color corDoValor: m.alerta ? alertas[escuro ? "escuro" : "claro"][Vidro.desfoque ? Vidro.nivel : "off"][m.alerta - 1] : cores.texto

    implicitWidth: Math.ceil(emBarra ? 296 * escala + Math.max(0, valor.width - 43 * escala)
                                     : Math.max(296 * escala, 17 * escala + (temSimbolo ? 32 * escala : 0) + recado.implicitWidth + 17 * escala)) - margens.e - margens.d
    implicitHeight: Math.ceil(Math.max(46 * escala, (emBarra ? 0 : recado.implicitHeight) + 26 * escala)) - margens.c - margens.b
    Accessible.role: Accessible.StaticText
    Accessible.name: emBarra ? (m.rotulo ? m.rotulo + ": " : "") + (m.mudo ? "Mudo, " + m.nivel + "%" : m.numero) : m.texto || ""

    Item {
        id: caixaSimbolo
        anchors.left: parent.left
        anchors.leftMargin: 17 * raiz.escala - raiz.margens.e
        anchors.verticalCenter: parent.verticalCenter
        width: 20 * raiz.escala
        height: width
        Simbolo {
            anchors.centerIn: parent
            width: 20 * raiz.escala
            height: width
            nome: raiz.m.simbolo || ""
            cor: raiz.corDoValor
            traco: raiz.escuro ? 1.85 : 2.15
        }
        Kirigami.Icon {                      // o que não é da família continua com o ícone que o Plasma mandou
            id: nativo                       // em 20 px o KDE arredondaria para o desenho de 16
            anchors.centerIn: parent
            width: 22 * raiz.escala
            height: width
            source: raiz.m.simbolo ? "" : raiz.m.icone || ""
            visible: valid
        }
    }
    Item {
        id: miolo
        anchors.left: parent.left
        anchors.leftMargin: (17 + (raiz.temSimbolo ? 32 : 0)) * raiz.escala - raiz.margens.e
        anchors.right: parent.right
        anchors.rightMargin: 15 * raiz.escala - raiz.margens.d
        anchors.top: parent.top
        anchors.bottom: parent.bottom

        Text {                               // o nome do monitor ou do tocador, quando o Plasma manda
            id: rotulo
            visible: raiz.emBarra && !!raiz.m.rotulo
            anchors.left: parent.left
            anchors.right: valor.left
            anchors.rightMargin: 12 * raiz.escala
            anchors.bottom: trilho.top
            anchors.bottomMargin: 3 * raiz.escala
            text: raiz.m.rotulo || ""
            textFormat: Text.PlainText
            elide: Text.ElideRight
            color: raiz.cores.texto
            font.pixelSize: Math.round(12 * raiz.escala)
        }
        Rectangle {
            id: trilho
            visible: raiz.emBarra
            anchors.left: parent.left
            anchors.right: valor.left
            anchors.rightMargin: 12 * raiz.escala
            anchors.verticalCenter: parent.verticalCenter
            anchors.verticalCenterOffset: rotulo.visible ? 9 * raiz.escala : 0
            height: Math.round(5 * raiz.escala)
            radius: height / 2
            color: raiz.cores.trilhoBarra
            Rectangle {
                id: cheio
                readonly property real fracao: raiz.emBarra ? Math.max(0, Math.min(1, raiz.m.nivel / Math.max(1, raiz.m.maximo))) : 0
                anchors.left: parent.left
                height: parent.height
                width: fracao > 0 ? Math.max(height, parent.width * fracao) : 0
                radius: height / 2
                color: raiz.m.apagado ? raiz.cores.texto : raiz.cores.destaqueBarra
                opacity: raiz.m.apagado ? 0.34 : 1
                Behavior on width { enabled: raiz.animar && Kirigami.Units.shortDuration > 0; NumberAnimation { duration: 75 } }
            }
        }
        TextMetrics { id: tresDigitos; font: valor.font; text: "100%" }
        Text {
            id: valor
            visible: raiz.emBarra
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            width: Math.ceil(Math.max(43 * raiz.escala, tresDigitos.advanceWidth, implicitWidth))
            horizontalAlignment: Text.AlignRight
            text: raiz.m.numero || ""
            textFormat: Text.PlainText
            color: raiz.corDoValor
            font.pixelSize: Math.round(14 * raiz.escala)
            font.weight: 600
            font.features: { "tnum": 1 }
        }
        Text {
            id: recado
            visible: !raiz.emBarra
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            text: raiz.emBarra ? "" : raiz.m.texto || ""
            textFormat: Text.PlainText
            elide: Text.ElideRight
            color: raiz.cores.texto
            font.pixelSize: Math.round(14 * raiz.escala)
            font.weight: 600
        }
    }
}
