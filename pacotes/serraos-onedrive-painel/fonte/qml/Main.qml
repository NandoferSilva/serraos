// SerraOS — Painel do OneDrive
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami

Kirigami.ApplicationWindow {
    id: janela
    title: "OneDrive"
    width: Kirigami.Units.gridUnit * 30
    height: Kirigami.Units.gridUnit * 18
    minimumWidth: Kirigami.Units.gridUnit * 24
    minimumHeight: Kirigami.Units.gridUnit * 15
    visible: false

    property bool fecharEscondendo: false
    onClosing: (fechamento) => {
        if (fecharEscondendo) { fechamento.accepted = false; janela.hide() }
    }
    pageStack.globalToolBar.style: Kirigami.ApplicationHeaderStyle.None

    readonly property var aparencia: ({
        "emdia":         { titulo: "Em dia",            cor: "#2e9e5b" },
        "sincronizando": { titulo: "Sincronizando",     cor: "#2a6fc9" },
        "iniciando":     { titulo: "Iniciando",         cor: "#2a6fc9" },
        "entrando":      { titulo: "Aguardando login",  cor: "#e3a81b" },
        "pausado":       { titulo: "Pausado",           cor: "#8a94a6" },
        "parado":        { titulo: "Serviço parado",    cor: "#8a94a6" },
        "desconhecido":  { titulo: "Estado desconhecido", cor: "#8a94a6" },
        "semconexao":    { titulo: "Sem conexão",       cor: "#e3a81b" },
        "erro":          { titulo: "Precisa de atenção", cor: "#d64545" },
        "semlogin":      { titulo: "Não conectada",     cor: "#8a94a6" }
    })

    property var contaParaSair: null
    Kirigami.PromptDialog {
        id: dialogoSair
        title: "Desconectar a conta?"
        subtitle: janela.contaParaSair
                  ? "A sincronização da conta " + janela.contaParaSair.nome + " para e o login é esquecido. "
                    + "Os arquivos continuam na pasta " + janela.contaParaSair.pasta + " deste PC."
                  : ""
        standardButtons: Kirigami.Dialog.NoButton
        customFooterActions: [
            Kirigami.Action { text: "Desconectar"; icon.name: "system-log-out"
                onTriggered: { dialogoSair.close(); janela.contaParaSair.sair() } },
            Kirigami.Action { text: "Cancelar"; icon.name: "dialog-cancel"; onTriggered: dialogoSair.close() }
        ]
    }

    pageStack.initialPage: Kirigami.ScrollablePage {
        id: pagina
        // com o teclado, o botão que recebe o foco fica à vista ("Detalhes" longo, texto ampliado)
        Connections {
            target: janela
            function onActiveFocusItemChanged() {
                const i = janela.activeFocusItem, f = pagina.flickable
                let p = i
                while (p && p !== f.contentItem) p = p.parent
                if (!p || i.height > f.height) return
                const y = i.mapToItem(f.contentItem, 0, 0).y, folga = Kirigami.Units.largeSpacing * 2
                if (y < f.contentY) f.contentY = Math.max(-f.topMargin, y - folga)
                else if (y + i.height > f.contentY + f.height) f.contentY = Math.min(f.contentHeight + f.bottomMargin - f.height, y + i.height + folga - f.height)
            }
        }
        padding: Kirigami.Units.gridUnit * 1.5
        topPadding: Kirigami.Units.gridUnit

        ColumnLayout {
            spacing: Kirigami.Units.largeSpacing

            RowLayout {
                spacing: Kirigami.Units.largeSpacing
                Kirigami.Icon { source: "serraos-onedrive"; implicitWidth: Kirigami.Units.iconSizes.large; implicitHeight: implicitWidth }
                ColumnLayout {
                    spacing: 0
                    Kirigami.Heading { text: "OneDrive"; level: 1 }
                    QQC2.Label { text: painel.resumo; opacity: 0.7 }
                }
                Item { Layout.fillWidth: true }
                QQC2.Button {
                    text: "Pausar tudo"; icon.name: "media-playback-pause"
                    enabled: painel.contas.some((c) => c.rodando)   // só há o que pausar com o serviço em execução
                    onClicked: painel.pausarTudo()
                }
            }

            Repeater {
                model: painel.contas
                delegate: Rectangle {
                    id: cartao
                    required property var modelData
                    readonly property var conta: modelData
                    property bool avisoAberto: false   // "Detalhes": o que o cliente disse, no original
                    readonly property var visual: janela.aparencia[conta.estado === "emdia" && conta.aviso !== "" ? "erro" : conta.estado] || janela.aparencia["semlogin"]
                    Layout.fillWidth: true
                    Layout.topMargin: Kirigami.Units.smallSpacing
                    implicitHeight: corpo.implicitHeight + Kirigami.Units.gridUnit * 2
                    radius: Kirigami.Units.cornerRadius * 2
                    color: Qt.alpha(visual.cor, 0.08)
                    border.color: Qt.alpha(visual.cor, 0.40)
                    border.width: 1

                    ColumnLayout {
                        id: corpo
                        anchors.fill: parent
                        anchors.margins: Kirigami.Units.gridUnit
                        spacing: Kirigami.Units.largeSpacing

                        RowLayout {
                            spacing: Kirigami.Units.largeSpacing
                            Kirigami.Icon {
                                source: cartao.conta.icone
                                implicitWidth: Kirigami.Units.iconSizes.huge * 0.75
                                implicitHeight: implicitWidth
                            }
                            ColumnLayout {
                                Layout.fillWidth: true
                                spacing: Kirigami.Units.smallSpacing
                                Kirigami.Heading { text: cartao.conta.pasta; level: 3; Layout.fillWidth: true; elide: Text.ElideRight }
                                RowLayout {
                                    spacing: Kirigami.Units.smallSpacing
                                    Rectangle { width: 9; height: 9; radius: 4.5; color: cartao.visual.cor }
                                    QQC2.Label { text: cartao.visual.titulo; font.bold: true }
                                    QQC2.Label {
                                        visible: cartao.conta.tamanho !== "" && cartao.conta.estado !== "semlogin"
                                        text: "· " + cartao.conta.tamanho + " no PC"; opacity: 0.7
                                    }
                                }
                                QQC2.Label {
                                    text: cartao.conta.detalhe
                                    visible: text !== ""
                                    Layout.fillWidth: true
                                    // os nomes de arquivo cortam no meio; as frases quebram a linha
                                    wrapMode: cartao.conta.estado === "sincronizando" ? Text.NoWrap : Text.Wrap
                                    elide: cartao.conta.estado === "sincronizando" ? Text.ElideMiddle : Text.ElideNone
                                    opacity: 0.8
                                }
                            }
                            QQC2.BusyIndicator {
                                running: ["sincronizando", "iniciando", "entrando"].indexOf(cartao.conta.estado) >= 0
                                visible: running
                                implicitWidth: Kirigami.Units.iconSizes.medium; implicitHeight: implicitWidth
                            }
                        }

                        Kirigami.InlineMessage {
                            Layout.fillWidth: true
                            type: Kirigami.MessageType.Warning
                            visible: cartao.conta.aviso !== ""
                            readonly property string qual: cartao.conta.aviso   // outro aviso começa recolhido
                            onQualChanged: cartao.avisoAberto = false
                            text: cartao.conta.aviso + (cartao.avisoAberto ? "\n" + cartao.conta.avisoTecnico : "")
                            actions: Kirigami.Action {
                                visible: cartao.conta.avisoTecnico !== ""
                                text: cartao.avisoAberto ? "Ocultar detalhes" : "Detalhes"
                                onTriggered: cartao.avisoAberto = !cartao.avisoAberto
                            }
                        }

                        RowLayout {
                            Layout.alignment: Qt.AlignRight
                            spacing: Kirigami.Units.smallSpacing
                            QQC2.Button {
                                text: "Abrir pasta"; icon.name: "folder-open"
                                visible: cartao.conta.estado !== "semlogin"
                                onClicked: cartao.conta.abrirPasta()
                            }
                            QQC2.Button {
                                visible: cartao.conta.estado === "semlogin"
                                text: "Entrar…"; icon.name: "go-next"; highlighted: true
                                onClicked: cartao.conta.entrar()
                            }
                            QQC2.Button {
                                visible: cartao.conta.estado === "entrando"
                                text: "Cancelar"; icon.name: "dialog-cancel"
                                onClicked: cartao.conta.cancelarEntrada()
                            }
                            QQC2.Button {
                                visible: ["semlogin", "entrando"].indexOf(cartao.conta.estado) < 0 && !cartao.conta.rodando
                                text: cartao.conta.estado === "pausado" ? "Retomar" : "Iniciar"; icon.name: "media-playback-start"; highlighted: true
                                onClicked: cartao.conta.retomar()
                            }
                            QQC2.Button {
                                visible: ["semlogin", "entrando"].indexOf(cartao.conta.estado) < 0 && cartao.conta.rodando
                                text: "Pausar"; icon.name: "media-playback-pause"
                                onClicked: cartao.conta.pausar()
                            }
                            QQC2.ToolButton {
                                visible: ["semlogin", "entrando"].indexOf(cartao.conta.estado) < 0
                                icon.name: "overflow-menu"
                                QQC2.ToolTip.text: "Mais opções"; QQC2.ToolTip.visible: hovered
                                onClicked: menuConta.popup()
                                QQC2.Menu {
                                    id: menuConta
                                    QQC2.MenuItem {
                                        text: "Desconectar esta conta…"; icon.name: "system-log-out"
                                        onTriggered: { janela.contaParaSair = cartao.conta; dialogoSair.open() }
                                    }
                                }
                            }
                        }
                    }
                }
            }

            QQC2.Label {
                Layout.fillWidth: true
                Layout.topMargin: Kirigami.Units.gridUnit
                wrapMode: Text.Wrap
                opacity: 0.6
                font: Kirigami.Theme.smallFont
                text: "A pasta fica inteira neste PC e sincroniza sozinha, mesmo com este painel fechado. "
                      + "O login abre no seu navegador padrão."
            }
        }
    }
}
