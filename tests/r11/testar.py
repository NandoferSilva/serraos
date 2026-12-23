#!/usr/bin/env python3
"""Ensaio curto da 0.6 r11 na VM: grupo na Dock, anel de teclado, Esc no seletor, símbolos novos,
mensagens da nuvem, troca de tema, mudança de largura, reversão e temas do usuário preservados."""
from comum import *

preparar()
SNI = r'''cat > ~/sni.py <<'P'
import json, subprocess, sys
def b(*a):
    r = subprocess.run(["busctl", "--user", "--json=short", *a], capture_output=True, text=True)
    return json.loads(r.stdout)["data"] if r.stdout.strip() else None
for x in b("get-property", "org.kde.StatusNotifierWatcher", "/StatusNotifierWatcher", "org.kde.StatusNotifierWatcher", "RegisteredStatusNotifierItems") or []:
    d, o = x.split("/", 1); o = "/" + o
    if b("get-property", d, o, "org.kde.StatusNotifierItem", "Id") != "OneDrive" and "nedrive" not in str(b("get-property", d, o, "org.kde.StatusNotifierItem", "IconName")): continue
    if len(sys.argv) > 1:
        m = b("get-property", d, o, "org.kde.StatusNotifierItem", "Menu")
        def acha(n):
            i, p, f = n
            if p.get("label", {}).get("data", "").replace("_", "") == sys.argv[1]: return i
            for c in f:
                r = acha(c["data"])
                if r is not None: return r
        n = acha(b("call", d, m, "com.canonical.dbusmenu", "GetLayout", "iias", "0", "--", "-1", "0")[1])
        subprocess.run(["busctl", "--user", "call", d, m, "com.canonical.dbusmenu", "Event", "isvu", str(n), "clicked", "i", "0", "0"])
        print("menu:", sys.argv[1], n)
    else:
        print(b("get-property", d, o, "org.kde.StatusNotifierItem", "IconName"), "|", b("get-property", d, o, "org.kde.StatusNotifierItem", "ToolTip")[2])
P
python3 ~/sni.py'''
vm(SNI)
PAINEL = "systemctl --user restart 'app-serraos\\x2donedrive\\x2dpainel@autostart.service'"


def plasma(js):
    return ui("dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:" + js + "'")


# os ícones de estado ficam sempre à vista (parte da base do teste, antes da prova)
plasma('for (var p of panels()) for (var i of p.widgetIds) { var w=p.widgetById(i); if (w.type=="org.kde.plasma.systemtray") { w.currentConfigGroup=["General"]; w.writeConfig("shownItems","org.kde.plasma.notifications,org.kde.plasma.clipboard"); } }')

# ------------------------------------------------------------------ Esc na base
GRUPO = 'for (var p of panels()) for (var i of p.widgetIds) { var w=p.widgetById(i); if (w.type=="org.kde.plasma.icontasks") { w.currentConfigGroup=["General"]; w.writeConfig("groupedTaskVisualization",%s); } }'
abrir_grupo()
abrir("konsole")
time.sleep(5)
plasma(GRUPO % 1)
time.sleep(1)


def seq_esc(rotulo, n):
    parado()
    foco_dock(n)
    foto(f"esc-{rotulo}-1-foco", 0.4)
    a = ativa("com o foco na Dock")
    teclas("ret")
    foto(f"esc-{rotulo}-2-aberto", 2)
    b = ativa("com o seletor aberto")
    teclas("esc")
    foto(f"esc-{rotulo}-3-esc", 1.5)
    c = ativa("depois do 1º Esc")
    return a, b, c


seq_esc("base", 0)
# saída nativa: voltar à Dock e apertar Enter de novo no mesmo item
foco_dock(0)
teclas("ret")
foto("esc-base-4-enter-fecha", 1.5)
ativa("base: Enter de novo")
teclas("esc")
plasma(GRUPO % 0)
plasma('for (var p of panels()) for (var i of p.widgetIds) { var w=p.widgetById(i); if (w.type=="org.kde.plasma.icontasks") { w.currentConfigGroup=["General"]; print(w.readConfig("groupedTaskVisualization")); } }')

