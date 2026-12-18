// SerraOS (17/12/2026): as ilhas do clima e da bandeja passam a ter a mesma altura da
// ilha central (56). Só mexe nas que ainda estão com a altura antiga (44): se a pessoa
// mudou alguma na mão, fica como está.
var feitos = 0;
panels().forEach(function (p) {
    if (p.location === "bottom" && p.height === 44) {
        p.height = 56;
        feitos++;
    }
});
print((panels().length ? "ok" : "esperar") + " ilhas ajustadas: " + feitos + " (alturas: " +
      panels().map(function (p) { return p.height; }).join(" ") + ")");
