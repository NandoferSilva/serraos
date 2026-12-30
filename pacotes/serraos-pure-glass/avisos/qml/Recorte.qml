// SerraOS — avisos: uma imagem inteira, na proporção dela, com cantos suaves. Nunca amplia além do tamanho original, salvo até um mínimo legível.
import QtQuick
import QtQuick.Effects
import org.kde.kquickcontrolsaddons as KQCA

Item {
    id: r
    property var imagem
    property real maxW: 48
    property real maxH: 48
    property real minimo: 0
    property real raio: 10
    property bool escuro: false
    readonly property bool temImagem: img.nativeWidth > 0 && img.nativeHeight > 0
    readonly property real fator: {
        if (!temImagem) return 0
        const cabe = Math.min(maxW / img.nativeWidth, maxH / img.nativeHeight)
        return Math.min(cabe, Math.max(1, minimo / Math.max(img.nativeWidth, img.nativeHeight)))
    }
    width: Math.round(img.nativeWidth * fator)
    height: Math.round(img.nativeHeight * fator)
    KQCA.QImageItem { id: img; anchors.fill: parent; visible: false; smooth: true; layer.enabled: true; layer.smooth: true }
    onImagemChanged: por()
    Component.onCompleted: por()
    function por() { img.image = imagem || undefined }      // sem valor, a peça do KDE volta a ficar vazia
    Item { id: molde; anchors.fill: parent; visible: false; layer.enabled: true; Rectangle { anchors.fill: parent; radius: r.raio } }
    MultiEffect { anchors.fill: parent; visible: r.temImagem; source: img; maskEnabled: true; maskSource: molde; maskThresholdMin: 0.5; maskSpreadAtMin: 1 }
    Rectangle { anchors.fill: parent; radius: r.raio; color: "transparent"; border.width: 1; border.color: Qt.rgba(1, 1, 1, r.escuro ? 0.10 : 0.25) }
}
