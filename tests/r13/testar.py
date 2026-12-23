#!/usr/bin/env python3
"""Ensaio curto da 0.6 r13 na VM: borda da Dock, bandeja em grafite, cápsula com e sem borda,
desfoque na mudança de largura, modo sólido e a volta da chave de estilo do plasmarc."""
from comum import *

preparar()


def plasma(js):
    return ui("dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:" + js + "'")


def janela(filtro, acao):
    """age numa janela por um script do KWin (só no teste)"""
    ui("f=$(mktemp); cat > $f.js <<'J'\nfor (const w of workspace.windowList()) { if (w.normalWindow && (w.caption + w.resourceClass).indexOf(\"" + filtro + "\") >= 0) { " + acao + " } }\nJ\n"
       "n=$(busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript s $f.js | awk '{print $2}'); busctl --user call org.kde.KWin /Scripting/Script$n org.kde.kwin.Script run >/dev/null", mostra=False)
    time.sleep(1.2)


ATIVAR = "workspace.activeWindow = w;"
PRC = "~/.config/plasmarc"


def chave():
    return vm(f"awk '/^\\[/{{g=$0}} g==\"[Theme]\" && /^name=/{{print; f=1}} END{{if(!f) print \"ausente\"}}' {PRC} 2>/dev/null || echo ausente", mostra=False)[1]


def soma():
    return vm(f"cat {PRC} 2>/dev/null | md5sum", mostra=False)[1]


SO_PLASMARC = os.path.exists("tests/r13/so-plasmarc")


def cenas():
    plasma('for (var p of panels()) for (var i of p.widgetIds) { var w=p.widgetById(i); if (w.type=="org.kde.plasma.systemtray") { w.currentConfigGroup=["General"]; w.writeConfig("shownItems","org.kde.plasma.notifications,org.kde.plasma.clipboard"); } }')
    vm("d=/usr/share/wallpapers/SerraOS-mantiqueira/contents; ls $d/images $d/images_dark; cp $(ls $d/images/*.jpg | head -1) papeis/dia.jpg; cp $(ls $d/images_dark/*.jpg | head -1) papeis/noite.jpg")
    DIA, NOITE, LISTRAS, BRANCO = (f"{W}/{x}" for x in ("dia.jpg", "noite.jpg", "listras.png", "branco.png"))
    abrir_grupo()
    abrir("konsole")
    time.sleep(6)
    for n, g in (("Fotos-da-serra", "200, 200, 900, 600"), ("Projetos", "260, 260, 900, 600"), ("konsole", "1300, 200, 900, 600")):
        janela(n, f"w.frameGeometry = Qt.rect({g});")
    vm("grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc > /tmp/arranjo-antes.txt")

    # ------------------------------------------------------------------ plasmarc: chave ausente
    vm(f"kwriteconfig6 --file $HOME/.config/plasmarc --group Theme --key name --delete; cat {PRC}")
    log("estilo antes:", estilo(), "chave:", chave())
    s0, e0 = soma(), estilo()
    prova("ativar")
    time.sleep(14)
    prova("tarefas", "indicadores")
    time.sleep(5)
    log("durante:", estilo(), "chave:", chave())

    # ------------------------------------------------------------------ Dock: acabamentos 2 e 3
    def larg():
        s = vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: dock' | tail -n 1", mostra=False)[1]
        return s


    parado()
    for t, natural in (("escuro", NOITE), ("claro", DIA)):
        tema(t)
        janela("konsole", ATIVAR)
        for nome, p in (("mantiqueira", natural), ("listras", LISTRAS)):
            papel(p)
            for a in (2, 3):
                prova("acabamento-dock", str(a))
                foto(f"dock-{t}-{nome}-ac{a}", 2.5)
        papel(natural)
        ui("serraos-aparencia --transparencia off", mostra=False)
        foto(f"dock-{t}-solida", 3)
        ui("serraos-aparencia --transparencia medium", mostra=False)
        foto(f"dock-{t}-nivel-de-volta", 3)
        log(larg())
        e = estilo()
        confere(f"tema {t}: estilo da Dock", e == [f"serraos-dock-{t}", f"org.serraos.{t}"], e)
        # Central aberta sobre a mesma cena (Super)
        teclas("meta_l")
        foto(f"central-{t}", 3)
        teclas("esc")
        time.sleep(1.5)

    # ------------------------------------------------------------------ largura e desfoque
    tema("escuro")
    papel(LISTRAS)
    foto("largura-1-antes", 1)
    abrir("kinfocenter")
    time.sleep(8)
    janela("kinfocenter", "w.frameGeometry = Qt.rect(200, 200, 900, 600);")
    foto("largura-2-maior", 1.5)
    tema("claro")
    foto("largura-3-maior-claro", 1.5)
    tema("escuro")
    janela("kinfocenter", "w.closeWindow();")
    time.sleep(3)
    foto("largura-4-de-volta", 1.5)

    # ------------------------------------------------------------------ cápsula: limpa e com borda
    for nome, p in (("mantiqueira", NOITE), ("branco", BRANCO), ("dia", DIA)):
        papel(p)
        janela("Fotos-da-serra", ATIVAR)
        for c in ("limpa", "borda"):
            prova("capsula", c)
            foto(f"capsula-{nome}-{c}", 1.5)
        mover(1128, 1400); foto(f"capsula-{nome}-borda-ponteiro", 0.4); parado(); time.sleep(1)
        prova("capsula", "limpa")
        janela("konsole", ATIVAR)
        foto(f"capsula-{nome}-uma-janela", 1)

    # ------------------------------------------------------------------ bandeja
    ui("pactl load-module module-null-sink sink_name=saida sink_properties=device.description=Saida; pactl set-default-sink saida; pactl set-sink-mute @DEFAULT_SINK@ 0; pactl set-sink-volume @DEFAULT_SINK@ 90%")
    time.sleep(3)
    for t, nome, p in (("claro", "dia", DIA), ("escuro", "noite", NOITE), ("escuro", "dia", DIA), ("claro", "noite", NOITE), ("claro", "branco", BRANCO)):
        tema(t)
        papel(p)
        foto(f"topo-{t}-{nome}", 3)
    tema("claro")
    papel(DIA)
    prova("reflexo", "nenhum"); foto("topo-claro-dia-clima-sem-reflexo", 2)
    prova("reflexo", "clima"); time.sleep(1)
    ui("pactl set-sink-volume @DEFAULT_SINK@ 20%", mostra=False); foto("topo-claro-dia-volume-baixo", 3.5)
    ui("pactl set-sink-mute @DEFAULT_SINK@ 1", mostra=False); foto("topo-claro-dia-mudo", 3.5)
    clicar(2277, 20, "middle"); parado(); foto("topo-claro-dia-nao-perturbe", 2.5)
    clicar(2277, 20, "middle"); parado(); time.sleep(2)
    vm("journalctl --user -b --no-pager -o cat | grep -E 'serraos-prova-06: (símbolo|bandeja)' | sort | uniq -c | cut -c1-200")

    # ------------------------------------------------------------------ volta: chave ausente
    tema("escuro")
    log("antes de voltar:", estilo(), "chave:", chave())
    prova("desativar")
    time.sleep(12)
    e = estilo()
    confere("volta com a chave ausente: arquivo idêntico e estilo do sistema", soma() == s0 and e == e0, f"{e} chave: {chave()}")
    foto("base-de-volta", 1)
    r = vm("grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc | diff /tmp/arranjo-antes.txt -")
    confere("arranjo da base idêntico", r[1] == "", r[1])
    s = vm("ls -A ~/.local/share/plasma/look-and-feel ~/.local/share/plasma/desktoptheme ~/.local/share/serraos-prova-06 2>&1; cat ~/.config/serraos-topo-livrerc 2>&1; grep -A2 Theme ~/.config/kdedefaults/plasmarc")[1]
    confere("nenhum resto da prova", "serraos-dock" not in s and "org.serraos" not in s and "plasmarc-anterior" not in s)
    tema("claro"); a = estilo(); tema("escuro"); b = estilo()
    confere("depois da volta, o tema continua trocando o estilo", a[0] == "default" and b[0] == "breeze-dark", f"{a} {b}")


