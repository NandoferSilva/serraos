import QtQuick
import QtQuick.Templates as T
T.Control { id: r
 property alias text: t.text; property alias textFormat: t.textFormat; property alias wrapMode: t.wrapMode; property alias color: t.color; property alias selectByMouse: t.selectByMouse; property var cursorShape; readonly property alias hoveredLink: t.hoveredLink
 signal clicked(); signal linkActivated(string link)
 implicitHeight: t.implicitHeight; implicitWidth: t.implicitWidth
 contentItem: TextEdit { id: t; readOnly: true; selectByMouse: true; font: r.font; onLinkActivated: (l) => r.linkActivated(l)
  TapHandler { enabled: !t.selectByMouse; onTapped: r.clicked() } /* como no Kirigami 6: com o texto selecionável, o clique é de quem está por baixo */ } }
