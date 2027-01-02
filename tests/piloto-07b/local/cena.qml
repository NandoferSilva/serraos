import QtQuick
import org.kde.kirigami as Kirigami
import org.serraos.topo
Rectangle {
    id: cena
    width: 760; height: 1060
    property bool escuro: false
    property real texto: 10
    property real altoDaJanela: 0
    property alias painel: painel
    property alias falso: falso
    property int pediuConfigurar: 0
    color: escuro ? "#2b3c4d" : "#d3dde6"
    Binding { target: Kirigami.Theme; property: "backgroundColor"; value: cena.escuro ? "black" : "white" }
    Binding { target: Paisagem; property: "tamanhoTexto"; value: cena.texto }
    Item {
        id: app
        property string weatherPlaceInfo: "São Paulo, São Paulo, Brasil||-23.5475||-46.63611"
        property int displayTemperatureUnit: 0
        property int displaySpeedUnit: 1
        property int displayPressureUnit: 0
        property int displayVisibilityUnit: 2
        property bool expanded: true
        property var plasmoid: ({ internalAction: (q) => ({ trigger: () => ++cena.pediuConfigurar }) })
    }
    property alias app: app
    function dia(n, hoje, icone, condicao, chance, minima, maxima) { const d = new Date(2027, 0, 2 + n, 12), r = { data: Qt.formatDate(d, "yyyy-MM-dd"), hoje: hoje, icone: icone, condicao: condicao }; if (chance !== undefined) r.chance = chance; if (minima !== undefined) r.minima = minima; if (maxima !== undefined) r.maxima = maxima; return r }
    readonly property var semana: [dia(0, true, "weather-storm", "trovoada", 39, 20.2, 29.1), dia(1, false, "weather-mist", "nevoeiro", 31, 19, 29), dia(2, false, "weather-mist", "nevoeiro", 24, 20, 31), dia(3, false, "weather-storm", "trovoada", 38, 20, 28), dia(4, false, "weather-storm", "trovoada", 51, 20, 28), dia(5, false, "weather-mist", "nevoeiro", 41, 20, 29), dia(6, false, "weather-mist", "nevoeiro", 38, 20, 30)]
    function previsao(mais, dias, avisos) {
        const lugar = app.weatherPlaceInfo.split("||"); return { station: { place: lugar[0].split(",")[0], latitude: Number(lugar[1]), longitude: Number(lugar[2]) }, metaData: { credit: "Dados do Open-Meteo", creditURL: "https://open-meteo.com", temperatureUnit: 1, windSpeedUnit: 1, pressureUnit: 1, humidityUnit: 1, visibilityUnit: 1 }, warnings: avisos ?? null, futureDays: { lista: dias ?? semana },
            lastObservation: Object.assign({ temperature: 24.2, windchill: 27.1, windSpeed: 5.9, windGust: 19.1, windDirection: "WNW", pressure: 934.6, humidity: 79, currentConditions: "poucas nuvens", conditionIcon: "weather-few-clouds", observationTimestamp: new Date() }, mais ?? {}) }
    }
    QtObject { id: falso; property int status: 0; property var forecast: null }
    ListModel { id: doisAvisos; ListElement { description: "Tempestade: risco de alagamentos na Grande São Paulo"; priority: 3; info: "https://exemplo"; timestamp: 0 } ListElement { description: "Baixa umidade"; priority: 1; info: ""; timestamp: 0 } }
    property alias doisAvisos: doisAvisos
    Previsao {
        id: painel
        x: 20; y: 20
        width: 432 * cena.texto / 10
        height: cena.altoDaJanela > 0 ? cena.altoDaJanela : altura
        app: app; dados: falso
        focus: true
    }
    Component.onCompleted: falso.forecast = previsao()
}