time.sleep(3)
vm("grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc > /tmp/arranjo-antes.txt")

# ------------------------------------------------------------------ prova
prova("ativar")
time.sleep(14)
prova("tarefas", "indicadores")
time.sleep(6)
dicas = lambda s: int(s.rsplit("dicas:", 1)[1]) if "dicas:" in s else -1
janelas = lambda s: s.rsplit("janelas:", 1)[1].split("|")[0].strip() if "janelas:" in s else "?"
a, b, c = seq_esc("prova", 1)
confere("Enter abre o seletor", dicas(b) > dicas(a), f"{a} → {b}")
confere("Esc fecha o seletor, o foco fica na Dock e as janelas também", dicas(c) == dicas(a) and "plasmashell" in c and janelas(c) == janelas(a), c)
teclas("tab")
foto("esc-prova-4-tab-segue", 0.8)
teclas("esc")
foto("esc-prova-5-segundo-esc", 1.5)
d = ativa("depois do 2º Esc")
confere("2º Esc sai da Dock", "plasmashell" not in d, d)

# ------------------------------------------------------------------ grupo nos dois temas
DOCK_Y = 1400


def dock_xs(n=6):
    s = vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: dock' | tail -n 1", mostra=False)[1]
    w = float(s.split("região")[1].split()[2])
    x0 = 1280 - w / 2
    passo = (w - 76) / n
    return [x0 + 68 + passo * (i + 0.5) for i in range(n)], w


def janela(filtro, acao):
    """age numa janela por um script do KWin (só no teste)"""
    ui("f=$(mktemp); cat > $f.js <<'J'\nfor (const w of workspace.windowList()) { if (w.normalWindow && (w.caption + w.resourceClass).indexOf(\"" + filtro + "\") >= 0) { " + acao + " } }\nJ\n"
       "n=$(busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript s $f.js | awk '{print $2}'); busctl --user call org.kde.KWin /Scripting/Script$n org.kde.kwin.Script run >/dev/null", mostra=False)
    time.sleep(1.2)


CORES = {"escuro": ((0x82, 0xBA, 0xFF), (0xD4, 0xE3, 0xEE)), "claro": ((0x34, 0x3E, 0x16), (0x37, 0x3E, 0x45))}


def insignia(nome, t, x, quer):
    """lê a insígnia do grupo na foto: cápsula de destaque, disco neutro ou losango de aviso"""
    from PIL import Image
    im = Image.open(f"previa/r11-{nome}.png").convert("RGB")
    perto = lambda a, b: max(abs(i - j) for i, j in zip(a, b)) <= 8
    px = [im.getpixel((int(x) + d, y)) for y in range(1421, 1431) for d in range(-12, 18)]
    a, n = (sum(perto(p, c) for p in px) for c in CORES[t])
    o = sum(p[0] > 200 and 80 < p[1] < 140 and p[2] < 60 for p in px)
    v = "ativo" if a > 80 and n < 4 else "segundo plano" if n > 25 and a < 4 else "atenção" if o > 25 else "?"
    confere(f"insígnia em {nome}: {quer}", v == quer, f"destaque {a} · neutro {n} · aviso {o}")


