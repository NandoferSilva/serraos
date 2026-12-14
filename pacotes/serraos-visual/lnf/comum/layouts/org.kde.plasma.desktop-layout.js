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
// Fornecedor BBC Weather (o Open-Meteo ainda não vem no Plasma 6.8 do Arch).
// Valores iguais aos que o próprio widget grava ao escolher São Paulo (14/12/2026, no PC).
clima.writeConfig("provider", "bbcukmet");
clima.writeConfig("placeInfo", "São Paulo, Brazil, BR|3448439");
clima.writeConfig("placeDisplayName", "São Paulo, Brazil, BR");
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
var bandeja = direita.addWidget("org.kde.plasma.systemtray");
// Itens que a bandeja não deve ligar sozinha: marcados como "já conhecidos" e fora da lista
// dos ligados (o miniapp de Contatos do Merkuro entra na bandeja por padrão)
var idBandeja = bandeja.readConfig("SystrayContainmentId");
var dentroBandeja = idBandeja ? desktopById(idBandeja) : null;
if (dentroBandeja) {
    dentroBandeja.currentConfigGroup = ["General"];
    dentroBandeja.writeConfig("knownItems", ["org.kde.merkuro.contact.applet"]);
}
var relogio = direita.addWidget("org.kde.plasma.digitalclock");
relogio.currentConfigGroup = ["Appearance"];
relogio.writeConfig("showDate", true);
relogio.writeConfig("dateFormat", "shortDate");

// Notificações no canto inferior direito da tela ("perto do ícone" posiciona pela ilha da
// bandeja e, com foto grande, a janela passava da borda). /etc/xdg/plasmanotifyrc é do
// plasma-workspace, então vai para a configuração do usuário.
var notif = ConfigFile("plasmanotifyrc", "Notifications");
notif.writeEntry("PopupPosition", "BottomRight");
