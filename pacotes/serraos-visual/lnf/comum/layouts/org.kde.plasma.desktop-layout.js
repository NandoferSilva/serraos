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
// Fonte Open-Meteo do SerraOS (pacote serraos-clima): temperatura atual a cada 15 min.
// placeInfo no formato da fonte: "nome||latitude||longitude"
clima.writeConfig("provider", "serraos_openmeteo");
clima.writeConfig("placeInfo", "São Paulo, São Paulo, Brasil||-23.5475||-46.63611");
clima.writeConfig("placeDisplayName", "São Paulo, SP");
clima.writeConfig("updateInterval", 15);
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
    // abre esmaecendo com o desfoque já aplicado (a animação padrão "Escala" só aplica o desfoque no fim)
    menu.writeConfig("openAnimation", 1);
    // Ferramentas técnicas que vêm como dependência e só poluem o menu
    // (continuam instaladas e aparecem se pesquisadas pelo nome)
    menu.writeConfig("hiddenApps", [
        "assistant.desktop", "designer.desktop", "linguist.desktop", "qdbusviewer.desktop",
        "org.qt.assistant6.desktop", "org.qt.designer6.desktop", "org.qt.linguist6.desktop", "org.qt.qdbusviewer6.desktop",
        "qv4l2.desktop", "qvidcap.desktop", "lstopo.desktop", "mpv.desktop",
        "org.kde.drkonqi.coredump.gui.desktop", "org.kde.kmenuedit.desktop",
        "limine-snapper-restore.desktop"
    ].join(","));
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
// (itens da bandeja que o SerraOS desliga: /usr/share/serraos/ajustes, aplicados no 1º login)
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