ATIVAR, MINIMIZAR = "workspace.activeWindow = w;", "w.minimized = true;"
janela("Projetos", MINIMIZAR)
papel(MANTIQUEIRA)
xs, larg = dock_xs()
log("Dock:", larg, xs)
for t in ("escuro", "claro"):
    tema(t)
    janela("konsole", ATIVAR)
    parado()
    foto(f"grupo-{t}-segundo-plano", 1)
    insignia(f"grupo-{t}-segundo-plano", t, xs[0], "segundo plano")
    mover(xs[0], DOCK_Y); foto(f"grupo-{t}-segundo-plano-ponteiro", 0.3); parado(); time.sleep(1)
    janela("Fotos-da-serra", ATIVAR)
    foto(f"grupo-{t}-ativo", 1)
    insignia(f"grupo-{t}-ativo", t, xs[0], "ativo")
    mover(xs[0], DOCK_Y); foto(f"grupo-{t}-ativo-ponteiro", 0.3); parado(); time.sleep(1)
    foco_dock(1)
    foto(f"teclado-{t}-grupo", 0.5)
    teclas("tab"); foto(f"teclado-{t}-sem-janela", 0.5)
    teclas("tab"); foto(f"teclado-{t}-uma-janela", 0.5)
    teclas("esc"); time.sleep(1)
    # fundo trocado: claro no tema escuro, escuro no claro
    p = "branco" if t == "escuro" else "preto"
    papel(f"{W}/{p}.png")
    janela("Fotos-da-serra", ATIVAR); foto(f"grupo-{t}-ativo-{p}", 1)
    janela("konsole", ATIVAR); foto(f"grupo-{t}-segundo-plano-{p}", 1)
    papel(MANTIQUEIRA)
    # atenção numa janela do grupo, com outra ativa
    janela("Fotos-da-serra", "w.demandsAttention = true;")
    foto(f"grupo-{t}-atencao", 1)
    insignia(f"grupo-{t}-atencao", t, xs[0], "atenção")
    janela("Fotos-da-serra", ATIVAR)
    janela("konsole", ATIVAR)
    e = estilo()
    confere(f"tema {t}: estilo da Dock", e == [f"serraos-dock-{t}", f"org.serraos.{t}"], e)

# 12 trocas seguidas do jeito normal e 12 com o processo do KDE cortado no meio (só do ensaio)
for cortado in (False, True):
    certas, outras = 0, []
    for k in range(12):
        t = ("escuro", "claro")[k % 2]
        tema(t, 4, cortado)
        e = estilo()
        if e == [f"serraos-dock-{t}", f"org.serraos.{t}"]:
            certas += 1
        else:
            outras.append((t, e))
    log(f"trocas {'cortadas' if cortado else 'normais'}: {certas}/12 com o estilo certo", outras)
    if not cortado:
        confere("12 trocas de tema seguidas: o estilo acompanha todas", certas == 12)
    tema("claro"); tema("escuro")

# mudança de largura: um app fora dos favoritos entra e sai, com listras atrás da Dock
tema("escuro")
papel(f"{W}/listras.png")
janela("Fotos-da-serra", ATIVAR)
janela("Fotos-da-serra", "w.frameGeometry = Qt.rect(200, 200, 900, 600);")
janela("konsole", "w.frameGeometry = Qt.rect(1300, 200, 900, 600);")
foto("largura-1-antes", 1)
insignia("largura-1-antes", "escuro", xs[0], "ativo")
abrir("kinfocenter")
time.sleep(8)
janela("kinfocenter", "w.frameGeometry = Qt.rect(200, 200, 900, 600);")
janela("Fotos-da-serra", ATIVAR)
foto("largura-2-maior", 1.5)
xs2, larg2 = dock_xs(7)
confere("a Dock mudou de largura", larg2 > larg, f"{larg} → {larg2}")
insignia("largura-2-maior", "escuro", xs2[0], "ativo")
tema("claro")
foto("largura-3-maior-claro", 1.5)
insignia("largura-3-maior-claro", "claro", xs2[0], "ativo")
tema("escuro")
janela("kinfocenter", "w.closeWindow();")
time.sleep(3)
foto("largura-4-de-volta", 1.5)
insignia("largura-4-de-volta", "escuro", xs[0], "ativo")
# o grupo se desfaz e se refaz, com ele ativo e em 2º plano
for k in range(2):
    janela("Projetos", "w.closeWindow();")
    time.sleep(2)
    foto(f"grupo-desfeito-{k}", 1)
    abrir("dolphin --new-window /home/teste/Projetos")
    time.sleep(6)
    janela("Projetos", ATIVAR)
    foto(f"grupo-refeito-{k}-ativo", 1)
    insignia(f"grupo-refeito-{k}-ativo", "escuro", xs[0], "ativo")
    janela("konsole", ATIVAR)
    foto(f"grupo-refeito-{k}-segundo-plano", 1)
    insignia(f"grupo-refeito-{k}-segundo-plano", "escuro", xs[0], "segundo plano")
