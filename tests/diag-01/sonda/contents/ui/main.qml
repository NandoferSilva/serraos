// Sonda descartável do diagnóstico 01: só na VM. Observa e, sob comando, experimenta uma técnica por vez.
import QtQuick
import QtQuick.Layouts
import QtQuick.Window
import org.kde.plasma.plasmoid
import org.kde.kirigami as Kirigami
import org.serraos.topo
import org.serraos.olheiro
PlasmoidItem {
    id: raiz
    Layout.preferredWidth: 1
    preferredRepresentation: fullRepresentation
    fullRepresentation: Item { }
    function diz(...a) { console.warn("SONDA", ...a) }
    property Item bandeja: null
    property Item midiaApp: null
    Timer {
        interval: 60; repeat: true; running: raiz.bandeja === null
        onTriggered: {
            let p = raiz.parent
            while (p && !(p instanceof GridLayout)) p = p.parent
            for (const f of p ? p.children : []) if (f.applet && f.applet.plasmoid && f.applet.plasmoid.pluginName === "org.kde.plasma.systemtray") raiz.bandeja = f.applet
            if (raiz.bandeja) { raiz.diz("bandeja achada"); if (Plasmoid.configuration.midiaCedo) cedo.start() }
        }
    }
    Timer { id: cedo; interval: 30; repeat: true; property int n: 0; onTriggered: { ++n; const m = raiz.achar("org.kde.plasma.mediacontroller"); if (m) { stop(); raiz.diz("troca cedo, tentativa", n, "já criado:", m.fullRepresentationItem !== null); raiz.midiaApp = m; m.fullRepresentation = midiaComp } else if (n > 400) stop() } }
    Instantiator { id: modelo; active: raiz.bandeja !== null; model: raiz.bandeja ? raiz.bandeja.plasmoid.systemTrayModel : null; delegate: QtObject { required property var model } }
    function itens() { const l = []; for (let i = 0; i < modelo.count; ++i) { const m = modelo.objectAt(i).model; l.push({ itemId: m.itemId, text: m.display, estado: m.effectiveStatus, status: m.status, applet: m.applet ?? null }) } return l }
    function achar(id) { for (const i of itens()) if (i.itemId === id && i.applet) return i.applet; return null }
    function popup() { const w = bandeja ? bandeja.hiddenLayout.Window.window : null; return w }
    function dasClasses(c) { return Olheiro.janelas().filter((j) => Olheiro.classes(j).indexOf(c) >= 0) }
    Component { id: vidroComp; MaterialDock { z: -1000; anchors.fill: parent; escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark; comVidro: Vidro.desfoque; transparencia: escuro ? 0.32 : 0.38 } }
    property var postos: []
    function vestir(j) { const ok = Olheiro.vestir(j, 20, Vidro.desfoque); if (ok && !postos.some((p) => p.j === j)) postos.push({ j: j, v: vidroComp.createObject(j.contentItem) }); return ok }
    function despirTudo() { for (const p of postos) { if (p.v) p.v.destroy(); if (p.j) Olheiro.despir(p.j) } postos = [] }
    function fundos(item) {
        const m = {}
        const v = (i, n) => { if (!i || n > 40 || !i.visible) return; if (("imagePath" in i) && i.imagePath && i.width > 0 && i.opacity > 0) { const k = i.imagePath + (i.usedPrefix ? "[" + i.usedPrefix + "]" : "") + (i.width > 200 && i.height > 24 ? " GRANDE " + Math.round(i.width) + "×" + Math.round(i.height) : ""); m[k] = (m[k] || 0) + 1 } else if (i.toString().indexOf("QQuickRectangle") === 0 && i.color.a > 0.05 && i.width > 200) { const k = "Retângulo " + i.color + " " + Math.round(i.width) + "×" + Math.round(i.height); m[k] = (m[k] || 0) + 1 } for (const f of i.children) v(f, n + 1) }
        v(item, 0); return JSON.stringify(m)
    }
    // ---- mídia: conteúdo nosso dentro da bandeja nativa (esboço, só para provar o encaixe)
    Component {
        id: midiaComp
        ColumnLayout {
            id: m
            readonly property Item app: raiz.midiaApp
            objectName: "midia-da-sonda"; spacing: 10
            Layout.preferredHeight: 300
            Component.onCompleted: raiz.diz("mídia nossa criada; faixa:", app ? app.track : "?")
            Component.onDestruction: raiz.diz("mídia nossa destruída")
            Rectangle { Layout.fillWidth: true; Layout.margins: 14; Layout.preferredHeight: 150; radius: 12; color: "#33506a"; Text { anchors.centerIn: parent; text: "conteúdo do SerraOS"; color: "white"; font.pixelSize: 20 } }
            Text { Layout.leftMargin: 14; text: m.app ? m.app.track : ""; color: Kirigami.Theme.textColor; font.pixelSize: 17; font.bold: true }
            Text { Layout.leftMargin: 14; text: m.app ? m.app.identity + " · tocando: " + m.app.isPlaying : ""; color: Kirigami.Theme.textColor }
            Rectangle { objectName: "botao"; Layout.alignment: Qt.AlignHCenter; Layout.preferredWidth: 52; Layout.preferredHeight: 52; radius: 26; color: "#a9d0ff"; focus: true; Text { anchors.centerIn: parent; text: m.app && m.app.isPlaying ? "❚❚" : "▶" } MouseArea { anchors.fill: parent; onClicked: { raiz.diz("botão nosso"); m.app.togglePlaying() } } }
            Item { Layout.fillHeight: true }
        }
    }
    // ---- aviso: conteúdo nosso ligado ao modelo do próprio aviso
    Component {
        id: avisoComp
        Item {
            id: a
            property var mi; property var j
            implicitWidth: 366; implicitHeight: 118; anchors.fill: parent; z: 100
            Text { x: 6; y: 4; text: a.mi.applicationName; color: Kirigami.Theme.textColor; opacity: 0.8 }
            Text { x: 6; y: 28; text: a.mi.summary; color: Kirigami.Theme.textColor; font.bold: true; font.pixelSize: 16 }
            Text { x: 6; y: 52; width: 250; text: a.mi.body; color: Kirigami.Theme.textColor; wrapMode: Text.Wrap; maximumLineCount: 2; elide: Text.ElideRight }
            Kirigami.Icon { x: 300; y: 34; width: 48; height: 48; source: a.mi.icon }
            Text { x: 340; y: 2; text: "✕"; color: Kirigami.Theme.textColor; font.pixelSize: 16; MouseArea { anchors.fill: parent; anchors.margins: -6; onClicked: { raiz.diz("fechar nosso"); a.mi.closeClicked() } } }
            Repeater { model: a.mi.actionNames; Rectangle { required property int index; required property string modelData; x: 6 + index * 110; y: 90; width: 100; height: 24; radius: 8; color: "#a9d0ff"; Text { anchors.centerIn: parent; text: a.mi.actionLabels[parent.index] } MouseArea { anchors.fill: parent; onClicked: { raiz.diz("ação nossa", parent.modelData); a.mi.actionInvoked(parent.modelData) } } } }
        }
    }
    Component {
        id: osdComp
        Rectangle {
            id: o
            property var j
            color: "transparent"; anchors.fill: parent; z: 100
            Text { x: 14; anchors.verticalCenter: parent.verticalCenter; text: o.j.icon; color: Kirigami.Theme.textColor; font.pixelSize: 9; width: 40; elide: Text.ElideRight }
            Rectangle { x: 60; width: 160; height: 6; radius: 3; anchors.verticalCenter: parent.verticalCenter; color: "#55ffffff"; visible: o.j.showingProgress; Rectangle { height: 6; radius: 3; color: "#a9d0ff"; width: o.j.showingProgress ? parent.width * o.j.osdValue / o.j.osdMaxValue : 0 } }
            Text { anchors.right: parent.right; anchors.rightMargin: 14; anchors.verticalCenter: parent.verticalCenter; text: o.j.showingProgress ? o.j.osdValue + "%" : o.j.osdValue; color: Kirigami.Theme.textColor; font.pixelSize: 15 }
        }
    }
    readonly property string comando: Plasmoid.configuration.comando
    onComandoChanged: {
        const c = comando.split(";"); if (c.length < 2) return
        try { diz("#" + c[0], c.slice(1).join(";"), "→", executar(c[1], c[2], c[3])) } catch (e) { diz("#" + c[0], "ERRO", e) }
    }
    function executar(v, a, b) {
        switch (v) {
        case "itens": return "\n" + itens().map((i) => i.itemId + " | " + i.text + " | estado " + i.estado + " | " + (i.applet ? "miniaplicativo; painel " + (i.applet.preferredRepresentation ? "não tem" : i.applet.fullRepresentationItem ? "criado" : "ainda não criado") : "ícone de aplicativo (SNI)")).join("\n")
        case "abrir": { const p = achar(a); if (!p) return "não achei"; p.expanded = true; return p.expanded }
        case "estado": bandeja.systemTrayState.setActiveApplet(null); bandeja.systemTrayState.expanded = true; return "grade"
        case "fechar": bandeja.systemTrayState.expanded = false; return true
        case "janelas": return "\n" + Olheiro.janelas().map((j) => Olheiro.classes(j) + " | " + j.width + "×" + j.height + " em " + j.x + "," + j.y + " | visível " + j.visible + " | fundo nativo " + (Olheiro.fundoNativo(j) !== null) + " | " + j.objectName).join("\n")
        case "fundos": return fundos(popup().contentItem)
        case "vestir": return vestir(popup())
        case "vestirClasse": return dasClasses(a).map((j) => vestir(j)).join(",")
        case "despir": despirTudo(); return true
        case "trocar": { const m = achar("org.kde.plasma.mediacontroller"); const havia = m.fullRepresentationItem !== null; m.fullRepresentation = midiaComp; return "já havia painel criado: " + havia }
        case "quem": { const m = achar(a); return m.fullRepresentationItem ? m.fullRepresentationItem.objectName + " " + m.fullRepresentationItem : "sem painel" }
        case "botao": { const f = (i) => { for (const c of i.children) { if (c.objectName === "botao") return c; const r = f(c); if (r) return r } return null }; const b = f(midiaApp.fullRepresentationItem); const g = b.mapToItem(null, 26, 26); const w = popup(); return (w.x + g.x) + "," + (w.y + g.y) }
        case "afastar": { const w = popup(); w.removeBorderStrategy = 0; w.margin = Number(a); const s = Screen; w.restrictedPopupGeometry = Qt.rect(Number(b), 0, Screen.width - 2 * Number(b), Screen.height); return "margem " + w.margin + " em " + w.x + "," + w.y + " " + w.width + "×" + w.height }
        case "altura": { const w = popup(); const e = w.mainItem; e.Layout.minimumHeight = 100; w.height = Number(a); return w.width + "×" + w.height + " mínimo " + w.minimumHeight }
        case "tamanho": { const w = popup(); return w.width + "×" + w.height + " em " + w.x + "," + w.y + " visível " + w.visible }
        case "avisos": return "\n" + dasClasses("NotificationWindow").map((j) => j.width + "×" + j.height + " em " + j.x + "," + j.y + " vis " + j.visible + " | " + j.modelInterface.applicationName + " | " + j.modelInterface.summary + " | corpo " + j.modelInterface.body.length + " | imagem " + (typeof j.image) + " " + String(j.image).slice(0, 60) + " | ícone " + j.iconName + " | urls " + j.urls + " | ações " + j.modelInterface.actionNames + " / " + j.modelInterface.actionLabels + " | tempo " + j.effectiveTimeout + " | tipo " + j.type + " | % " + j.percentage).join("\n")
        case "avisoNosso": return dasClasses("NotificationWindow").map((j) => { vestir(j); for (const f of j.mainItem.children) f.visible = false; const n = avisoComp.createObject(j.mainItem, { mi: j.modelInterface, j: j }); j.mainItem.implicitHeight = n.implicitHeight; j.mainItem.implicitWidth = n.implicitWidth; return j.width + "×" + j.height }).join(" ")
        case "osd": return dasClasses("OsdWindow").map((j) => j.width + "×" + j.height + " em " + j.x + "," + j.y + " vis " + j.visible + " progresso " + j.showingProgress + " valor " + j.osdValue + " de " + j.osdMaxValue + " extra [" + j.osdAdditionalText + "] ícone " + j.icon + " tempo " + j.timeout).join(" ‖ ") || "nenhuma janela de OSD"
        case "osdNosso": return dasClasses("OsdWindow").map((j) => { vestir(j); j.mainItem.opacity = 0; osdComp.createObject(j.contentItem, { j: j }); j.width = 296; j.height = 46; return j.width + "×" + j.height }).join(" ")
        case "globais": { const g = Qt.createQmlObject('import QtQuick; import plasma.applet.org.kde.plasma.notifications as N; QtObject { property var g: N.Globals }', raiz).g; if (a) g.popupSpacing = Number(a); if (b) g.popupWidth = Number(b); return "largura " + g.popupWidth + " espaço " + g.popupSpacing + " borda " + g.popupEdgeDistance + " avisos " + g.popupInstantiator.count + " linha do tempo " + g.notificationSettings.showPopupTimeout + " duração " + g.notificationSettings.popupTimeout }
        }
        return "?"
    }
}