if not SO_PLASMARC:
    cenas()


# ------------------------------------------------------------------ volta: chave já definida
def caso(nome, valor, durante=None, tema_final=None, quer=None, tema_inicial="escuro"):
    """só o estilo das tarefas (é ele que mexe no plasmarc)"""
    tema(tema_inicial, 5)
    if valor:
        vm(f"kwriteconfig6 --file $HOME/.config/plasmarc --group Theme --key name {valor}", mostra=False)
    time.sleep(1)
    s1, k1 = soma(), chave()
    prova("tarefas", "indicadores")
    time.sleep(3)
    k2 = chave()
    if durante:
        durante()
    if tema_final:
        tema(tema_final, 5)
    prova("tarefas", "blocos")
    time.sleep(3)
    k3 = chave()
    log(f"caso {nome}: {k1} → {k2} → {k3}; efetivo {estilo()}; arquivo {'idêntico' if soma() == s1 else 'diferente'}")
    confere(f"plasmarc · {nome}", k3 == quer and (durante or tema_final or soma() == s1), f"{k1} → {k3}")


caso("ausente, sem troca de tema (o caso do PC), no claro", None, quer="ausente", tema_inicial="claro")
caso("ausente, sem troca de tema, no escuro", None, quer="ausente")
caso("chave definida pelo usuário (breeze-light)", "breeze-light", quer="name=breeze-light")
caso("chave definida, com troca de tema no meio", "breeze-light", tema_final="claro", quer="name=breeze-light")
caso("chave definida com o padrão do tema (default no claro)", "default", quer="name=default", tema_inicial="claro")
caso("padrão definido e tema trocado no meio", "default", tema_final="escuro", quer="name=breeze-dark", tema_inicial="claro")
caso("ausente, e o usuário escolhe outro estilo no meio", None, durante=lambda: (ui("plasma-apply-desktoptheme breeze-light"), time.sleep(2)), quer="name=breeze-light")
tema("claro", 5)
caso("ausente, com troca de tema no meio", None, tema_final="claro", quer="ausente")
vm("journalctl --user -b --no-pager -o cat | grep -i -E 'org.serraos|serraos/topo|prova-06.*(error|erro)|TypeError|ReferenceError|Binding loop' | sort | uniq -c | sort -rn | head -30")
fim()
