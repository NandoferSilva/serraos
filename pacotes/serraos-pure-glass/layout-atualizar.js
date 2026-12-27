// SerraOS — Pure Glass 0.6: passa o layout do Pure Glass 0.5 em uso para o da 0.6.
//  Topo: sem fundo, 40 px; clima à esquerda, hora no centro físico, bandeja existente (mesma
//  instância: itens ocultos, ícones de terceiros e atalhos preservados) e o traço de "mostrar
//  área de trabalho" no extremo direito.
//  Dock: a mesma, com o lançador da Central de Aplicativos como primeiro elemento.
// A ordem dos miniaplicativos vai em AppletOrder; o serraos-pure-glass reinicia o Plasma depois.
// Os valores __...__ são preenchidos pelo serraos-pure-glass (clima já configurado no usuário).

var topo = null, dock = null;
var todos = panels();
for (var i = 0; i < todos.length; i++) {
    if (todos[i].location === "top" && !topo) topo = todos[i];
    if (todos[i].location === "bottom" && !dock) dock = todos[i];
}
if (!topo || !dock) {
    throw new Error("layout do Pure Glass não encontrado (falta a barra do topo ou a Dock)");
}

// --- topo
var bandeja = null;
var ids = topo.widgetIds;
for (var j = 0; j < ids.length; j++) {
    var w = topo.widgetById(ids[j]);
    if (w.type === "org.kde.plasma.systemtray" && !bandeja) {
        bandeja = w;
    } else {
        w.remove();
    }
}
if (!bandeja) {
    bandeja = topo.addWidget("org.kde.plasma.systemtray");
}
topo.height = 40;
topo.floating = false;
topo.lengthMode = "fill";
topo.hiding = "none";
topo.opacity = "adaptive";

var clima = topo.addWidget("org.serraos.topo.clima");
clima.currentConfigGroup = ["General"];
clima.writeConfig("provedor", __PROVEDOR__);
clima.writeConfig("lugar", __LUGAR__);
clima.writeConfig("nomeLugar", __NOME__);
clima.writeConfig("fahrenheit", __FAHRENHEIT__);

// r7: hora entre dois espaçadores nativos (modo "ótimo" do Plasma centraliza o que fica entre eles)
var espaco1 = topo.addWidget("org.kde.plasma.panelspacer");
var hora = topo.addWidget("org.serraos.topo.relogio");
var espaco2 = topo.addWidget("org.kde.plasma.panelspacer");
var mostrar = topo.addWidget("org.serraos.topo.mostrar");

// bandeja: intervalo visual próximo de 15 px entre os símbolos (4 px × 3)
bandeja.currentConfigGroup = ["General"];
bandeja.writeConfig("iconSpacing", 3);

topo.currentConfigGroup = ["General"];
var ordemTopo = [clima.id, espaco1.id, hora.id, espaco2.id, bandeja.id, mostrar.id];
topo.writeConfig("AppletOrder", ordemTopo.join(";"));

// --- Dock
// 0.7.4: clicar num grupo traz a última janela usada; as miniaturas aparecem ao parar o ponteiro, ou com Enter.
// 0.7.3: o ponteiro na imagem de uma miniatura mostra só aquela janela; sem o ícone de som na Dock.
var dw = dock.widgetIds;
for (var n = 0; n < dw.length; n++) {
    var tarefasDock = dock.widgetById(dw[n]);
    if (tarefasDock.type === "org.kde.plasma.icontasks") {
        tarefasDock.currentConfigGroup = ["General"];
        tarefasDock.writeConfig("groupedTaskVisualization", 0);
        tarefasDock.writeConfig("showToolTips", true);
        tarefasDock.writeConfig("highlightWindows", true);
        tarefasDock.writeConfig("indicateAudioStreams", false);
    }
}
var lancador = dock.addWidget("org.serraos.lancador");
var ordem = [lancador.id];
var dids = dock.widgetIds;
for (var k = 0; k < dids.length; k++) {
    if (dids[k] !== lancador.id) ordem.push(dids[k]);
}
dock.currentConfigGroup = ["General"];
dock.writeConfig("AppletOrder", ordem.join(";"));

print("ORDEM " + topo.id + " " + ordemTopo.join(";") + " " + dock.id + " " + ordem.join(";"));
print("SerraOS Pure Glass 0.6: topo " + topo.id + " (clima " + clima.id + ", hora " + hora.id + ", bandeja " + bandeja.id + ", mostrar " + mostrar.id + "); Dock " + dock.id + " (" + ordem.join(",") + ")");
