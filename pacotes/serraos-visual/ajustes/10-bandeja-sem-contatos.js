// SerraOS: o miniapp de Contatos do Merkuro entra sozinho na bandeja; aqui ele é desligado
// (continua disponível em "Configurar bandeja do sistema", se a pessoa quiser).
var alvo = "org.kde.merkuro.contact.applet";
var feitos = 0;
function lista(c, chave) {
    var v = c.readConfig(chave, "");
    if (!v) return [];
    return (typeof v === "string") ? v.split(",") : v;
}
panels().forEach(function (painel) {
    painel.widgets().filter(function (w) { return w.type === "org.kde.plasma.systemtray"; }).forEach(function (bandeja) {
        var c = desktopById(bandeja.readConfig("SystrayContainmentId"));
        if (!c) return;
        c.currentConfigGroup = ["General"];
        var ligados = lista(c, "extraItems").filter(function (x) { return x && x !== alvo; });
        var conhecidos = lista(c, "knownItems");
        if (conhecidos.indexOf(alvo) < 0) conhecidos.push(alvo);
        c.writeConfig("extraItems", ligados);
        c.writeConfig("knownItems", conhecidos);
        c.reloadConfig();
        feitos++;
    });
});
var tipos = [];
panels().forEach(function (p) { p.widgets().forEach(function (w) { tipos.push(w.type); }); });
// "esperar": o Plasma ainda não carregou os painéis; o ajustes-sessao tenta de novo
print((panels().length ? "ok" : "esperar") + " bandejas ajustadas: " + feitos + " (painéis: " + panels().length + "; " + tipos.join(" ") + ")");
