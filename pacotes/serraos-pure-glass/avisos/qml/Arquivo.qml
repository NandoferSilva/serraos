// SerraOS — avisos: um aviso que aponta para um arquivo (captura de tela, por exemplo). A prévia é a que o Plasma gera a partir do arquivo local,
// inteira; as ações ficam ao lado, nunca em cima. Clicar abre, arrastar leva o arquivo, e "…" traz o menu do KDE para ele.
import QtQuick
import org.kde.kirigami as Kirigami
import plasma.applet.org.kde.plasma.notifications as Nativas
import org.serraos.painel

Item {
    id: q
    property var mi
    property Cores cores
    property real escala: 1
    property bool flutuante: true
    property real largura: 300
    property string programa
    readonly property real e: escala
    readonly property bool menuAberto: menu.visible
    readonly property bool arrastando: Nativas.DragHelper.dragActive
    readonly property bool temAcoes: mi.actionNames.length > 0 || mi.hasReplyAction || (!flutuante && mi.addDefaultAction)
    readonly property bool sumiu: info.error !== 0
    // sem botões do aplicativo e com uma imagem larga, a prévia ocupa a linha
    readonly property bool ampla: !temAcoes && miniatura.hasPreview && previa.fatorDeForma >= 1.5
    implicitHeight: 11 * e + (ampla ? previa.height : Math.max(previa.height, acoes.height))
    function abrirMenu(botao) { menu.visualParent = botao; menu.open(-1, -1) }

    Nativas.FileInfo { id: info; url: q.mi.urls[0] }
    Nativas.Thumbnailer { id: miniatura; url: q.mi.urls[0]; size: Qt.size(Math.round(336 * q.e), Math.round(336 * q.e)) }
    Nativas.FileMenu { id: menu; url: miniatura.url; visualParent: acoes; onActionTriggered: (acao) => q.mi.fileActionInvoked(acao) }

    Item {
        id: previa
        readonly property real fatorDeForma: recorte.height > 0 ? recorte.width / recorte.height : 0
        y: 11 * q.e
        width: miniatura.hasPreview ? recorte.width : q.temAcoes ? 0.55 * q.largura : q.largura - 44 * q.e
        height: miniatura.hasPreview ? recorte.height : 56 * q.e
        Recorte {
            id: recorte
            imagem: miniatura.hasPreview ? miniatura.image : undefined
            maxW: q.temAcoes || !miniatura.hasPreview ? 0.55 * q.largura : q.largura
            maxH: (q.temAcoes ? 112 : 190) * q.e
            minimo: 64 * q.e
            escuro: q.cores.escuro
        }
        Rectangle {                              // sem prévia: o ícone do tipo do arquivo, e o motivo se ele não existe mais
            anchors.fill: parent
            visible: !miniatura.hasPreview
            radius: 10 * q.e
            color: q.cores.sobre
            Row {
                anchors.verticalCenter: parent.verticalCenter
                x: 12 * q.e
                spacing: 9 * q.e
                Kirigami.Icon { width: 32 * q.e; height: width; roundToIconSize: false; source: miniatura.busy ? "" : q.sumiu ? "unknown" : miniatura.iconName; anchors.verticalCenter: parent.verticalCenter }
                Text {
                    width: previa.width - 65 * q.e
                    anchors.verticalCenter: parent.verticalCenter
                    text: q.sumiu ? "Arquivo não encontrado" : miniatura.busy ? "" : "Sem prévia"
                    textFormat: Text.PlainText
                    wrapMode: Text.Wrap
                    color: q.cores.apoio
                    font.pixelSize: Math.round(12.5 * q.e)
                }
            }
        }
        MouseArea {
            id: toque
            anchors.fill: parent
            acceptedButtons: Qt.LeftButton | Qt.RightButton
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            property point inicio
            property bool levou: false
            Accessible.role: Accessible.Button
            Accessible.name: "Abrir o arquivo"
            Accessible.onPressAction: q.mi.openUrl(miniatura.url)
            onPressed: (m) => { inicio = Qt.point(m.x, m.y); levou = false; if (m.button === Qt.RightButton) { menu.visualParent = toque; menu.open(m.x, m.y) } }
            onPositionChanged: (m) => {
                if (levou || !(pressedButtons & Qt.LeftButton) || q.sumiu) return
                if (Math.abs(m.x - inicio.x) + Math.abs(m.y - inicio.y) < Application.styleHints.startDragDistance) return
                levou = true
                Nativas.DragHelper.dragPixmapSize = 64
                Nativas.DragHelper.startDrag(previa, miniatura.url, miniatura.hasPreview ? miniatura.image : miniatura.iconName)
            }
            onClicked: (m) => { if (m.button === Qt.LeftButton && !levou) q.mi.openUrl(miniatura.url) }
        }
    }
    Acoes {
        id: acoes
        readonly property real livre: q.largura - previa.width - 12 * q.e
        x: q.largura - width
        visible: !q.ampla
        width: livre
        y: previa.y + (previa.height - height) / 2
        mi: q.mi
        cores: q.cores
        escala: q.e
        historico: !q.flutuante
        programa: q.programa
        extra: BotaoGlifo {
            id: mais
            cores: q.cores; escala: q.e; glifo: "mais"; comFundo: true; lado: 30; tamanho: 18; aberto: menu.visible
            nome: i18nd("plasma_applet_org.kde.plasma.notifications", "More Options…")
            onAcionado: q.abrirMenu(mais)
        }
    }
}
