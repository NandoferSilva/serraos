// SerraOS (17/12/2026): com as ilhas na mesma altura da central (56), os ícones da bandeja
// ficavam pequenos perto do resto. "Ajustar à altura do painel" deixa o KDE escolher o
// tamanho certo (continua configurável em "Configurar bandeja do sistema").
var feitos = 0;
panels().forEach(function (painel) {
    painel.widgets().filter(function (w) { return w.type === "org.kde.plasma.systemtray"; }).forEach(function (bandeja) {
        // Plasma antigo: a bandeja tinha uma "contenção" própria; no Plasma atual a
        // configuração fica no próprio widget
        var id = bandeja.readConfig("SystrayContainmentId", "");
        var c = (id !== "" && desktopById(id)) || bandeja;
        c.currentConfigGroup = ["General"];
        c.writeConfig("scaleIconsToFit", true);
        c.reloadConfig();
        feitos++;
    });
});
print((panels().length && feitos ? "ok" : "esperar") + " bandejas com ícones ajustados: " + feitos);
