// SerraOS — avisos: uma tarefa em andamento (cópia, extração). A porcentagem, a pausa, o cancelamento e os detalhes são os da própria tarefa.
import QtQuick
import org.kde.kirigami as Kirigami
import org.kde.coreaddons as KCoreAddons
import org.kde.notificationmanager as Gerente
import plasma.applet.org.kde.plasma.notifications as Nativas
import org.serraos.painel

Column {
    id: t
    property var mi
    property Cores cores
    property real escala: 1
    property real largura: 300
    readonly property real e: escala
    readonly property var j: mi.jobDetails
    readonly property string dominio: "plasma_applet_org.kde.plasma.notifications"
    readonly property bool acabou: mi.jobState === Gerente.Notifications.JobStateStopped
    readonly property bool pausada: mi.jobState === Gerente.Notifications.JobStateSuspended
    readonly property bool menuAberto: menu.visible
    readonly property bool arrastando: Nativas.DragHelper.dragActive
    property bool aberta: false
    property bool flutuante: false
    readonly property var destino: j ? j.effectiveDestUrl : ""

    Nativas.FileInfo { id: info; url: t.j && t.j.totalFiles === 1 ? t.destino : "" }
    Nativas.FileMenu { id: menu; url: t.destino; onActionTriggered: (acao) => t.mi.fileActionInvoked(acao) }

    Item {                                       // em andamento
        visible: !t.acabou
        width: t.largura
        height: 36 * t.e
        Rectangle {
            id: trilho
            anchors.left: parent.left
            anchors.right: valor.left
            anchors.rightMargin: 10 * t.e
            anchors.verticalCenter: parent.verticalCenter
            anchors.verticalCenterOffset: 4 * t.e
            height: Math.round(4 * t.e)
            radius: height / 2
            color: t.cores.trilhoBarra
            Rectangle {
                height: parent.height
                radius: height / 2
                width: t.mi.percentage > 0 ? Math.max(height, parent.width * Math.min(100, t.mi.percentage) / 100) : 0
                color: t.cores.destaqueBarra
                opacity: t.pausada ? 0.55 : 1
            }
            Accessible.role: Accessible.ProgressBar
            Accessible.name: t.mi.percentage + "%"
        }
        TextMetrics { id: cem; font: valor.font; text: "100%" }
        Text {
            id: valor
            anchors.right: comandos.left
            anchors.rightMargin: 6 * t.e
            anchors.verticalCenter: trilho.verticalCenter
            width: Math.ceil(cem.advanceWidth)
            horizontalAlignment: Text.AlignRight
            text: t.mi.percentage + "%"
            color: t.cores.apoio
            font.pixelSize: Math.round(12 * t.e)
            font.features: { "tnum": 1 }
            Accessible.ignored: true
        }
        Row {
            id: comandos
            anchors.right: parent.right
            anchors.rightMargin: -5 * t.e
            anchors.verticalCenter: trilho.verticalCenter
            BotaoGlifo {
                visible: t.j ? t.j.hasDetails : false
                cores: t.cores; escala: t.e; glifo: t.aberta ? "recolher" : "descer"; lado: 28; aberto: t.aberta
                nome: t.aberta ? "Ocultar detalhes" : "Mostrar detalhes"
                onAcionado: t.aberta = !t.aberta
            }
            BotaoGlifo {
                visible: t.mi.suspendable
                cores: t.cores; escala: t.e; glifo: t.pausada ? "tocar" : "pausar"; lado: 28; cheio: true
                nome: t.pausada ? i18ndc(t.dominio, "Resume paused job", "Resume") : i18ndc(t.dominio, "Pause running job", "Pause")
                onAcionado: if (t.pausada) t.mi.resumeJobClicked(); else t.mi.suspendJobClicked()
            }
            BotaoGlifo {
                visible: t.mi.killable
                cores: t.cores; escala: t.e; glifo: "parar"; lado: 28; cheio: true
                nome: i18ndc(t.dominio, "Cancel running job", "Cancel")
                onAcionado: t.mi.killJobClicked()
            }
        }
    }
    // o gráfico de velocidade do próprio Plasma, só no aviso flutuante e com os detalhes abertos. Ele junta os pontos desde o começo (no máximo cem
    // por tarefa) e, fechado, não desenha nada. No histórico nasceria no meio da cópia e inventaria a parte que não viu: lá fica só o número
    Item {                                       // o lugar já fica guardado: o gráfico só começa com dois pontos, e a altura não pode pular
        visible: grafico.status === Loader.Ready && t.aberta && grafico.cabe && t.j.totalBytes > 0
        width: t.largura
        height: Math.round(138 * t.e)
        Loader {
            id: grafico
            anchors.fill: parent
            anchors.bottomMargin: 6 * t.e
            readonly property bool cabe: t.flutuante && t.j !== null && !t.acabou
            function por() { if (cabe && status === Loader.Null) setSource(Qt.resolvedUrl("Grafico.qml"), { modelInterface: t.mi }); else if (!cabe) source = "" }
            onCabeChanged: por()
            Component.onCompleted: por()
            visible: t.mi.percentage >= 2
            Binding { target: grafico.item; property: "expanded"; value: grafico.visible }
        }
    }
    Column {                                     // detalhes: de onde, para onde, quanto e a que velocidade
        visible: t.aberta && !t.acabou && t.j !== null
        width: t.largura
        topPadding: 3 * t.e
        spacing: 3 * t.e
        component Linha: Text {
            width: t.largura
            visible: text !== ""
            textFormat: Text.PlainText
            wrapMode: Text.WrapAtWordBoundaryOrAnywhere
            maximumLineCount: 4
            elide: Text.ElideRight
            color: t.cores.apoio
            font.pixelSize: Math.round(12 * t.e)
            font.features: { "tnum": 1 }
        }
        function rotulo(r, v) { return r && v ? i18ndc(t.dominio, "Row description, e.g. Source", "%1:", r) + " " + v : "" }
        function numero(n) { return n.toLocaleString(Qt.locale(), "f", 0) }
        Linha { text: t.j ? parent.rotulo(t.j.descriptionLabel1, t.j.descriptionValue1) : "" }
        Linha { text: t.j ? parent.rotulo(t.j.descriptionLabel2, t.j.descriptionValue2) : "" }
        Linha {
            text: {
                const j = t.j, l = []
                if (!j) return ""
                if (j.totalBytes > 0) l.push(i18ndc(t.dominio, "How many bytes have been copied", "%2 of %1", KCoreAddons.Format.formatByteSize(j.totalBytes), KCoreAddons.Format.formatByteSize(j.processedBytes)))
                if (j.totalFiles > 1) l.push(i18ndcp(t.dominio, "How many files have been copied", "%3 of %2 file", "%3 of %2 files", j.totalFiles, parent.numero(j.totalFiles), parent.numero(j.processedFiles)))
                if (j.speed > 0) l.push(i18ndc(t.dominio, "Bytes per second", "%1/s", KCoreAddons.Format.formatByteSize(j.speed)))
                return l.join(" · ")
            }
        }
    }
    Item {                                       // terminou: abrir o resultado e o menu do arquivo
        visible: t.acabou && String(t.destino) !== "" && !info.error
        width: t.largura
        height: 41 * t.e
        Row {
            y: 11 * t.e
            anchors.right: parent.right
            spacing: 6 * t.e
            BotaoTexto {
                cores: t.cores; escala: t.e; principal: true; maximo: t.largura - 40 * t.e
                visible: !info.openAction || info.openAction.enabled
                nome: info.openAction ? info.openAction.text.replace(/&(?!&)/, "") : t.j && t.j.totalFiles !== 1 ? i18nd(t.dominio, "Open Containing Folder") : i18nd(t.dominio, "Open")
                onAcionado: if (info.openAction) { const a = info.openAction; a.trigger(); t.mi.fileActionInvoked(a) } else t.mi.openUrl(t.destino)
            }
            BotaoGlifo {
                id: mais
                cores: t.cores; escala: t.e; glifo: "mais"; comFundo: true; lado: 30; tamanho: 18; aberto: menu.visible
                nome: i18nd(t.dominio, "More Options…")
                onAcionado: { menu.visualParent = mais; menu.open(-1, -1) }
            }
        }
    }
}
