// Amostra da transparência: um pedaço da Central de Aplicativos sobre a paisagem atual.
// Estática (sem animação): o desfoque da paisagem é calculado uma vez. Cores, opacidades e
// apoios de leitura vêm da mesma tabela de materiais que a Central usa (por tema, nível e
// componente), para a amostra ser fiel: vidro, busca, fileira de filtros e nomes.
import QtQuick
import QtQuick.Effects
import org.kde.kirigami as Kirigami

Item {
    id: raiz
    property url imagem
    property bool escuro: false
    property string nivel: "medium"
    property var material: ({})

    readonly property string tema: escuro ? "escuro" : "claro"
    readonly property bool ligado: nivel !== "off"
    readonly property string coluna: ligado ? nivel : "off"
    function ler(caminho) {
        let o = raiz.material
        for (const k of caminho) {
            if (o === undefined || o === null) return undefined
            o = o[k]
        }
        return o
    }
    function cor(caminho, reserva) { const v = ler(caminho); return Qt.color(v !== undefined ? v : reserva) }
    function apoio(componente) { const v = ler(["apoio", componente, tema, nivel]); return ligado && v !== undefined ? v : 0 }

    readonly property real alfa: { const p = ler(["transparencia", nivel, tema]); return p === undefined ? 1 : 1 - p / 100 }
    readonly property color fundo: {
        const c = cor([ligado ? "vidro" : "solido", tema], "#808080")
        return Qt.rgba(c.r, c.g, c.b, ligado ? alfa : 1)
    }
    readonly property color texto: cor(["texto", tema], escuro ? "#EDF2F6" : "#152029")
    readonly property color corApoio: escuro ? "black" : "white"

    // unidade da amostra: proporcional ao cartão
    readonly property real u: cartao.height / 20

    Image {
        id: paisagem
        anchors.fill: parent
        source: raiz.imagem
        fillMode: Image.PreserveAspectCrop
        sourceSize.width: 640
        asynchronous: true
    }

    Item {
        id: cartao
        anchors.centerIn: parent
        width: parent.width * 0.82
        height: parent.height * 0.74

        // vidro: a paisagem desfocada recortada no formato do cartão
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
            radius: height * 0.08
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

        // busca
        Rectangle {
            id: busca
            x: parent.width * 0.1; y: raiz.u * 1.6
            width: parent.width * 0.8; height: raiz.u * 2.6
            radius: height / 2
            color: raiz.cor(["busca", "fundo", raiz.tema, raiz.coluna], "#10808080")
            Text {
                anchors.verticalCenter: parent.verticalCenter
                x: parent.height * 0.5
                text: "Buscar aplicativos"
                color: raiz.cor(["busca", "dica", raiz.tema, raiz.coluna], raiz.texto)
                font.pixelSize: parent.height * 0.42
            }
        }

        // fileira de filtros: faixa difusa única; só o ativo é preenchido
        Item {
            id: filtros
            anchors.horizontalCenter: parent.horizontalCenter
            y: busca.y + busca.height + raiz.u * 1.0
            width: linhaFiltros.width
            height: raiz.u * 1.8
            RectangularShadow {
                anchors.fill: parent
                anchors.margins: -raiz.u * 0.4
                visible: raiz.apoio("filtros") > 0
                color: Qt.alpha(raiz.corApoio, raiz.apoio("filtros"))
                blur: raiz.u * 0.8
                radius: height / 2
            }
            Row {
                id: linhaFiltros
                height: parent.height
                spacing: raiz.u * 0.4
                Repeater {
                    model: ["Todos", "Trabalho", "Internet"]
                    Rectangle {
                        required property string modelData
                        required property int index
                        width: rotulo.implicitWidth + raiz.u * 1.6
                        height: linhaFiltros.height
                        radius: height / 2
                        color: index === 0 ? raiz.cor(["filtros", "ativo", raiz.tema, "fundo"], raiz.texto) : "transparent"
                        Text {
                            id: rotulo
                            anchors.centerIn: parent
                            text: modelData
                            font.pixelSize: raiz.u * 0.85
                            font.weight: index === 0 ? Font.DemiBold : Font.Normal
                            color: index === 0 ? raiz.cor(["filtros", "ativo", raiz.tema, "texto"], "white")
                                               : raiz.cor(["filtros", "inativo", raiz.tema, raiz.coluna], raiz.texto)
                        }
                    }
                }
            }
        }

        // três ícones com nome, sobre uma faixa difusa de leitura (como uma linha da grade)
        Item {
            anchors.horizontalCenter: parent.horizontalCenter
            y: filtros.y + filtros.height + raiz.u * 1.4
            width: parent.width * 0.86
            height: raiz.u * 7.5
            RectangularShadow {
                x: raiz.u * 0.6
                y: raiz.u * 4.9
                width: parent.width - raiz.u * 1.2
                height: raiz.u * 1.9
                visible: raiz.apoio("nomes") > 0
                color: Qt.alpha(raiz.corApoio, raiz.apoio("nomes"))
                blur: raiz.u
                radius: height / 2
            }
            Row {
                anchors.horizontalCenter: parent.horizontalCenter
                spacing: parent.width * 0.12
                Repeater {
                    model: [["system-file-manager", "Arquivos"], ["internet-web-browser", "Navegador"], ["utilities-terminal", "Terminal"]]
                    Column {
                        required property var modelData
                        spacing: raiz.u * 0.5
                        Kirigami.Icon {
                            anchors.horizontalCenter: parent.horizontalCenter
                            source: modelData[0]
                            width: raiz.u * 4.2; height: width
                        }
                        Text {
                            anchors.horizontalCenter: parent.horizontalCenter
                            text: modelData[1]
                            color: raiz.texto
                            font.pixelSize: Math.max(10, raiz.u * 0.95)
                        }
                    }
                }
            }
        }
    }
}
