// SerraOS — Central de Aparência
import QtCore
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as QQC2
import QtQuick.Dialogs
import org.kde.kirigami as Kirigami

Kirigami.ApplicationWindow {
    id: janela
    title: "Central de Aparência"
    width: Kirigami.Units.gridUnit * 46
    height: Kirigami.Units.gridUnit * 50
    minimumWidth: Kirigami.Units.gridUnit * 32
    minimumHeight: Kirigami.Units.gridUnit * 26

    pageStack.globalToolBar.style: Kirigami.ApplicationHeaderStyle.None

    // papel de parede em uso, para as miniaturas do tema
    readonly property var papelEmUso: {
        for (const p of aparencia.papeis) {
            if (p.caminho === aparencia.papelAtual) return p
        }
        if (aparencia.papelAtual !== "" && !aparencia.papelAtual.endsWith("/")) {
            const url = "file://" + aparencia.papelAtual
            return { nome: "Sua imagem", caminho: aparencia.papelAtual, dia: url, noite: url }
        }
        return aparencia.papeis.length > 0 ? aparencia.papeis[0] : { dia: "", noite: "" }
    }
    readonly property bool papelProprio: papelEmUso.id === undefined && aparencia.papelAtual !== ""

    FileDialog {
        id: escolherImagem
        title: "Escolher imagem para o papel de parede"
        currentFolder: StandardPaths.writableLocation(StandardPaths.PicturesLocation)
        nameFilters: ["Imagens (*.jpg *.jpeg *.png *.webp *.avif)"]
        onAccepted: aparencia.definirPapel(aparencia.caminhoLocal(selectedFile))
    }

    // aplica o tamanho do texto só quando o controle parar (sem recarregar fontes a cada passo)
    Timer {
        id: aplicarTexto
        interval: 350
        onTriggered: aparencia.definirTamanhoTexto(controleTexto.value)
    }

    pageStack.initialPage: Kirigami.ScrollablePage {
        id: pagina
        padding: Kirigami.Units.gridUnit * 1.5
        topPadding: Kirigami.Units.gridUnit

        ColumnLayout {
            spacing: Kirigami.Units.largeSpacing

            // ---------- cabeçalho ----------
            RowLayout {
                spacing: Kirigami.Units.largeSpacing
                Kirigami.Icon {
                    source: "org.serraos.aparencia"
                    implicitWidth: Kirigami.Units.iconSizes.large
                    implicitHeight: implicitWidth
                }
                ColumnLayout {
                    spacing: 0
                    Kirigami.Heading { text: "Aparência"; level: 1 }
                    QQC2.Label {
                        text: aparencia.transparenciaDisponivel ? "Tema, transparência, papel de parede e tamanho do texto do SerraOS." : "Tema, papel de parede e tamanho do texto do SerraOS."
                        opacity: 0.7
                    }
                }
            }

            // ---------- tema ----------
            Kirigami.Heading { text: "Tema"; level: 2; Layout.topMargin: Kirigami.Units.largeSpacing }
            GridLayout {
                Layout.fillWidth: true
                columns: 3
                columnSpacing: Kirigami.Units.gridUnit
                CartaoTema {
                    Layout.fillWidth: true
                    Layout.preferredWidth: 1
                    Layout.alignment: Qt.AlignTop
                    modo: "claro"; titulo: "Claro"
                    descricao: "Sempre claro"
                    imagemDia: janela.papelEmUso.dia; imagemNoite: janela.papelEmUso.noite
                }
                CartaoTema {
                    Layout.fillWidth: true
                    Layout.preferredWidth: 1
                    Layout.alignment: Qt.AlignTop
                    modo: "escuro"; titulo: "Escuro"
                    descricao: "Sempre escuro"
                    imagemDia: janela.papelEmUso.dia; imagemNoite: janela.papelEmUso.noite
                }
                CartaoTema {
                    Layout.fillWidth: true
                    Layout.preferredWidth: 1
                    Layout.alignment: Qt.AlignTop
                    modo: "auto"; titulo: "Automático"
                    descricao: "Escurece no pôr do sol"
                    imagemDia: janela.papelEmUso.dia; imagemNoite: janela.papelEmUso.noite
                }
            }

            // ---------- transparência (Pure Glass) ----------
            Kirigami.Heading {
                visible: aparencia.transparenciaDisponivel
                text: "Transparência"; level: 2; Layout.topMargin: Kirigami.Units.gridUnit
            }
            QQC2.Label {
                visible: aparencia.transparenciaDisponivel
                Layout.fillWidth: true
                text: "Ajusta quanto do fundo aparece na Central de Aplicativos."
                wrapMode: Text.WordWrap
                opacity: 0.7
            }
            RowLayout {
                visible: aparencia.transparenciaDisponivel
                Layout.fillWidth: true
                spacing: Kirigami.Units.gridUnit

                // seleção exclusiva: um botão de rádio por nível (o círculo marcado indica a
                // escolha além da cor); setas para cima/baixo trocam e aplicam na hora
                ColumnLayout {
                    id: niveis
                    Layout.alignment: Qt.AlignTop
                    spacing: Kirigami.Units.smallSpacing
                    Accessible.role: Accessible.Grouping
                    Accessible.name: "Transparência"
                    QQC2.ButtonGroup { id: grupoNiveis }
                    Repeater {
                        id: opcoes
                        model: aparencia.niveisTransparencia
                        QQC2.RadioButton {
                            required property var modelData
                            required property int index
                            text: modelData.nome
                            checked: aparencia.transparencia === modelData.id
                            QQC2.ButtonGroup.group: grupoNiveis
                            Accessible.name: "Transparência " + modelData.nome
                            Accessible.description: "Ajusta quanto do fundo aparece na Central de Aplicativos."
                            onToggled: if (checked) aparencia.definirTransparencia(modelData.id)
                            function escolher(i) {
                                const alvo = opcoes.itemAt(i)
                                if (!alvo) return
                                alvo.forceActiveFocus(Qt.TabFocusReason)
                                aparencia.definirTransparencia(alvo.modelData.id)
                            }
                            Keys.onUpPressed: escolher(index - 1)
                            Keys.onDownPressed: escolher(index + 1)
                            Keys.onLeftPressed: escolher(index - 1)
                            Keys.onRightPressed: escolher(index + 1)
                        }
                    }
                }

                Rectangle {
                    Layout.fillWidth: true
                    Layout.maximumWidth: Kirigami.Units.gridUnit * 22
                    Layout.preferredHeight: width * 9 / 16
                    radius: Kirigami.Units.cornerRadius * 2
                    color: "transparent"
                    border.width: 1
                    border.color: Qt.alpha(Kirigami.Theme.textColor, 0.15)
                    clip: true
                    Accessible.role: Accessible.Graphic
                    Accessible.name: "Amostra da Central de Aplicativos com a transparência escolhida"
                    AmostraVidro {
                        anchors.fill: parent
                        anchors.margins: 1
                        escuro: aparencia.escuroAgora
                        imagem: aparencia.escuroAgora ? janela.papelEmUso.noite : janela.papelEmUso.dia
                        nivel: aparencia.transparencia
                        material: aparencia.materialCentral
                    }
                }
            }

            // ---------- papel de parede ----------
            Kirigami.Heading { text: "Papel de parede"; level: 2; Layout.topMargin: Kirigami.Units.gridUnit }
            QQC2.Label {
                Layout.fillWidth: true
                text: "Cada paisagem tem uma versão de dia e outra de noite, que acompanham o tema. Vale também para a tela de bloqueio."
                wrapMode: Text.WordWrap
                opacity: 0.7
            }
            GridLayout {
                Layout.fillWidth: true
                columns: 2
                columnSpacing: Kirigami.Units.gridUnit
                rowSpacing: Kirigami.Units.gridUnit
                Repeater {
                    model: aparencia.papeis
                    CartaoPapel {
                        Layout.fillWidth: true
                        Layout.preferredWidth: 1
                        nome: modelData.nome
                        caminho: modelData.caminho
                        dia: modelData.dia
                        noite: modelData.noite
                    }
                }
                CartaoPapel {
                    visible: janela.papelProprio
                    Layout.fillWidth: true
                    Layout.preferredWidth: 1
                    nome: "Sua imagem"
                    caminho: aparencia.papelAtual
                    dia: janela.papelProprio ? "file://" + aparencia.papelAtual : ""
                    noite: dia
                }
            }
            QQC2.Button {
                text: "Escolher outra imagem…"
                icon.name: "document-open"
                onClicked: escolherImagem.open()
            }

            // ---------- texto ----------
            Kirigami.Heading { text: "Tamanho do texto"; level: 2; Layout.topMargin: Kirigami.Units.gridUnit }
            RowLayout {
                Layout.fillWidth: true
                spacing: Kirigami.Units.largeSpacing
                QQC2.Label { text: "A"; font.pointSize: 9 }
                QQC2.Slider {
                    id: controleTexto
                    Layout.fillWidth: true
                    from: 9; to: 12; stepSize: 1
                    snapMode: QQC2.Slider.SnapAlways
                    value: aparencia.tamanhoTexto
                    onMoved: aplicarTexto.restart()
                }
                QQC2.Label { text: "A"; font.pointSize: 15 }
            }
            QQC2.Label {
                Layout.alignment: Qt.AlignHCenter
                readonly property var nomes: ({ 9: "Pequeno", 10: "Normal", 11: "Grande", 12: "Muito grande" })
                text: nomes[Math.round(controleTexto.value)] + " · " + Math.round(controleTexto.value) + " pt"
                opacity: 0.7
            }
            Kirigami.AbstractCard {
                Layout.fillWidth: true
                contentItem: QQC2.Label {
                    text: "Assim fica o texto dos menus, janelas e apps. A troca vale na hora para quase tudo; alguns apps só mudam quando forem abertos de novo."
                    wrapMode: Text.WordWrap
                    font.pointSize: Math.round(controleTexto.value)
                }
            }
            Item { Layout.preferredHeight: Kirigami.Units.gridUnit }
        }
    }
}
