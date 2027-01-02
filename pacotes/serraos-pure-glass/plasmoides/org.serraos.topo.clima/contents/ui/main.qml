// SerraOS — Pure Glass 0.6 · r7: clima no alto à esquerda, direto sobre o papel de parede.
// Símbolo de ~23 px, intervalo de 6 px e a temperatura ("22°"). Clique abre o detalhe; sem
// local configurado, o próprio detalhe oferece a busca do local. Sem dados recentes, mostra
// o símbolo de indisponível e "—". O nome acessível traz a condição e a unidade.
// 0.7.18: o detalhe é o painel com a serra (Tempo.qml, Piloto 07), em janela própria; o de antes fica para quem o preferir e para quando
// faltar uma peça. A cidade escolhida aqui vale para o sistema (CidadeDoSistema).
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PlasmaComponents3
import org.kde.plasma.extras as PlasmaExtras
import org.kde.kirigami as Kirigami
import org.serraos.topo

PlasmoidItem {
    id: raiz

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: compactRepresentation
    activationTogglesExpanded: !raiz.novo
    Plasmoid.onActivated: if (raiz.novo) raiz.alternar(true)
    toolTipMainText: ""
    toolTipSubText: ""

    FundoDoPainel {
        id: fundo
        plasmoide: raiz.plasmoid
    }

    Clima {
        id: clima
        provedor: Plasmoid.configuration.provedor || "serraos_openmeteo"
        // diagnóstico r8 ([Diagnostico] SemClima): sem local, a fonte de clima nem é carregada
        lugar: Paisagem.semClima ? "" : Plasmoid.configuration.lugar
        fahrenheit: Plasmoid.configuration.fahrenheit
        intervalo: Plasmoid.configuration.intervalo
    }

    // ---- o painel
    property Item botao: null
    readonly property bool novo: !Vidro.tempoDeAntes && carga.status === Loader.Ready
    readonly property bool aberto: novo ? (carga.item?.aberta ?? false) : expanded
    function alternar(peloTeclado) { if (novo) carga.item.alternar(botao, peloTeclado); else expanded = !expanded }
    Loader {
        id: carga
        active: !Vidro.tempoDeAntes
        source: "JanelaTempo.qml"
        onStatusChanged: if (status === Loader.Error) console.warn("serraos-topo: sem o painel novo do Tempo; fica o simples")
        Binding { target: carga.item; property: "clima"; value: clima }
        Binding { target: carga.item; property: "lugar"; value: Plasmoid.configuration.lugar }
        Binding { target: carga.item; property: "unidade"; value: raiz.unidade }
        Binding { target: carga.item; property: "escuro"; value: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark }
        Connections { target: carga.item; function onEscolheu(lugar, nome) { raiz.mudarCidade(lugar, nome) } }
    }

    // ---- a cidade, uma só para o sistema
    function mudarCidade(lugar, nome) {
        const antes = Plasmoid.configuration.lugar
        Plasmoid.configuration.lugar = lugar
        Plasmoid.configuration.nomeLugar = nome
        cidade.levar(clima.provedor, lugar, nome, antes, true)
    }
    CidadeDoSistema {
        id: cidade
        plasmoide: raiz.plasmoid
        // ao entrar e quando chega outro miniaplicativo: quem ainda não tem cidade recebe a daqui
        function conferir() {
            cidade.levar(clima.provedor, Plasmoid.configuration.lugar, Plasmoid.configuration.nomeLugar)
            if (!Plasmoid.configuration.previsaoForaDaBarra && Plasmoid.configuration.lugar !== "" && cidade.tirarDaBarra()) Plasmoid.configuration.previsaoForaDaBarra = true
        }
        onChegouOutro: conferir()
        Component.onCompleted: Qt.callLater(conferir)
    }

    readonly property string unidade: Plasmoid.configuration.fahrenheit ? "°F" : "°C"
    readonly property bool temDados: clima.estado === Clima.Pronto && clima.temperatura !== undefined
    // [Teste] Temperatura em serraos-topo-livrerc simula o número (ex.: -12) sem mexer nos dados
    readonly property string temperaturaCurta: Paisagem.temperaturaTeste !== "" ? Paisagem.temperaturaTeste + "°"
        : temDados ? Math.round(clima.temperatura) + "°" : "—"
    readonly property string descricao: {
        switch (clima.estado) {
        case Clima.Configurar: return "local não configurado"
        case Clima.Carregando: return "carregando"
        case Clima.Indisponivel: return "indisponível, sem dados recentes"
        default: return (clima.condicao ? clima.condicao + ", " : "") + Math.round(clima.temperatura) + " " + unidade
        }
    }

    function tipoAtual(glifo) {
        if (clima.estado === Clima.Pronto) return glifo.tipoDoIcone(clima.icone)
        if (clima.estado === Clima.Configurar || clima.estado === Clima.Carregando) return "nuvem"
        return "sem-dados"
    }

    compactRepresentation: MouseArea {
        id: compacto

        readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
        readonly property string tinta: fundo.opaco ? "tema" : regiao.tinta

        Layout.minimumWidth: linha.implicitWidth + 14 * escala
        Layout.preferredWidth: Layout.minimumWidth
        Layout.maximumWidth: Layout.minimumWidth
        Layout.fillHeight: true

        hoverEnabled: true
        activeFocusOnTab: true
        Accessible.role: Accessible.Button
        Accessible.name: "Tempo: " + raiz.descricao
        Accessible.onPressAction: raiz.alternar(true)
        onClicked: raiz.alternar(false)
        Component.onCompleted: raiz.botao = compacto
        Component.onDestruction: if (raiz.botao === compacto) raiz.botao = null
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                e.accepted = true
                if (!e.isAutoRepeat) raiz.alternar(true)
            }
        }

        // células: o símbolo (alvo 3:1) e cada caractere de "-88°" (alvo 4,5:1), numa caixa
        // estável que já cabe temperaturas negativas de dois algarismos
        Regiao {
            id: regiao
            grupo: "tempo"
            alvo: compacto
            celulas: function () {
                return [{ item: glifo, x: 1, y: 1, w: glifo.width - 2, h: glifo.height - 2, limite: 3.0, nome: "símbolo" }]
                    .concat(numero.celulas(4.5, "temp"))
            }
        }

        // realce só durante a interação (como os botões da prévia)
        Rectangle {
            anchors.fill: parent
            anchors.topMargin: Math.max(0, (parent.height - 30 * compacto.escala) / 2)
            anchors.bottomMargin: anchors.topMargin
            radius: 11
            color: compacto.tinta === "branco" ? Qt.rgba(21 / 255, 30 / 255, 50 / 255, 0.21)
                 : compacto.tinta === "grafite" ? Qt.rgba(1, 1, 1, 0.25)
                 : Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.12)
            visible: compacto.containsMouse || raiz.aberto
        }

        Row {
            id: linha
            anchors.centerIn: parent
            spacing: 6 * compacto.escala
            Glifo {
                id: glifo
                anchors.verticalCenter: parent.verticalCenter
                tipo: raiz.tipoAtual(glifo)
                tinta: compacto.tinta
                cor: regiao.cor
                acabamento: regiao.acabamento
                corBorda: regiao.corBorda
                opacidadeBorda: regiao.opacidadeBorda
            }
            TextoTopo {
                id: numero
                anchors.verticalCenter: parent.verticalCenter
                texto: raiz.temperaturaCurta
                modelo: "-88°"
                alinhamento: Text.AlignLeft
                tinta: compacto.tinta
                cor: regiao.cor
                acabamento: regiao.acabamento
                corBorda: regiao.corBorda
                opacidadeBorda: regiao.opacidadeBorda
            }
        }

        Foco {
            alvo: compacto
            cor: compacto.tinta === "branco" ? "white" : compacto.tinta === "grafite" ? "#1C1D20" : Kirigami.Theme.focusColor
        }
    }

    fullRepresentation: PlasmaExtras.Representation {
        id: detalhe
        Layout.preferredWidth: Kirigami.Units.gridUnit * 17
        Layout.preferredHeight: coluna.implicitHeight + 2 * Kirigami.Units.largeSpacing
        Layout.minimumWidth: Layout.preferredWidth
        Layout.minimumHeight: Layout.preferredHeight

        property bool buscando: clima.estado === Clima.Configurar
        property var resultados: []

        Connections {
            target: clima
            function onLocais(lista) { detalhe.resultados = lista }
        }

        ColumnLayout {
            id: coluna
            anchors.fill: parent
            anchors.margins: Kirigami.Units.largeSpacing
            spacing: Kirigami.Units.smallSpacing

            PlasmaComponents3.Label {
                text: "Tempo" + (clima.local ? " · " + clima.local : "")
                font.weight: Font.DemiBold
                opacity: 0.85
            }
            RowLayout {
                visible: !detalhe.buscando
                spacing: Kirigami.Units.largeSpacing
                Glifo {
                    id: grande
                    tamanho: 40
                    tipo: raiz.tipoAtual(grande)
                    tinta: "tema"
                }
                PlasmaComponents3.Label {
                    text: raiz.temDados ? Math.round(clima.temperatura) + " " + raiz.unidade : "—"
                    font.pixelSize: 30
                }
            }
            PlasmaComponents3.Label {
                visible: !detalhe.buscando
                text: clima.estado === Clima.Pronto ? clima.condicao
                    : clima.estado === Clima.Carregando ? "Carregando…" : "Tempo indisponível"
                font.weight: Font.DemiBold
                Layout.fillWidth: true
                wrapMode: Text.Wrap
            }
            PlasmaComponents3.Label {
                visible: !detalhe.buscando
                text: clima.estado === Clima.Pronto && clima.maxima !== undefined
                    ? "Máx. " + Math.round(clima.maxima) + "°   ·   Mín. " + Math.round(clima.minima) + "°"
                    : "Sem dados recentes"
                opacity: 0.86
            }
            PlasmaComponents3.Label {
                visible: !detalhe.buscando && clima.atualizado.getTime() > 0
                text: "Atualizado às " + Qt.formatTime(clima.atualizado, "HH:mm") + (clima.credito ? " · " + clima.credito : "")
                font: Kirigami.Theme.smallFont
                opacity: 0.75
                Layout.fillWidth: true
                wrapMode: Text.Wrap
            }

            // escolha do local (sem configuração, ou a pedido)
            PlasmaComponents3.Label {
                visible: detalhe.buscando
                text: clima.estado === Clima.Configurar ? "Escolha a cidade para mostrar o tempo." : "Mudar o local:"
                Layout.fillWidth: true
                wrapMode: Text.Wrap
            }
            PlasmaComponents3.TextField {
                id: campo
                visible: detalhe.buscando
                Layout.fillWidth: true
                placeholderText: "Cidade"
                onAccepted: clima.buscar(text)
            }
            ListView {
                visible: detalhe.buscando && count > 0
                Layout.fillWidth: true
                Layout.preferredHeight: Math.min(contentHeight, Kirigami.Units.gridUnit * 8)
                clip: true
                model: detalhe.resultados
                delegate: PlasmaComponents3.ItemDelegate {
                    required property var modelData
                    width: ListView.view.width
                    text: modelData.nome
                    onClicked: {
                        raiz.mudarCidade(modelData.lugar, modelData.nome)
                        detalhe.buscando = false
                    }
                }
            }
            PlasmaComponents3.Button {
                Layout.alignment: Qt.AlignRight
                text: detalhe.buscando ? (clima.estado === Clima.Configurar ? "Buscar" : "Cancelar") : "Mudar local…"
                onClicked: {
                    if (detalhe.buscando && clima.estado === Clima.Configurar) {
                        clima.buscar(campo.text)
                    } else {
                        detalhe.buscando = !detalhe.buscando
                        if (detalhe.buscando) campo.forceActiveFocus()
                    }
                }
            }
        }
    }
}
