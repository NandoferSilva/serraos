// SerraOS — Conector VPN
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami

Kirigami.ApplicationWindow {
    id: janela
    title: "Conector VPN"
    width: Kirigami.Units.gridUnit * 30
    height: Kirigami.Units.gridUnit * 34
    minimumWidth: Kirigami.Units.gridUnit * 24
    minimumHeight: Kirigami.Units.gridUnit * 24
    visible: false

    // definido pelo main.cpp: com bandeja, fechar só esconde
    property bool fecharEscondendo: false
    onClosing: (fechamento) => {
        if (fecharEscondendo) {
            fechamento.accepted = false
            janela.hide()
        }
    }

    pageStack.globalToolBar.style: Kirigami.ApplicationHeaderStyle.None

    readonly property string estado: conector.estado
    readonly property bool ocupado: estado === "iniciando" || estado === "login" || estado === "parando"
    property bool editandoServidor: !conector.configurado
    property string mensagemServidor: ""
    property bool gravando: false

    // relógio para o "conectado há …"
    property date agora: new Date()
    Timer {
        interval: 20000; repeat: true; running: janela.estado === "conectado"
        triggeredOnStart: true
        onTriggered: janela.agora = new Date()
    }
    function duracao(desde) {
        if (!desde || isNaN(desde.getTime())) return ""
        const min = Math.max(0, Math.floor((agora - desde) / 60000))
        if (min < 1) return "agora há pouco"
        if (min < 60) return "há " + min + " min"
        const h = Math.floor(min / 60)
        return "há " + h + " h" + (min % 60 ? " " + (min % 60) + " min" : "")
    }

    readonly property var aparencia: ({
        "desconectado": { titulo: "Desconectado", cor: Kirigami.Theme.disabledTextColor, icone: "network-vpn-disconnected" },
        "iniciando":    { titulo: "Conectando…", cor: "#e3a81b", icone: "network-vpn-acquiring" },
        "login":        { titulo: "Faça o login no navegador", cor: "#e3a81b", icone: "network-vpn-acquiring" },
        "parando":      { titulo: "Desconectando…", cor: "#e3a81b", icone: "network-vpn-acquiring" },
        "conectado":    { titulo: "Conectado", cor: Kirigami.Theme.positiveTextColor, icone: "network-vpn" },
        "certificado":  { titulo: "Certificado a conferir", cor: Kirigami.Theme.neutralTextColor, icone: "security-medium" },
        "erro":         { titulo: "Não foi possível conectar", cor: Kirigami.Theme.negativeTextColor, icone: "network-vpn-disconnected" }
    })
    readonly property var atual: aparencia[estado] || aparencia["desconectado"]

    function textoEstado() {
        switch (estado) {
        case "conectado":
            return (conector.ip ? "IP na rede da empresa: " + conector.ip + " · " : "")
                   + "conectado " + duracao(conector.conectadoDesde)
        case "iniciando":
            return "Preparando o túnel…"
        case "login":
            return "A página de login da empresa foi aberta no "
                   + (conector.loginNoChrome ? "Chrome" : "navegador")
                   + ". Depois de entrar, a conexão termina sozinha e a aba se fecha."
        case "erro":
            return conector.detalhe
        case "certificado":
            return "O servidor apresentou um certificado que o sistema não reconhece."
        default:
            return conector.configurado ? conector.host + (conector.porta !== 443 ? ":" + conector.porta : "")
                                        : "Configure o servidor abaixo para começar."
        }
    }

    Connections {
        target: conector
        function onServidorGravado(ok, mensagem) {
            janela.gravando = false
            janela.mensagemServidor = ok ? "" : mensagem
            if (ok) janela.editandoServidor = false
        }
    }

    pageStack.initialPage: Kirigami.ScrollablePage {
        padding: Kirigami.Units.gridUnit * 1.5
        topPadding: Kirigami.Units.gridUnit

        ColumnLayout {
            spacing: Kirigami.Units.largeSpacing

            // ---------- cabeçalho ----------
            RowLayout {
                spacing: Kirigami.Units.largeSpacing
                Kirigami.Icon {
                    source: "org.serraos.vpn"
                    implicitWidth: Kirigami.Units.iconSizes.large
                    implicitHeight: implicitWidth
                }
                ColumnLayout {
                    spacing: 0
                    Kirigami.Heading { text: "Conector VPN"; level: 1 }
                    QQC2.Label { text: "Acesso à rede da empresa."; opacity: 0.7 }
                }
            }

            // ---------- estado ----------
            Rectangle {
                Layout.fillWidth: true
                Layout.topMargin: Kirigami.Units.smallSpacing
                implicitHeight: cartao.implicitHeight + Kirigami.Units.gridUnit * 2
                radius: Kirigami.Units.cornerRadius * 2
                color: Qt.alpha(janela.atual.cor, 0.10)
                border.color: Qt.alpha(janela.atual.cor, 0.45)
                border.width: 1

                ColumnLayout {
                    id: cartao
                    anchors.fill: parent
                    anchors.margins: Kirigami.Units.gridUnit
                    spacing: Kirigami.Units.largeSpacing

                    RowLayout {
                        spacing: Kirigami.Units.largeSpacing
                        Rectangle {
                            implicitWidth: Kirigami.Units.gridUnit * 3
                            implicitHeight: implicitWidth
                            radius: width / 2
                            color: Qt.alpha(janela.atual.cor, 0.18)
                            Kirigami.Icon {
                                anchors.centerIn: parent
                                source: janela.atual.icone
                                fallback: "network-vpn"
                                implicitWidth: Kirigami.Units.iconSizes.medium
                                implicitHeight: implicitWidth
                                color: janela.atual.cor
                                isMask: true
                            }
                            QQC2.BusyIndicator {
                                anchors.fill: parent
                                running: janela.ocupado
                                visible: running
                            }
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: Kirigami.Units.smallSpacing
                            Kirigami.Heading {
                                text: janela.atual.titulo
                                level: 2
                                Layout.fillWidth: true
                                wrapMode: Text.Wrap
                            }
                            QQC2.Label {
                                text: janela.textoEstado()
                                Layout.fillWidth: true
                                wrapMode: Text.Wrap
                                opacity: 0.8
                            }
                        }
                    }

                    RowLayout {
                        Layout.alignment: Qt.AlignRight
                        spacing: Kirigami.Units.smallSpacing
                        QQC2.Button {
                            visible: janela.estado === "login"
                            text: "Abrir o login de novo"
                            icon.name: "internet-web-browser"
                            onClicked: conector.abrirLogin()
                        }
                        QQC2.Button {
                            id: botaoPrincipal
                            enabled: conector.configurado && janela.estado !== "parando"
                            highlighted: janela.estado === "desconectado" || janela.estado === "erro"
                            text: janela.estado === "conectado" ? "Desconectar"
                                : janela.ocupado ? "Cancelar"
                                : janela.estado === "erro" ? "Tentar de novo" : "Conectar"
                            icon.name: janela.estado === "conectado" || janela.ocupado ? "network-disconnect" : "network-connect"
                            onClicked: {
                                if (janela.estado === "conectado" || janela.ocupado)
                                    conector.desconectar()
                                else
                                    conector.conectar()
                            }
                        }
                    }
                }
            }

            // ---------- servidor ----------
            Kirigami.Heading { text: "Servidor"; level: 2; Layout.topMargin: Kirigami.Units.gridUnit }

            RowLayout {
                visible: !janela.editandoServidor
                Layout.fillWidth: true
                QQC2.Label {
                    Layout.fillWidth: true
                    text: conector.host + ":" + conector.porta + (conector.realm ? "  ·  realm " + conector.realm : "")
                    elide: Text.ElideRight
                }
                QQC2.Button {
                    text: "Alterar…"
                    icon.name: "document-edit"
                    enabled: janela.estado === "desconectado" || janela.estado === "erro"
                    onClicked: {
                        campoHost.text = conector.host
                        campoPorta.value = conector.porta
                        campoRealm.text = conector.realm
                        janela.mensagemServidor = ""
                        janela.editandoServidor = true
                    }
                }
            }

            Kirigami.FormLayout {
                visible: janela.editandoServidor
                Layout.fillWidth: true

                QQC2.TextField {
                    id: campoHost
                    Kirigami.FormData.label: "Endereço:"
                    placeholderText: "vpn.empresa.com.br"
                    inputMethodHints: Qt.ImhUrlCharactersOnly | Qt.ImhNoAutoUppercase
                    Layout.fillWidth: true
                    onAccepted: botaoSalvar.clicked()
                }
                QQC2.SpinBox {
                    id: campoPorta
                    Kirigami.FormData.label: "Porta:"
                    from: 1; to: 65535; value: 10443
                    editable: true
                    textFromValue: (v) => String(v)
                    valueFromText: (t) => parseInt(t) || 10443
                }
                QQC2.TextField {
                    id: campoRealm
                    Kirigami.FormData.label: "Realm (opcional):"
                    placeholderText: "deixe em branco se a TI não passou"
                    Layout.fillWidth: true
                }
                RowLayout {
                    QQC2.Button {
                        id: botaoSalvar
                        text: janela.gravando ? "Gravando…" : "Salvar"
                        icon.name: "document-save"
                        highlighted: true
                        enabled: !janela.gravando && campoHost.text.trim().length > 0
                        onClicked: {
                            janela.gravando = true
                            janela.mensagemServidor = ""
                            conector.salvarServidor(campoHost.text, campoPorta.value, campoRealm.text)
                        }
                    }
                    QQC2.Button {
                        visible: conector.configurado
                        text: "Cancelar"
                        onClicked: janela.editandoServidor = false
                    }
                }
            }
            QQC2.Label {
                visible: janela.editandoServidor
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                opacity: 0.7
                font: Kirigami.Theme.smallFont
                text: "Ao salvar, o sistema pede a sua senha (só desta vez). O login de cada dia é feito no navegador, com a sua conta da empresa."
            }
            Kirigami.InlineMessage {
                Layout.fillWidth: true
                type: Kirigami.MessageType.Error
                visible: janela.mensagemServidor !== ""
                text: janela.mensagemServidor
            }

            // ---------- opções ----------
            Kirigami.Heading { text: "Opções"; level: 2; Layout.topMargin: Kirigami.Units.gridUnit }

            QQC2.Switch {
                text: "Reconectar sozinho se a conexão cair"
                checked: conector.reconectarSozinho
                onToggled: conector.reconectarSozinho = checked
            }
            QQC2.Switch {
                text: "Abrir junto com o sistema (fica perto do relógio)"
                checked: conector.abrirComSistema
                onToggled: conector.abrirComSistema = checked
            }
            QQC2.Switch {
                text: "Fazer o login pelo Google Chrome"
                visible: conector.chromeInstalado
                checked: conector.loginNoChrome
                onToggled: conector.loginNoChrome = checked
            }
        }
    }

    // ---------- certificado desconhecido ----------
    Kirigami.PromptDialog {
        id: dialogoCertificado
        title: "Confiar neste servidor?"
        subtitle: "O servidor " + conector.host + " apresentou um certificado que o sistema não reconhece. "
                  + "Confira com a TI se a impressão digital abaixo é a do servidor da empresa antes de confiar.\n\n"
                  + conector.certificado.replace(/(.{2})(?!$)/g, "$1:").toUpperCase()
        standardButtons: Kirigami.Dialog.NoButton
        customFooterActions: [
            Kirigami.Action {
                text: "Confiar e conectar"
                icon.name: "security-high"
                onTriggered: { dialogoCertificado.close(); conector.confiarCertificado() }
            },
            Kirigami.Action {
                text: "Não confiar"
                icon.name: "dialog-cancel"
                onTriggered: { dialogoCertificado.close(); conector.recusarCertificado() }
            }
        ]
    }
    onEstadoChanged: {
        if (estado === "certificado") dialogoCertificado.open()
        else if (dialogoCertificado.opened) dialogoCertificado.close()
    }
}
