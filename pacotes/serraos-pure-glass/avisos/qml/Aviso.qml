// SerraOS — avisos: o conteúdo, o mesmo no aviso flutuante e no histórico. Só desenha o que o Plasma informa e devolve cada gesto a ele.
import QtQuick
import org.kde.kirigami as Kirigami
import org.kde.kquickcontrolsaddons as KQCA
import org.kde.notificationmanager as Gerente
import plasma.applet.org.kde.plasma.notifications as Nativas
import org.serraos.painel

Item {
    id: a
    property var mi
    property Cores cores
    property real escala: 1
    property bool flutuante: false
    property real raio: 18
    property string programa                     // o nome estável de quem avisou (notifyrc), e não o que aparece na tela
    readonly property real e: escala
    readonly property bool agrupado: !flutuante && mi.inGroup
    readonly property bool tarefa: mi.notificationType === Gerente.Notifications.JobType
    readonly property bool critico: !tarefa && mi.urgency === Gerente.Notifications.CriticalUrgency
    readonly property bool comArquivo: !tarefa && mi.urls.length > 0
    readonly property bool iconeRepetido: mi.icon === mi.applicationIconSource
    readonly property bool imagemRecebida: !!mi.icon && typeof mi.icon !== "string"
    readonly property bool menuAberto: (arquivo.item?.menuAberto ?? false) || (acaoDeTarefa.item?.menuAberto ?? false)
    readonly property bool arrastando: (arquivo.item?.arrastando ?? false) || (acaoDeTarefa.item?.arrastando ?? false) || (pronto.item?.dragging ?? false)
    readonly property real esq: (flutuante ? 15 : 13) * e
    readonly property real dir: (flutuante ? 15 : 13) * e
    implicitHeight: (flutuante ? 9 : 8) * e + coluna.height + (flutuante ? 15 : 12) * e

    readonly property string titulo: {
        const s = mi.summary
        if (!tarefa) return s
        const dom = "plasma_applet_org.kde.plasma.notifications"
        if (mi.jobState === Gerente.Notifications.JobStateSuspended) return s ? i18ndc(dom, "Job name, e.g. Copying is paused", "%1 (Paused)", s) : s
        if (mi.jobState === Gerente.Notifications.JobStateStopped) {
            if (mi.jobError) return s ? i18ndc(dom, "Job name, e.g. Copying has failed", "%1 (Failed)", s) : i18nd(dom, "Job Failed")
            return s ? i18ndc(dom, "Job name, e.g. Copying has finished", "%1 (Finished)", s) : i18nd(dom, "Job Finished")
        }
        return s
    }
    Accessible.role: flutuante ? Accessible.Notification : Accessible.ListItem
    Accessible.name: (critico ? "Importante. " : "") + mi.applicationName + ". " + titulo
    Accessible.description: mi.accessibleDescription || ""

    Column {
        id: coluna
        x: a.esq
        y: (a.flutuante ? 9 : 8) * a.e
        width: a.width - a.esq - a.dir
        spacing: 0

        Cabeca {
            id: cabeca
            width: parent.width + 6 * a.e
            mi: a.mi
            cores: a.cores
            escala: a.e
            flutuante: a.flutuante
            critico: a.critico
            titulo: a.agrupado ? a.titulo : ""
            comMenu: arquivo.item?.ampla ?? false
            menuAberto: arquivo.item?.menuAberto ?? false
            onPediuMenu: (b) => arquivo.item.abrirMenu(b)
        }
        Item { width: 1; height: a.agrupado ? 1 : 5 * a.e }
        Item {                                   // título e mensagem, com a imagem ao lado
            id: miolo
            width: parent.width
            height: Math.max(textos.height, lado.mostra ? lado.height : 0)
            // pelo que há para mostrar, e não pela altura: um item oculto mede zero e nunca voltaria a aparecer
            visible: a.mi.body.length > 0 || (!a.agrupado && a.titulo !== "") || lado.mostra
            Column {
                id: textos
                anchors.verticalCenter: parent.verticalCenter
                width: parent.width - (lado.mostra ? lado.width + 12 * a.e : 0)
                spacing: 2 * a.e
                Text {
                    width: parent.width
                    visible: text !== "" && !a.agrupado
                    text: a.titulo
                    textFormat: Text.PlainText
                    wrapMode: Text.Wrap
                    maximumLineCount: 3
                    elide: Text.ElideRight
                    color: a.cores.texto
                    font.pixelSize: Math.round(15 * a.e)
                    font.weight: 650
                    lineHeight: 1.06
                    Accessible.ignored: true
                }
                Item {
                    id: lugar
                    visible: a.mi.body.length > 0
                    width: parent.width
                    height: visible ? Math.min(corpo.implicitHeight, a.flutuante ? 8 * 18.8 * a.e : Infinity) : 0
                    // como no Plasma: a mensagem é selecionável, e um clique nela vale como ação padrão do aviso. Só no flutuante: no histórico
                    // este item ficaria com a roda do mouse, que é da lista
                    KQCA.MouseEventListener {
                        id: ouvinte
                        anchors.fill: parent
                        enabled: a.flutuante
                        onClicked: if (a.mi.hasDefaultAction && !corpo.hoveredLink) a.mi.defaultActionInvoked()
                    }
                    Item {                       // texto longo: até oito linhas no aviso, e a roda leva ao resto; inteiro no histórico
                        id: rolo
                        parent: a.flutuante ? ouvinte : lugar
                        anchors.fill: parent
                        readonly property real sobra: Math.max(0, corpo.implicitHeight - height)
                        readonly property bool interactive: sobra > 0.5
                        property real contentY: 0
                        onSobraChanged: contentY = Math.min(contentY, sobra)
                        clip: interactive
                        WheelHandler {
                            enabled: rolo.interactive
                            acceptedDevices: PointerDevice.Mouse | PointerDevice.TouchPad
                            onWheel: (w) => { rolo.contentY = Math.max(0, Math.min(rolo.sobra, rolo.contentY - (w.pixelDelta.y || w.angleDelta.y * 0.45))) }
                        }
                        Kirigami.SelectableLabel {
                            id: corpo
                            width: rolo.width
                            y: -Math.round(rolo.contentY)
                            padding: 0
                            leftPadding: 0
                            rightPadding: 0
                            topPadding: 0
                            bottomPadding: 0
                            wrapMode: TextEdit.Wrap
                            text: "<style>a { color: " + a.cores.destaqueTexto + "; }</style><div style=\"line-height:114%\">" + a.mi.body + "</div>"
                            textFormat: TextEdit.RichText
                            color: a.cores.apoio
                            font.pixelSize: Math.round(13.5 * a.e)
                            selectByMouse: !Kirigami.Settings.tabletMode
                            cursorShape: a.flutuante && a.mi.hasDefaultAction && !hoveredLink ? Qt.PointingHandCursor : undefined
                            onLinkActivated: (l) => Qt.openUrlExternally(l)
                            Accessible.ignored: true
                        }
                    }
                    Rectangle {                  // onde o texto está, só quando há mais do que cabe; na margem, para não mexer na largura do texto
                        visible: rolo.interactive
                        x: parent.width + 5 * a.e
                        width: 3
                        radius: 1.5
                        color: a.cores.apoio
                        opacity: 0.6
                        height: Math.max(18, rolo.height * rolo.height / Math.max(1, corpo.implicitHeight))
                        y: (rolo.height - height) * rolo.contentY / Math.max(1, rolo.sobra)
                    }
                }
            }
            Item {
                id: lado
                readonly property bool mostra: a.tarefa ? pronto.item?.shown ?? false : !a.comArquivo && !a.iconeRepetido && (a.imagemRecebida ? recorte.temImagem : icone.valid)
                visible: mostra
                anchors.right: parent.right
                anchors.verticalCenter: parent.verticalCenter
                readonly property real medida: (a.tarefa ? 48 : 40) * a.e      // o ícone do arquivo é o do Plasma, que só desenha em medidas de ícone
                width: a.imagemRecebida ? recorte.width : medida
                height: a.imagemRecebida ? recorte.height : medida
                // imagem recebida: inteira, com cantos suaves. O Plasma não diz se é um retrato, então nada de círculo nem de corte
                Recorte { id: recorte; imagem: a.imagemRecebida ? a.mi.icon : undefined; maxW: 78 * a.e; maxH: 48 * a.e; minimo: 48 * a.e; raio: 10 * a.e; escuro: a.cores.escuro }
                Kirigami.Icon { id: icone; anchors.fill: parent; roundToIconSize: false; source: a.imagemRecebida || a.iconeRepetido ? "" : a.mi.icon || ""; visible: !a.tarefa && !a.imagemRecebida && valid }
                Loader {                         // o arquivo que a tarefa deixou, se for um só e ainda existir
                    id: pronto
                    anchors.fill: parent
                    readonly property bool cabe: a.tarefa && a.mi.jobState === Gerente.Notifications.JobStateStopped && String(a.mi.jobDetails?.effectiveDestUrl ?? "") !== ""
                    function por() { if (cabe && status === Loader.Null) setSource(Qt.resolvedUrl("IconeDoArquivo.qml"), { modelInterface: a.mi }); else if (!cabe) source = "" }
                    onCabeChanged: por()
                    Component.onCompleted: por()
                }
            }
        }
        Loader {
            id: arquivo
            width: parent.width
            active: a.comArquivo
            visible: active
            sourceComponent: Arquivo { mi: a.mi; cores: a.cores; escala: a.e; flutuante: a.flutuante; largura: coluna.width; programa: a.programa }
        }
        Loader {
            id: acaoDeTarefa
            width: parent.width
            active: a.tarefa
            visible: active
            sourceComponent: Tarefa { mi: a.mi; flutuante: a.flutuante; cores: a.cores; escala: a.e; largura: coluna.width }
        }
        Loader {
            id: acoes
            width: parent.width
            active: !a.tarefa && !a.comArquivo && (a.mi.actionNames.length > 0 || a.mi.hasReplyAction || (!a.flutuante && a.mi.addDefaultAction))
            visible: active
            sourceComponent: Item {
                implicitHeight: lista.height + 11 * a.e
                Acoes { id: lista; y: 11 * a.e; width: coluna.width; mi: a.mi; cores: a.cores; escala: a.e; historico: !a.flutuante; programa: a.programa }
            }
        }
    }
    // quanto falta para o aviso sair: a contagem é a do Plasma, que para com o ponteiro em cima
    Item {
        visible: a.flutuante && !a.critico && !a.tarefa && Nativas.Globals.notificationSettings.showPopupTimeout && a.mi.timeout > 0
        anchors.left: parent.left
        anchors.bottom: parent.bottom
        width: Math.round(a.width * Math.max(0, Math.min(1, a.mi.remainingTime / Math.max(1, a.mi.timeout))))
        height: 2
        clip: true
        Rectangle { y: parent.height - height; width: a.width; height: a.height; radius: a.raio; color: a.cores.escuro ? "#a7d5ff" : "#155e99" }
    }
}
