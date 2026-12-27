// SerraOS — Pure Glass 0.6: topo livre e Dock flutuante, a partir do layout que estiver em uso.
// Rodado pelo "serraos-pure-glass ativar" (plasmashell evaluateScript). Só opções que o
// próprio Plasma oferece ao editar um painel. Os valores __...__ são preenchidos pelo script
// (o clima já configurado no usuário).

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

// Topo: sem fundo, 40 px; clima à esquerda, hora no centro físico (entre dois espaçadores
// flexíveis, que o Plasma dimensiona para isso), bandeja e o traço de "mostrar área de trabalho".
var topo = new Panel;
topo.location = "top";
topo.height = 40;
topo.floating = false;
topo.lengthMode = "fill";
topo.hiding = "none";
topo.opacity = "adaptive"; // sem fundo com a área de trabalho livre, sólido com janela maximizada

var clima = topo.addWidget("org.serraos.topo.clima");
clima.currentConfigGroup = ["General"];
clima.writeConfig("provedor", __PROVEDOR__);
clima.writeConfig("lugar", __LUGAR__);
clima.writeConfig("nomeLugar", __NOME__);
clima.writeConfig("fahrenheit", __FAHRENHEIT__);
topo.addWidget("org.kde.plasma.panelspacer");
topo.addWidget("org.serraos.topo.relogio");
topo.addWidget("org.kde.plasma.panelspacer");
var bandeja = topo.addWidget("org.kde.plasma.systemtray");
bandeja.currentConfigGroup = ["General"];
bandeja.writeConfig("iconSpacing", 3); // ~15 px entre os símbolos
topo.addWidget("org.serraos.topo.mostrar");

// Base: Dock flutuante, do tamanho do conteúdo: o lançador da Central de Aplicativos (o Plasma
// também o aciona pela tecla Super), os apps fixados e os em execução
var dock = new Panel;
dock.location = "bottom";
dock.alignment = "center";
dock.floating = true;
dock.lengthMode = "fit";
dock.height = 64;
dock.hiding = "none";
dock.addWidget("org.serraos.lancador");
var tarefas = dock.addWidget("org.kde.plasma.icontasks");
tarefas.currentConfigGroup = ["General"];
tarefas.writeConfig("launchers", fixados);
// clicar num grupo traz a última janela usada, e de novo passa à seguinte (0.7.4); parar o ponteiro mostra as
// miniaturas, e o Enter também; o ponteiro na imagem de uma miniatura mostra só aquela janela; sem o
// ícone de som sobre o aplicativo (0.7.3)
tarefas.writeConfig("groupedTaskVisualization", 0);
tarefas.writeConfig("showToolTips", true);
tarefas.writeConfig("highlightWindows", true);
tarefas.writeConfig("indicateAudioStreams", false);
