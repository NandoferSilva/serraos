// SerraOS — bandeja do topo (0.7.19): o lugar da previsão. Dentro dele mora a do SerraOS ou, com "serraos-pure-glass previsao voltar" ou se faltar alguma
// peça, a do próprio Plasma, inteira. A troca vale na hora, sem recomeçar nada.
import QtQuick
import QtQuick.Layouts
import org.serraos.controles as Controles

FocusScope {
    id: lugar
    objectName: "serraos-previsao"
    property Item app: null              // o miniaplicativo nativo
    property var dados: null             // e quem guarda a previsão nele
    property Component nativo: null
    property var registro
    property bool falhou: false
    readonly property bool nossa: !Controles.Preferencia.previsaoDoPlasma && !falhou
    readonly property bool pronta: app !== null && dados !== null
    // sem ela (o painel nativo), a janela usa a medida que o Plasma reserva
    readonly property var serraosAltura: nossa && carga.item ? carga.item.altura : undefined
    implicitWidth: carga.item ? carga.item.implicitWidth : 0
    implicitHeight: carga.item ? carga.item.implicitHeight : 0
    Layout.minimumWidth: !nossa && carga.item ? carga.item.Layout.minimumWidth : -1
    Layout.minimumHeight: !nossa && carga.item ? carga.item.Layout.minimumHeight : -1

    Loader {
        id: carga
        anchors.fill: parent
        focus: true
        onStatusChanged: if (status === Loader.Error && lugar.nossa) { console.warn(lugar.registro, "serraos-bandeja: a previsão não carregou; fica a nativa"); Qt.callLater(() => lugar.falhou = true) }
    }
    function montar() {
        if (!pronta) return
        if (nossa) carga.setSource(Qt.resolvedUrl("Previsao.qml"), { app: app, dados: dados })
        else { carga.source = ""; carga.sourceComponent = nativo }
    }
    onProntaChanged: montar()
    onNossaChanged: montar()
}
