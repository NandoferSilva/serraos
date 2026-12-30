// SerraOS — avisos: resposta curta. O campo só pede o teclado depois de um clique; Esc desiste e devolve os botões.
import QtQuick
import org.serraos.painel

Row {
    id: r
    property var mi
    property Cores cores
    property real escala: 1
    property bool podeVoltar: true
    spacing: 7 * escala
    height: Math.round(32 * escala)
    function comecar() {
        mi.replying = true
        mi.forceActiveFocusRequested()
        campo.forceActiveFocus(Qt.ActiveWindowFocusReason)
    }
    function enviar() { if (campo.text.length > 0) mi.replied(campo.text) }
    function desistir() { campo.text = ""; campo.focus = false; mi.replying = false }
    Binding { target: r.mi; property: "hasPendingReply"; value: campo.text !== "" }
    Rectangle {
        width: r.width - enviar_.width - r.spacing
        height: r.height
        radius: 10 * r.escala
        color: r.cores.sobre
        border.width: campo.activeFocus ? 2 : 1
        border.color: campo.activeFocus ? r.cores.destaque : r.cores.linha
        TextInput {
            id: campo
            anchors.fill: parent
            anchors.leftMargin: 11 * r.escala
            anchors.rightMargin: 11 * r.escala
            verticalAlignment: TextInput.AlignVCenter
            clip: true
            color: r.cores.texto
            selectionColor: r.cores.acao
            selectedTextColor: r.cores.sobreAcao
            font.pixelSize: Math.round(13.5 * r.escala)
            activeFocusOnTab: true
            Accessible.role: Accessible.EditableText
            Accessible.name: dica.text
            onAccepted: r.enviar()
            Keys.onEscapePressed: r.desistir()
            Text {
                id: dica
                anchors.fill: parent
                visible: campo.text === "" && campo.preeditText === ""
                verticalAlignment: Text.AlignVCenter
                elide: Text.ElideRight
                text: r.mi.replyPlaceholderText || i18ndc("plasma_applet_org.kde.plasma.notifications", "Text field placeholder", "Type a reply…")
                textFormat: Text.PlainText
                color: r.cores.apoio
                font: campo.font
            }
            MouseArea { anchors.fill: parent; visible: !r.mi.replying; cursorShape: Qt.IBeamCursor; onClicked: r.comecar() }
        }
    }
    BotaoTexto {
        id: enviar_
        cores: r.cores
        escala: r.escala
        height: r.height
        principal: true
        ligado: campo.text.length > 0
        nome: r.mi.replySubmitButtonText || i18ndc("plasma_applet_org.kde.plasma.notifications", "@action:button", "Send")
        onAcionado: r.enviar()
    }
}