janela("Projetos", MINIMIZAR)
papel(MANTIQUEIRA)

# segunda miniatura (minimizada) ainda se escolhe
janela("konsole", ATIVAR)
mover(xs[0], 1250); time.sleep(0.5)
mover(xs[0], DOCK_Y); time.sleep(1.2)
for k in range(12):
    mover(xs[0] + 26 * k, DOCK_Y - 14 * k); time.sleep(0.04)
foto("miniatura-sobre", 1)
clicar(xs[0] + 300, DOCK_Y - 160)
time.sleep(1.5)
s = ativa("clique na 2ª miniatura")
confere("2ª miniatura (minimizada) selecionável", "Projetos" in s, s)
parado(); time.sleep(2)
# clique do ponteiro abre; Esc vai para o app ativo (o teclado não está na Dock)
janela("konsole", ATIVAR)
clicar(xs[0], DOCK_Y); foto("clique-1-aberto", 0.8)
teclas("esc"); foto("clique-2-esc", 1); ativa("clique e Esc")
clicar(xs[0], DOCK_Y); foto("clique-3-clique-fecha", 1); ativa("clique de novo")
parado(); time.sleep(2)

# ------------------------------------------------------------------ símbolos
ui("for c in Fotos Projetos; do :; done; echo texto-de-teste | wl-copy 2>/dev/null; true", mostra=False)
foto("topo-sem-audio", 1)
ui("pactl load-module module-null-sink sink_name=saida sink_properties=device.description=Saida; pactl set-default-sink saida")
time.sleep(3)
for v, nome in (("20%", "baixo"), ("90%", "alto")):
    ui(f"pactl set-sink-mute @DEFAULT_SINK@ 0; pactl set-sink-volume @DEFAULT_SINK@ {v}", mostra=False)
    foto(f"topo-volume-{nome}", 3.5)
ui("pactl set-sink-mute @DEFAULT_SINK@ 1", mostra=False)
foto("topo-mudo", 3.5)
# Não Perturbe (botão do meio no sino) continua com o desenho nativo
clicar(2277, 20, "middle"); parado(); foto("topo-nao-perturbe", 2.5)
clicar(2277, 20, "middle"); parado(); foto("topo-nao-perturbe-desligado", 2.5)
ui("notify-send 'Teste da r11' 'aviso simulado'")
foto("topo-sino-aviso", 12)
for t, p in (("escuro", "preto"), ("claro", "branco"), ("escuro", "mantiqueira")):
    tema(t)
    papel(MANTIQUEIRA if p == "mantiqueira" else f"{W}/{p}.png")
    foto(f"bandeja-{t}-{p}", 2.5)
vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: símbolo' | sort | uniq -c")

# ------------------------------------------------------------------ nuvem
CONTA = "~/.config/serraos-onedrive/pessoal"
vm(f"mkdir -p {CONTA} ~/.config/systemd/user/serraos-onedrive@.service.d && echo simulado > {CONTA}/refresh_token", mostra=False)
SRV = "serraos-onedrive@pessoal.service"
INI, FIM = "Starting a sync with Microsoft OneDrive", "Sync with Microsoft OneDrive is complete"


def servico(reinicia="no"):
    vm(f"cat > ~/.config/systemd/user/serraos-onedrive@.service.d/teste.conf <<'C'\n[Service]\nExecStart=\nExecStart=/bin/bash /home/teste/onedrive-simulado.sh\nSyslogIdentifier=onedrive\nRestart={reinicia}\nNice=0\nIOSchedulingClass=none\nC\nsystemctl --user daemon-reload", mostra=False)


def cliente(linhas, fim="sleep infinity"):
    corpo = "".join(f"echo {json.dumps(x)}; " for x in linhas)
    vm(f"cat > ~/onedrive-simulado.sh <<'C'\n{corpo}\n{fim}\nC\nsystemctl --user reset-failed {SRV}; systemctl --user restart {SRV}", mostra=False)


