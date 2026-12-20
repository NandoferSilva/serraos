// Amostra da transparência: um pedaço da Central de Aplicativos sobre a paisagem atual.
// Estática (sem animação): o desfoque da paisagem é calculado uma vez, e o vidro usa a
// mesma tabela de materiais que a Central (cor do vidro e opacidade por tema e nível).
import QtQuick
import QtQuick.Effects
import org.kde.kirigami as Kirigami

Item {
    id: raiz
    property url imagem
    property bool escuro: false
    property string nivel: "medium"
    property var material: ({})

    function tabela(chave, tema) {
        const t = raiz.material[chave]
        return t ? t[tema] : undefined
    }
    readonly property string tema: escuro ? "escuro" : "claro"
    readonly property bool ligado: nivel !== "off"
    readonly property real alfa: {
        const n = raiz.material.transparencia ? raiz.material.transparencia[nivel] : undefined
        return n ? 1 - n[tema] / 100 : 1
    }
    readonly property real apoio: {
        const a = raiz.material.apoioLeitura ? raiz.material.apoioLeitura[tema] : undefined
        return a && a[nivel] !== undefined ? a[nivel] : 0
    }
    readonly property color fundo: {
        const c = Qt.color(ligado ? (tabela("vidro", tema) || "#808080") : (tabela("solido", tema) || "#808080"))
        return Qt.rgba(c.r, c.g, c.b, ligado ? alfa : 1)
    }
    readonly property color texto: escuro ? "#EDF2F6" : "#152029"

    Image {
        id: paisagem
        anchors.fill: parent
        source: raiz.imagem
        fillMode: Image.PreserveAspectCrop
        sourceSize.width: 640
        asynchronous: true
    }

    // o cartão: paisagem desfocada (vidro) + cor do material
    Item {
        id: cartao
        anchors.centerIn: parent
        width: parent.width * 0.78
        height: parent.height * 0.66

        Item {
            anchors.fill: parent
            visible: raiz.ligado
            clip: true
            layer.enabled: true
            layer.effect: MultiEffect {
                maskEnabled: true
                maskSource: forma
            }
            MultiEffect {
                x: -cartao.x; y: -cartao.y
                width: raiz.width; height: raiz.height
                source: paisagem
                blurEnabled: true
                blur: 1.0
                blurMax: 48
            }
        }
        Rectangle {
            id: forma
            anchors.fill: parent
            radius: height * 0.1
            visible: false
            layer.enabled: true
        }
        Rectangle {
            anchors.fill: parent
            radius: forma.radius
            color: raiz.fundo
            border.width: 1
            border.color: raiz.escuro ? Qt.rgba(1, 1, 1, 0.16) : Qt.rgba(0, 0, 0, 0.10)
        }

        // busca + três ícones com nome
        Rectangle {
            x: parent.width * 0.12; y: parent.height * 0.12
            width: parent.width * 0.76; height: parent.height * 0.16
            radius: height / 2
            color: raiz.escuro ? Qt.rgba(1, 1, 1, 0.08) : (raiz.apoio > 0 ? Qt.rgba(1, 1, 1, 0.30) : Qt.rgba(0, 0, 0, 0.05))
            Text {
                anchors.verticalCenter: parent.verticalCenter
                x: parent.height * 0.5
                text: "Buscar aplicativos"
                color: raiz.texto
                opacity: 0.8
                font.pixelSize: parent.height * 0.42
            }
        }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            y: parent.height * 0.42
            spacing: parent.width * 0.08
            Repeater {
                model: [["system-file-manager", "Arquivos"], ["internet-web-browser", "Navegador"], ["utilities-terminal", "Terminal"]]
                Column {
                    spacing: cartao.height * 0.04
                    Kirigami.Icon {
                        anchors.horizontalCenter: parent.horizontalCenter
                        source: modelData[0]
                        width: cartao.height * 0.26; height: width
                    }
                    Item {
                        anchors.horizontalCenter: parent.horizontalCenter
                        width: nome.paintedWidth; height: nome.paintedHeight
                        RectangularShadow {
                            anchors.fill: parent
                            anchors.margins: -2
                            visible: raiz.apoio > 0
                            color: Qt.rgba(1, 1, 1, raiz.apoio)
                            blur: 6
                            radius: height / 2
                        }
                        Text {
                            id: nome
                            text: modelData[1]
                            color: raiz.texto
                            font.pixelSize: Math.max(10, cartao.height * 0.1)
                        }
                    }
                }
            }
        }
    }
}
