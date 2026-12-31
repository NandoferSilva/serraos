// a linha do som sobre uma barra com as mesmas propriedades da do Plasma
import QtQuick
import QtQuick.Controls.Basic as B
import org.serraos.controles
import org.serraos.painel
Rectangle {
    width: 420; height: 60; color: "#26333f"
    property alias s: s; property alias t: t
    property alias som: som
    QtObject { id: som; property bool muted: false; property bool corked: false; property var properties: ({}) }
    B.Slider { id: s; x: 20; y: 20; width: 302; from: 0; to: 65536; value: 26214; property real volume: 0; property bool muted: false; property bool showVolumeIndicator: true; property var volumeObject: som
        Barra { id: t; alvo: s; roupa: QtObject { property Cores cores: Cores { } property real escala: 1 } } }
    function achar(i) { if (i.objectName === "serraos-linha") return i; for (const c of i.children) { const r = achar(c); if (r) return r } return null }
    function medir(vol, nivel, to, props, mudo) { s.to = to; s.value = vol * 65536; som.properties = props; som.muted = mudo; s.volume = nivel; const l = achar(t); return [l.visible ? l.width : 0, l.parent.width, l.parent.parent.width] }
    function pausar(v) { som.corked = v }
    function nivel(v) { s.volume = v; const l = achar(t); return l.visible ? l.width : 0 }
    function nativa(v) { Preferencia.linhaDoPlasma = v }
}
