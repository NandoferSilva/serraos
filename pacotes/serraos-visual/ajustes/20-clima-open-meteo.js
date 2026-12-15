// SerraOS: troca a fonte do clima da BBC (observação que fica horas parada) pela
// fonte Open-Meteo do SerraOS, mantendo São Paulo. Só mexe se ainda estiver na BBC.
var feitos = 0;
panels().forEach(function (painel) {
    painel.widgets().filter(function (w) { return w.type === "org.kde.plasma.weather"; }).forEach(function (clima) {
        clima.currentConfigGroup = ["WeatherStation"];
        var atual = clima.readConfig("provider", "");
        if (atual !== "" && atual !== "bbcukmet") return;
        clima.writeConfig("provider", "serraos_openmeteo");
        clima.writeConfig("placeInfo", "São Paulo, São Paulo, Brasil||-23.5475||-46.63611");
        clima.writeConfig("placeDisplayName", "São Paulo, SP");
        clima.writeConfig("updateInterval", 15);
        clima.reloadConfig();
        feitos++;
    });
});
print((panels().length ? "ok" : "esperar") + " climas trocados: " + feitos);
