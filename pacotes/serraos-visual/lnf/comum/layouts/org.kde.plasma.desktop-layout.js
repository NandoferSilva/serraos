// SerraOS — área de trabalho com três ilhas flutuantes na parte de baixo:
// clima (esquerda), dock com o menu Iniciar (centro), sistema e relógio (direita).

var telas = desktopsForActivity(currentActivity());
for (var i = 0; i < telas.length; i++) {
    telas[i].wallpaperPlugin = "org.kde.image";
    telas[i].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    telas[i].writeConfig("Image", "/usr/share/wallpapers/SerraOS-mantiqueira/");
}

function ilha(alinhamento, altura) {
    var p = new Panel;
    p.location = "bottom";
    p.alignment = alinhamento;
    p.floating = true;
    p.lengthMode = "fit";
    p.height = altura;
    p.hiding = "none";
    return p;
}

// Esquerda: clima
var esquerda = ilha("left", 44);
var clima = esquerda.addWidget("org.kde.plasma.weather");
clima.currentConfigGroup = ["WeatherStation"];
clima.writeConfig("provider", "openmeteo");
clima.writeConfig("placeInfo", "São Paulo||-23.5475||-46.63611");
clima.writeConfig("placeDisplayName", "São Paulo");
clima.currentConfigGroup = ["Appearance"];
clima.writeConfig("showTemperatureInCompactMode", true);

// Centro: menu Iniciar + apps fixados
var centro = ilha("center", 56);
// Menu em grade no estilo Deepin (AppGrid); se faltar, o menu padrão do KDE
var menu = centro.addWidget("dev.xarbit.appgrid");
if (menu) {
    menu.currentConfigGroup = ["General"];
    menu.writeConfig("icon", "serraos");
    menu.writeConfig("backgroundOpacity", 60);
    menu.writeConfig("enableBlur", true);
    menu.writeConfig("gridColumns", 7);
    menu.writeConfig("gridRows", 4);
    menu.writeConfig("overrideRadius", true);
    menu.writeConfig("cornerRadius", 20);
} else {
    menu = centro.addWidget("org.kde.plasma.kickoff");
    menu.currentConfigGroup = ["General"];
    menu.writeConfig("icon", "serraos");
}
var tarefas = centro.addWidget("org.kde.plasma.icontasks");
tarefas.currentConfigGroup = ["General"];
tarefas.writeConfig("launchers", [
    "applications:org.kde.dolphin.desktop",
    "applications:firefox.desktop",
    "applications:org.kde.konsole.desktop",
    "applications:org.kde.haruna.desktop",
    "applications:org.kde.elisa.desktop",
    "applications:systemsettings.desktop"
]);

// Direita: bandeja do sistema + relógio
var direita = ilha("right", 44);
direita.addWidget("org.kde.plasma.systemtray");
var relogio = direita.addWidget("org.kde.plasma.digitalclock");
relogio.currentConfigGroup = ["Appearance"];
relogio.writeConfig("showDate", true);
relogio.writeConfig("dateFormat", "shortDate");
