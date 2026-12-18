// SerraOS — área de trabalho com três ilhas flutuantes na parte de baixo:
// clima (esquerda), dock com o menu Iniciar (centro), sistema e relógio (direita),
// todas com a mesma altura. Só opções que o próprio KDE oferece ao editar um painel.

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
// Fonte Open-Meteo do SerraOS (pacote serraos-clima). Atualiza a cada 30 min (mínimo do KDE).
// placeInfo no formato da fonte: "nome||latitude||longitude"
clima.writeConfig("provider", "serraos_openmeteo");
clima.writeConfig("placeInfo", "São Paulo, São Paulo, Brasil||-23.5475||-46.63611");
clima.writeConfig("placeDisplayName", "São Paulo, SP");
clima.currentConfigGroup = ["Appearance"];
clima.writeConfig("showTemperatureInCompactMode", true);

// Centro: menu Iniciar (Kickoff, o menu do KDE) + apps fixados
var centro = ilha("center", 44);
var menu = centro.addWidget("org.kde.plasma.kickoff");
menu.currentConfigGroup = ["General"];
menu.writeConfig("icon", "serraos");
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

// Notificações no canto inferior direito da tela ("perto do ícone" posiciona pela ilha da
// bandeja e, com foto grande, a janela passava da borda). /etc/xdg/plasmanotifyrc é do
// plasma-workspace, então vai para a configuração do usuário.
var notif = ConfigFile("plasmanotifyrc", "Notifications");
notif.writeEntry("PopupPosition", "BottomRight");
