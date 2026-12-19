// SerraOS — Pure Glass 0.4 (protótipo): barra fina no topo e dock flutuante embaixo.
// Rodado pelo "serraos-pure-glass ativar" (plasmashell evaluateScript). Só opções que o
// próprio Plasma oferece ao editar um painel.

// Apps fixados: os mesmos que já estavam no gerenciador de tarefas
var fixados = [];
var antigos = panels();
for (var i = 0; i < antigos.length; i++) {
    var ids = antigos[i].widgetIds;
    for (var j = 0; j < ids.length; j++) {
        var w = antigos[i].widgetById(ids[j]);
        if (w.type === "org.kde.plasma.icontasks" || w.type === "org.kde.plasma.taskmanager") {
            w.currentConfigGroup = ["General"];
            var l = w.readConfig("launchers", []);
            if (fixados.length === 0 && l && l.length > 0) fixados = l;
        }
    }
}
if (fixados.length === 0) {
    fixados = [
        "applications:org.kde.dolphin.desktop",
        "applications:firefox.desktop",
        "applications:org.kde.konsole.desktop",
        "applications:systemsettings.desktop"
    ];
}
for (var k = 0; k < antigos.length; k++) antigos[k].remove();

// Topo: símbolo da Serra (abre a Central de Aplicativos), relógio no centro, bandeja à direita.
// Dois espaçadores flexíveis: o Plasma calcula o tamanho deles para o relógio ficar no
// centro do painel, qualquer que seja a largura da bandeja.
var topo = new Panel;
topo.location = "top";
topo.height = 36;
topo.floating = false;
topo.lengthMode = "fill";
topo.hiding = "none";
topo.opacity = "adaptive"; // transparente com a área de trabalho livre, sólida com janela maximizada

var serra = topo.addWidget("org.kde.plasma.icon");
serra.currentConfigGroup = ["General"];
serra.writeConfig("url", "file:///usr/share/applications/org.serraos.central.desktop");

topo.addWidget("org.kde.plasma.panelspacer");
var relogio = topo.addWidget("org.kde.plasma.digitalclock");
relogio.currentConfigGroup = ["Appearance"];
relogio.writeConfig("showDate", true);
relogio.writeConfig("dateFormat", "shortDate");
topo.addWidget("org.kde.plasma.panelspacer");
topo.addWidget("org.kde.plasma.systemtray");

// Base: dock flutuante, do tamanho do conteúdo, só com apps fixados e em execução
var dock = new Panel;
dock.location = "bottom";
dock.alignment = "center";
dock.floating = true;
dock.lengthMode = "fit";
dock.height = 64;
dock.hiding = "none";
var tarefas = dock.addWidget("org.kde.plasma.icontasks");
tarefas.currentConfigGroup = ["General"];
tarefas.writeConfig("launchers", fixados);
