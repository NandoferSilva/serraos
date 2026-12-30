// SerraOS — avisos: o histórico. A lista, os grupos, a limpeza, o Não perturbe e as teclas são os do Plasma; cada entrada recebe o mesmo desenho do aviso.
import QtQuick
import QtQuick.Layouts
import org.serraos.painel

Item {
    id: h
    visible: false
    property var mini: null
    property var serraos: null
    property var registro
    property var vestir
    property var descer
    property var guardar
    property Item lista: null
    property var moldura: null
    readonly property string id_: "org.kde.plasma.notifications"

    // ---- a altura do painel pelo conteúdo, como os outros da bandeja: a moldura do SerraOS já faz a conta, falta só este entrar na lista dela
    onSerraosChanged: if (serraos) {
        for (const o of [...serraos.children, ...serraos.data ?? []]) if (o && ("comLista" in o) && ("medir" in o)) moldura = o
        if (moldura && moldura.comLista.indexOf(id_) < 0) { moldura.comLista.push(id_); moldura.lembradas = {}; moldura.agendar() }
        else if (!moldura) console.warn(registro, "serraos-avisos: sem a moldura da bandeja · a altura do histórico fica fixa")
    }
    // o histórico cresce até 60% da área: com ele aberto, um aviso que chega ainda cabe acima ou abaixo, sem cobrir o painel
    readonly property rect area: serraos && ("availableScreenRect" in serraos) ? serraos.availableScreenRect : Qt.rect(0, 0, 0, 0)
    Binding {
        target: h.moldura
        when: h.moldura !== null && h.moldura.qual === h.id_ && h.area.height > 0
        property: "areaUtil"
        value: Qt.rect(h.area.x, h.area.y, h.area.width, Math.round(h.area.height * 0.6))
        restoreMode: Binding.RestoreBindingOrValue
    }
    function sair() {
        if (moldura) { const i = moldura.comLista.indexOf(id_); if (i >= 0) moldura.comLista.splice(i, 1); moldura.lembradas = {}; moldura.agendar() }
        moldura = null
        lista = null
    }

    onMiniChanged: procurar()
    Connections {
        target: h.mini
        ignoreUnknownSignals: true
        function onFullRepresentationItemChanged() { h.procurar() }
        function onExpandedChanged() { h.procurar() }
    }
    function procurar() {
        const p = mini ? mini.fullRepresentationItem : null
        if (!p) { lista = null; return }
        const l = descer(p, (x) => ("contentHeight" in x) && ("section" in x) && ("currentIndex" in x) && ("contentItem" in x), 0)
        if (l === lista) { if (l) varrer(); return }
        lista = l
        if (l) { varrer(); medir() } else console.warn(registro, "serraos-avisos: sem a lista do histórico · ele continua nativo")
    }
    Connections {
        target: h.lista ? h.lista.contentItem : null
        function onChildrenChanged() { Qt.callLater(h.varrer) }
    }
    // na primeira abertura, a moldura pode medir antes de a lista existir e ficar na altura de reserva: quando a lista tem conteúdo, ela mede de novo
    Connections {
        target: h.lista
        function onContentHeightChanged() { h.medir() }
        function onVisibleChanged() { h.medir() }
    }
    function medir() { if (moldura && moldura.qual === id_ && moldura.lista !== lista) moldura.agendar() }
    Component { id: entradaComp; Entrada { } }
    component Entrada: Item {                    // acompanha uma linha: o Plasma pode trocar o conteúdo dela quando um grupo abre ou fecha
        id: en
        objectName: "serraos-entrada"
        visible: false
        property var carga
        property var linha
        function por() {
            const i = carga ? carga.item : null
            if (!i) return
            try {
                const n = h.descer(i, (x) => ("modelInterface" in x) && ("footer" in x) && ("menuOpen" in x), 0)
                if (n) { h.vestir(n, en.linha && en.linha.model ? en.linha.model.notifyRcName : ""); return }
                if (("modelInterface" in i) && ("closeButtonTooltip" in i)) h.vestirGrupo(i)
            } catch (e) { console.warn(h.registro, "serraos-avisos: uma entrada do histórico ficou nativa:", e) }
        }
        Connections { target: en.carga; ignoreUnknownSignals: true; function onItemChanged() { en.por() } }
        Component.onCompleted: por()
    }
    function varrer() {
        if (!lista) return
        for (const c of lista.contentItem.children) {
            if (("dismissRequested" in c) && c.contentItem && ("sourceComponent" in c.contentItem)) {
                if (![...c.children].some((x) => x.objectName === "serraos-entrada")) entradaComp.createObject(c, { carga: c.contentItem, linha: c })
            } else if (c.children.length === 1 && c.children[0].imagePath === "widgets/line" && c.children[0].opacity > 0) {
                const s = c.children[0]; s.opacity = 0; guardar({ despir: () => { if (s) s.opacity = 1 } })      // os cartões já separam os aplicativos
            }
        }
    }
    Component { id: grupoComp; Grupo { } }
    component Grupo: Item {                      // o título de um grupo, no lugar da linha nativa
        id: g
        objectName: "serraos-aviso"
        property Item nativo: null
        property bool ligado: true
        property var nativas: []
        Layout.fillWidth: true
        implicitHeight: 28 * tema.escala
        Tema { id: tema }
        Component.onCompleted: { const l = []; for (const f of nativo.children) if (f !== g) l.push(f); nativas = l }
        Instantiator {
            model: g.nativas
            delegate: Binding { required property var modelData; target: modelData; when: g.ligado; property: "visible"; value: false; restoreMode: Binding.RestoreBindingOrValue }
        }
        Cabeca { anchors.fill: parent; anchors.leftMargin: 5; anchors.rightMargin: 7; mi: g.nativo.modelInterface; cores: tema.cores; escala: tema.escala; dicaFechar: g.nativo.closeButtonTooltip; forte: true }
        function despir() { if (!ligado) return; ligado = false; visible = false; destroy() }
    }
    function vestirGrupo(n) {
        if ([...n.children].some((x) => x.objectName === "serraos-aviso")) return
        const g = grupoComp.createObject(n, { nativo: n })
        if (g) guardar(g)
    }
}
