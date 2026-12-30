// SerraOS — avisos: liga o conteúdo do SerraOS aos avisos flutuantes e ao histórico do Plasma. O serviço, as janelas, a pilha, o tempo, o
// foco e as ações são os nativos: aqui só entra o desenho, e cada peça interna é conferida antes. O que faltar fica como o Plasma faz.
// Em repouso nada roda: tudo parte de um aviso que chega ou do histórico que abre.
import QtQuick
import QtQuick.Window
import org.kde.kirigami as Kirigami
import plasma.applet.org.kde.plasma.notifications as Nativas

Item {
    id: raiz
    visible: false
    property var mini: null                      // o miniaplicativo de notificações, na bandeja
    property var serraos: null                   // org.serraos.bandeja
    readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)
    LoggingCategory { id: diario; name: "serraos.avisos"; defaultLogLevel: LoggingCategory.Warning }
    readonly property var globais: Nativas.Globals
    property bool serve: false
    property int recuos: 16                      // as margens que a janela nativa soma ao conteúdo
    property var feitos: []                      // tudo que foi vestido e ainda existe, para despir ao sair

    function falta(o) { console.warn(diario, "serraos-avisos: sem", o, "· fica o nativo"); return false }
    function tem(o, nomes, onde) { for (const n of nomes) if (!(n in o)) return falta("“" + n + "” " + onde); return true }
    readonly property var pecas: ["index", "applicationName", "applicationIconSource", "originName", "summary", "body", "icon", "urls", "urgency", "time",
        "configurable", "dismissable", "closable", "hasDefaultAction", "actionNames", "actionLabels", "hasReplyAction", "replying", "hasPendingReply",
        "notificationType", "jobState", "jobDetails", "percentage", "suspendable", "killable", "timeout", "remainingTime", "inHistory", "inGroup",
        "closeClicked", "configureClicked", "dismissClicked", "actionInvoked", "bodyClicked", "replied", "openUrl", "fileActionInvoked",
        "forceActiveFocusRequested", "suspendJobClicked", "resumeJobClicked", "killJobClicked"]

    Component.onCompleted: {
        const g = globais
        if (!g || !tem(g, ["popupWidth", "popupSpacing", "popupEdgeDistance", "popupInstantiator", "notificationSettings", "timeChanged"], "no miniaplicativo de notificações")) return
        serve = true
        for (let i = 0; i < g.popupInstantiator.count; ++i) vestirAviso(g.popupInstantiator.objectAt(i))
        console.debug(diario, "serraos-avisos: ligado")
    }
    // medidas aprovadas: 366 de largura por fora, 11 entre avisos e 15 até a borda. O lugar e a tela continuam os da preferência do Plasma
    Binding { target: raiz.globais; when: raiz.serve; property: "popupWidth"; value: Math.round(366 * raiz.escala) - raiz.recuos; restoreMode: Binding.RestoreBindingOrValue }
    Binding { target: raiz.globais; when: raiz.serve; property: "popupSpacing"; value: 11; restoreMode: Binding.RestoreBindingOrValue }
    Binding { target: raiz.globais; when: raiz.serve; property: "popupEdgeDistance"; value: 15; restoreMode: Binding.RestoreBindingOrValue }

    Component { id: vestidoComp; Vestido { } }
    function vestir(nativo, janela, programa) {
        if (!nativo || !nativo.modelInterface || !tem(nativo.modelInterface, pecas, "no aviso")) return null
        for (const f of nativo.children) if (f.objectName === "serraos-aviso") return f
        const v = vestidoComp.createObject(nativo, { nativo: nativo, janela: janela, registro: diario, programa: programa || "" })
        if (!v) return falta("o conteúdo do SerraOS") || null
        if (!v.pronto) { v.despir(); return null }
        feitos = feitos.filter((x) => x)
        feitos.push(v)
        return v
    }
    // ---- avisos flutuantes: a janela nasce, e o Plasma avisa antes do primeiro quadro
    function vestirAviso(j) {
        if (!j || !tem(j, ["modelInterface", "mainItem", "contentItem", "leftPadding", "topPadding", "rightPadding", "bottomPadding"], "na janela do aviso")) return
        recuos = j.leftPadding + j.rightPadding
        const n = descer(j.mainItem, (x) => ("modelInterface" in x) && ("footer" in x) && ("menuOpen" in x) && ("dragging" in x), 0)
        if (!n) { falta("o conteúdo do aviso"); return }
        const v = vestir(n, j, j.notifyRcName)
        if (v) console.debug(diario, "serraos-avisos: aviso", j.modelInterface.applicationName, "·", n.modelInterface.actionNames.length, "ações")
    }
    function descer(item, serve, n) {
        if (!item || n > 12) return null
        if (serve(item)) return item
        for (const f of item.children) { const r = descer(f, serve, n + 1); if (r) return r }
        return null
    }
    Connections {
        target: raiz.serve ? raiz.globais.popupInstantiator : null
        function onObjectAdded(i, objeto) { try { raiz.vestirAviso(objeto) } catch (e) { raiz.falta("como vestir o aviso (" + e + ")") } }
    }
    // ---- histórico
    Historico {
        id: historico
        mini: raiz.serve ? raiz.mini : null
        serraos: raiz.serraos
        registro: diario
        vestir: (n, programa) => raiz.vestir(n, null, programa)
        descer: raiz.descer
        guardar: (v) => { raiz.feitos.push(v) }
    }
    // quem tira o miniaplicativo chama isto antes: as ligações precisam estar vivas para devolver cada peça nativa ao que era
    function sair() {
        if (!serve) return
        serve = false
        historico.sair()
        for (const v of feitos) if (v && typeof v.despir === "function") v.despir()
        feitos = []
    }
    Component.onDestruction: sair()
}
