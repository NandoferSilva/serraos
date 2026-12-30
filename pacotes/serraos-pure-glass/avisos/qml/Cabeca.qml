// SerraOS — avisos: a linha de cima, com a origem, a hora e os botões que o Plasma permite para este aviso. Também é o título de um grupo no histórico.
import QtQuick
import QtQuick.Layouts
import org.kde.kirigami as Kirigami
import org.kde.coreaddons as KCoreAddons
import org.kde.notificationmanager as Gerente
import plasma.applet.org.kde.plasma.notifications as Nativas
import org.serraos.painel

RowLayout {
    id: c
    property var mi
    property Cores cores
    property real escala: 1
    property bool flutuante: false
    property bool critico: false
    property string titulo                       // dentro de um grupo, o título toma o lugar da origem
    property string dicaFechar
    property bool forte: false                   // título de grupo: fica direto sobre o vidro do painel
    property bool comMenu: false                 // imagem ampla: o "…" do arquivo vem para cá
    property bool menuAberto: false
    signal pediuMenu(Item botao)
    readonly property real e: escala
    readonly property string dominio: "plasma_applet_org.kde.plasma.notifications"
    readonly property string origem: mi.applicationName + (mi.originName ? " · " + mi.originName : "")
    readonly property bool parada: mi.jobState !== Gerente.Notifications.JobStateRunning && mi.jobState !== Gerente.Notifications.JobStateSuspended
    readonly property bool tarefa: mi.notificationType === Gerente.Notifications.JobType
    spacing: 7 * e
    implicitHeight: 26 * e

    property string quando
    function agora() {                           // a mesma regra de textos do Plasma
        const t = mi.time
        if (!t || isNaN(t.getTime()) || (tarefa && !parada)) { quando = ""; return }
        const min = Math.floor((Date.now() - t.getTime()) / 60000)
        if (min < 1) quando = mi.inHistory ? i18ndc(dominio, "Notification was added less than a minute ago, keep short", "Just now") : ""
        else if (min < 60) quando = i18ndcp(dominio, "Notification was added minutes ago, keep short", "%1 min ago", "%1 min ago", min)
        else if (min < 60 * 22) quando = Qt.formatTime(t, Qt.locale().timeFormat(Locale.ShortFormat).replace(/.ss?/i, ""))
        else quando = KCoreAddons.Format.formatRelativeDate(t, Locale.ShortFormat)
    }
    readonly property string resta: {
        const j = tarefa && mi.jobState === Gerente.Notifications.JobStateRunning ? mi.jobDetails : null
        if (!j || !j.speed || j.totalBytes <= j.processedBytes) return ""
        const s = (j.totalBytes - j.processedBytes) / j.speed
        if (s < 0.5 || s >= 18000) return ""
        if (s < 60) return i18ndcp(dominio, "seconds remaining, keep short", "%1 s remaining", "%1 s remaining", Math.round(s))
        if (s < 3600) return i18ndcp(dominio, "minutes remaining, keep short", "%1 min remaining", "%1 min remaining", Math.round(s / 60))
        return i18ndcp(dominio, "hours remaining, keep short", "%1 h remaining", "%1 h remaining", Math.round(s / 3600))
    }
    Component.onCompleted: agora()
    Connections { target: Nativas.Globals; function onTimeChanged() { c.agora() } }
    Connections { target: c.mi; ignoreUnknownSignals: true; function onTimeChanged() { c.agora() } function onJobStateChanged() { c.agora() } }

    Kirigami.Icon {
        visible: valid && c.titulo === ""
        Layout.preferredWidth: 20 * c.e
        Layout.preferredHeight: 20 * c.e
        roundToIconSize: false
        source: c.mi.applicationIconSource
    }
    Glifo { visible: c.critico; nome: "alerta"; tamanho: 17 * c.e; cor: c.cores.alerta }
    Text {
        Layout.fillWidth: true
        text: c.titulo || c.origem
        textFormat: Text.PlainText
        elide: c.titulo ? Text.ElideRight : Text.ElideMiddle
        color: c.titulo || c.forte ? c.cores.texto : c.cores.apoio
        font.pixelSize: Math.round((c.titulo ? 14 : 12.5) * c.e)
        font.weight: 600
        Accessible.ignored: true
    }
    Text {
        visible: text !== ""
        text: c.resta || c.quando
        textFormat: Text.PlainText
        color: c.cores.apoio
        font.pixelSize: Math.round(12 * c.e)
        font.features: { "tnum": 1 }
        Layout.rightMargin: 2 * c.e
    }
    Row {
        spacing: 1
        BotaoGlifo {
            id: mais
            visible: c.comMenu
            cores: c.cores; escala: c.e; glifo: "mais"; tamanho: 18; aberto: c.menuAberto
            nome: i18nd(c.dominio, "More Options…"); descricao: c.origem
            onAcionado: c.pediuMenu(mais)
        }
        BotaoGlifo {
            visible: c.mi.configurable
            cores: c.cores; escala: c.e; glifo: "ajustes"
            nome: c.mi.configureActionLabel || i18nd(c.dominio, "Configure"); descricao: c.origem
            onAcionado: c.mi.configureClicked()
        }
        BotaoGlifo {
            visible: c.mi.dismissable
            cores: c.cores; escala: c.e; glifo: c.mi.dismissed ? "restaurar" : "minimizar"
            nome: c.mi.dismissed ? i18ndc(c.dominio, "Opposite of minimize", "Restore") : i18nd(c.dominio, "Minimize"); descricao: c.origem
            onAcionado: c.mi.dismissClicked()
        }
        BotaoGlifo {
            visible: c.mi.closable
            cores: c.cores; escala: c.e; glifo: "fechar"; cheio: c.forte
            nome: c.dicaFechar || i18nd(c.dominio, "Close"); descricao: c.origem
            onAcionado: c.mi.closeClicked()
        }
    }
}