def nuvem(nome, icone, texto):
    time.sleep(8)
    s = vm("python3 ~/sni.py", mostra=False)[1]
    parado()
    foto(f"nuvem-{nome}", 0.5)
    confere(f"nuvem · {nome}", f"serra-onedrive-{icone} |" in s and s.strip().endswith(texto), s)


servico()
cliente([INI, FIM])
nuvem("em-dia", "synced", "Tudo em dia")
vm("python3 ~/sni.py 'Pausar tudo'")
nuvem("pausado-pelo-painel", "paused", "Pausado")
ui(PAINEL)
nuvem("pausado-depois-de-reabrir-o-painel", "paused", "Pausado")
vm("python3 ~/sni.py 'Retomar tudo'")
nuvem("retomado", "synced", "Tudo em dia")
vm(f"systemctl --user stop {SRV}")
nuvem("parado-por-fora", "unknown", "Serviço parado")
ui("serraos-onedrive-painel & sleep 3", mostra=False)
foto("nuvem-janela-parado", 3)
cliente([INI, FIM, INI])
nuvem("sincronizando", "syncing", "Sincronizando…")
cliente([INI, FIM, INI, "ERROR: Microsoft OneDrive API returned an error (simulado)"], "sleep 2; exit 1")
nuvem("falha-explicita", "error", "Precisa de atenção")
foto("nuvem-janela-falha", 1)
vm(f"systemctl --user stop {SRV}; systemctl --user reset-failed {SRV}; systemctl --user show {SRV} -p ActiveState,Result")
nuvem("falha-seguida-de-parada", "error", "Precisa de atenção")
servico("on-failure")
cliente(["Configuring Global Azure AD Endpoints"], "sleep 1; exit 1")
nuvem("caiu-e-tenta-voltar", "error", "Precisa de atenção")
servico()
cliente([INI, FIM])
nuvem("em-dia-de-novo", "synced", "Tudo em dia")
cliente([INI, FIM, "ERROR: simulado"])
nuvem("erro-com-servico-ativo", "error", "Precisa de atenção")
vm(f"systemctl --user stop {SRV}")
nuvem("erro-e-parada-normal", "error", "Precisa de atenção")
cliente([INI, FIM])
janela("nedrive", "w.closeWindow();")
time.sleep(4)

# ------------------------------------------------------------------ reversão
vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: Esc' | sort | uniq -c")
prova("desativar")
time.sleep(12)
e = estilo()
confere("desativar: estilo do sistema", e == ["breeze-dark", "org.serraos.escuro"], e)
foto("base-de-volta", 1)
s = vm("ls -A ~/.local/share/plasma/look-and-feel ~/.local/share/plasma/desktoptheme 2>&1; cat ~/.config/serraos-topo-livrerc 2>&1")[1]
confere("nenhum resto da prova", "serraos-dock" not in s and "org.serraos" not in s)
r = vm("grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc | diff /tmp/arranjo-antes.txt -")
confere("arranjo da base idêntico", r[1] == "", r[1])
foco_dock(0)
foto("base-de-volta-teclado", 0.5)
teclas("esc")

# cópia do usuário que já existia antes da prova: fica como está
D = "~/.local/share/plasma/look-and-feel"
SOMA = f"cd {D} && find . -type f | sort | xargs md5sum | md5sum"
vm(f"mkdir -p {D} && cp -r /usr/share/plasma/look-and-feel/org.serraos.claro {D}/ && echo '# meu ajuste' >> {D}/org.serraos.claro/contents/defaults")
antes = vm(SOMA)[1]
prova("ativar")
time.sleep(12)
prova("tarefas", "indicadores")
meio = vm(SOMA)[1]
e = estilo()
prova("desativar")
time.sleep(8)
depois = vm(SOMA)[1]
confere("tema do usuário preservado (ativar e desativar)", antes == meio == depois, f"{antes} {meio} {depois} {e}")
vm("journalctl --user -b --no-pager -o cat | grep -i -E 'org.serraos|serraos/topo|prova-06.*(error|erro)|TypeError|ReferenceError|Binding loop' | sort | uniq -c | sort -rn | head -40")
fim()
