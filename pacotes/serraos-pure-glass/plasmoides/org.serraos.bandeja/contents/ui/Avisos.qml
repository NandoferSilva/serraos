// SerraOS — avisos flutuantes e histórico (0.7.10): o conteúdo do SerraOS nas janelas e nos modelos do Plasma. As peças do miniaplicativo de
// notificações só existem depois que a bandeja o cria; por isso a espera. Num arquivo à parte: se o módulo faltar, só isto deixa de carregar.
import QtQuick
import org.serraos.avisos

Item {
    id: raiz
    visible: false
    property Item bandeja: null
    property var serraos: null
    property var mini: null                      // o miniaplicativo de notificações
    readonly property bool quer: mini !== null && !Escolha.doPlasma
    onQuerChanged: if (quer) carga.active = true; else sair()
    // quem desliga avisa antes de soltar: as ligações precisam estar vivas para devolver cada peça nativa ao que era
    function sair() { if (carga.item) carga.item.sair(); carga.active = false }

    Instantiator {
        active: raiz.bandeja !== null
        model: active ? raiz.bandeja.plasmoid.systemTrayModel : null
        delegate: QtObject {
            required property var model
            readonly property var mini: model.itemId === "org.kde.plasma.notifications" ? (model.applet ?? null) : null
            onMiniChanged: if (mini) raiz.mini = mini
            Component.onCompleted: if (mini) raiz.mini = mini
        }
    }
    Loader {
        id: carga
        active: false
        source: Qt.resolvedUrl("AvisosLigados.qml")
        onStatusChanged: if (status === Loader.Error) console.warn("serraos-avisos: sem as peças do Plasma ou do SerraOS; avisos e histórico continuam nativos")
        Binding { target: carga.item; property: "mini"; value: raiz.mini }
        Binding { target: carga.item; property: "serraos"; value: raiz.serraos }
    }
}
