import QtQuick
Rectangle {
    id: cena
    width: 760; height: 620
    property bool escuro: true
    property alias painel: painel
    property var pedidos: []
    property string buscou: ""
    color: escuro ? "#1b3350" : "#a9c8e4"
    property string motivo: ""
    QtObject {
        id: falso
        property int estado: 2
        property var temperatura: 24.2
        property string icone: "weather-clouds-night"
        property string condicao: "parcialmente nublado"
        property var maxima: 30.1
        property var minima: 19.3
        property string credito: "Dados do Open-Meteo"
        property date atualizado: new Date()
        property bool semRede: false
        property bool atrasado: false
        property var prox: [["20h", 23, "weather-clouds-night", "parcialmente nublado"], ["21h", 22, "weather-overcast", "nublado"], ["22h", 22, "weather-overcast", "nublado"], ["23h", 21, "weather-showers-night", "chuva"]].map((x) => ({ hora: x[0], temperatura: x[1], icone: x[2], condicao: x[3] }))
        signal mudou()
        signal locais(var lista, bool falhou)
        function proximas() { return estado === 2 && !atrasado ? prox : [] }
        function conferirValidade() { }
        function buscar(t) { cena.buscou = t }
    }
    property alias falso: falso
    Tempo {
        id: painel
        x: 20; y: 20
        width: Math.ceil(implicitWidth); height: Math.ceil(implicitHeight)
        focus: true
        clima: falso
        lugar: "São Paulo, São Paulo, Brasil||-23.5475||-46.63611"
        escuro: cena.escuro
        comVidro: true
        transparencia: cena.escuro ? 0.32 : 0.38
        onEscolheu: (l, n) => { cena.pedidos.push([l, n]); lugar = l }
        onPedirFechar: (m) => cena.motivo = m
    }
}
