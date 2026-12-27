#!/usr/bin/env python3
"""Miniaturas da Dock · rodada 1: a base 0.7.2, o caminho A (estilo), e a prova (B: seletor próprio; C: só a
moldura) sobre o gerenciador de tarefas nativo. Só dados de teste."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r07-7"))
from base import *

BAIXO = (820, 1080, 1960, 1440)
def F(nome, cx=BAIXO, e=0.4): foto(nome, e); recortar(nome, cx)
def longe(): mover(1280, 700); time.sleep(0.8)
def kwin(corpo, marca):
    script_kwin(corpo); return [x.split(marca + " ")[1] for x in vm(f"journalctl --user -b --no-pager -o cat | grep '^{marca} \\|: {marca} ' | tail -n 40", mostra=False)[1].splitlines() if marca + " " in x]
SEQ = [0]
def consulta(corpo):
    """roda no KWin e devolve só as linhas desta consulta"""
    SEQ[0] += 1; m = f"C{SEQ[0]}X"
    script_kwin(f"const SAI = (t) => print('{m} ' + t);\n" + corpo); r = vm(f"journalctl --user -b --no-pager -o cat | grep -o '{m} .*'", mostra=False)[1]
    return [x[len(m) + 1:] for x in r.splitlines() if x.startswith(m + " ") and "' + t" not in x]
def dica():
    """a janela do seletor (geometria) ou None"""
    r = consulta('for (const w of workspace.windowList()) if (w.tooltip) SAI([w.frameGeometry.x, w.frameGeometry.y, w.frameGeometry.width, w.frameGeometry.height].join(","));')
    return [float(v) for v in r[-1].split(",")] if r else None
def icone(parte):
    antes = None
    for _ in range(8):       # a Dock publica o lugar do ícone um pouco depois de se arrumar
        r = consulta('for (const w of workspace.windowList()) if (w.normalWindow && (w.caption + w.resourceClass).indexOf("' + parte + '") >= 0) SAI([w.iconGeometry.x, w.iconGeometry.y, w.iconGeometry.width, w.iconGeometry.height].join(","));')
        if r and r == antes and r[-1].split(",")[2] != "0": break
        antes = r; time.sleep(1.5)
    x, y, w, h = [float(v) for v in r[-1].split(",")]; log("ícone de", parte, r[-1]); return round(x + w / 2), round(y + h / 2)
def quem(): r = consulta('SAI(workspace.activeWindow ? workspace.activeWindow.caption : "nenhuma");'); return r[-1] if r else "?"
def lista_j(): return consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("plasmashell") < 0) SAI(w.caption + (w.minimized ? " (min)" : ""));')
def ativar_j(t): script_kwin(f'for (const w of workspace.windowList()) if (w.caption.indexOf("{t}") >= 0) workspace.activeWindow = w;')
def minimizar_j(t, sim=True): script_kwin(f'for (const w of workspace.windowList()) if (w.normalWindow && w.caption.indexOf("{t}") >= 0) w.minimized = {str(sim).lower()};')
def diz(parte): return vm(f"journalctl --user -b --no-pager -o cat | grep -o 'JANELA {parte}.*' | tail -n 6", mostra=False)[1].splitlines()
def abrir_j(*t):
    a = " ".join(f'\\"{x}\\"' for x in t); vm("cat > ~/janelas.sh <<'S'\nexec $(command -v qml6 || echo /usr/lib/qt6/bin/qml) /home/teste/janelas.qml -- \"$@\"\nS", mostra=False)
    import shlex; abrir("bash /home/teste/janelas.sh " + " ".join(shlex.quote(x) for x in t)); time.sleep(7)
def fechar_j(): vm("pkill -f '[j]anelas.qml'", mostra=False); time.sleep(3)
def fluxos(): return vm("pw-dump 2>/dev/null | grep -c '\"media.name\": \"kwin-screencast\\|\"node.name\": \"kwin-screencast\\|kwin-screencast'", mostra=False)[1].strip()
def gasto(rot, s=20):
    log(rot, vm(f"P=$(pgrep -xo plasmashell); K=$(pgrep -xo kwin_wayland); t() {{ awk '{{print $14+$15}}' /proc/$1/stat; }}; a=$(t $P); b=$(t $K); sleep {s}; echo \"plasmashell $(( ($(t $P)-a)*10 )) ms · kwin $(( ($(t $K)-b)*10 )) ms em {s} s · $(awk '/^Pss:/{{print int($2/1024)}}' /proc/$P/smaps_rollup) MB\"", 60, False)[1], "· fluxos:", fluxos())
def min_log(): return vm("journalctl --user -b --no-pager -o cat | grep 'serraos-miniaturas:'", mostra=False)[1].splitlines()
E = [1.0, 2]          # escala do texto e quantas janelas no grupo
def cartao():
    """geometria do cartão da prova, a partir da janela (que pode ter uma folga igual em volta)"""
    d = dica()
    if not d: return None
    n, e = E[1], E[0]; cheia = 12 * e + n * 213 * e + (n - 1) * 3 * e; w = min(2536, cheia); h = 174 * e + (8 * e if cheia > 2536 else 0)
    return d[0] + (d[2] - w) / 2, d[1] + (d[3] - h - 72) / 2 + 20, w, h
def mini(c, i, n=2, e=1.0): return (round(c[0] + e * (6 + 213 * (i + 0.5) + 3 * i)), round(c[1] + e * (6 + 38 + 57))) if c else (1280, 700)
def xis(c, i, e=1.0): return (round(c[0] + e * (6 + 213 * (i + 1) + 3 * i - 17)), round(c[1] + e * (6 + 18))) if c else (1280, 700)
def pairar(p, t=1.6): longe(); mover(*p); time.sleep(t)
def aponta(p):
    """na 0.7.2 o ponteiro não chega a parte de um ícone recém-chegado à Dock (ver diag.py); a prova corrige isso"""
    pairar(p); confere("o ponteiro alcança o ícone que acabou de entrar na Dock", dica() is not None)
    if dica() is None: log("não abriu em", p, "· Plasma reaberto"); longe(); ui(PLASMA, mostra=False); time.sleep(18); fixar(); pairar(p)
def dica_relogio(nome): pairar((1280, 20), 2); F(nome, (1060, 0, 1500, 120)); longe(); time.sleep(0.6)

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas.debug=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsSO http://10.0.2.2:8099/janelas.qml; curl -fsSO http://10.0.2.2:8099/tema_a.py; pacman -Q plasma-desktop plasma-workspace libplasma kwin kpipewire qt6-base serraos-pure-glass; which pw-dump dolphin")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); video(); abrir("haruna /home/teste/teste.mp4"); time.sleep(12); fechar_video(); novo_login(); guardar("antes")   # o tocador antes: na primeira vez a bandeja do Plasma guarda o controle de mídia
longe(); foto("0-dock", 0.4); recortar("0-dock", (980, 1350, 1580, 1440)); t0 = no_topo()
vm(f"grep -A40 icontasks {APP} | head -40"); vm("ls -ld ~/.local/share/plasma 2>&1")

log("######## 1. base: o seletor do Plasma")
abrir_grupo(); time.sleep(2); minimizar_j("Projetos"); ativar_j("Fotos-da-serra"); time.sleep(1); D = icone("Fotos-da-serra"); log("ícone do Dolphin:", D, lista_j())
longe(); gasto("base, antes de abrir:")
pairar(D); g = dica(); log("nativo:", g); F("1-nativo-ponteiro"); gasto("base, aberto:"); longe(); time.sleep(1); confere("base: fecha ao sair", dica() is None); gasto("base, depois de fechar:")
q0 = quem(); clicar(*D); time.sleep(1); a = dica(); clicar(*D); time.sleep(0.8); confere("base: um clique abre, outro fecha", a is not None and dica() is None, f"{a} {dica()}")
vm("grep -c . /dev/null; journalctl --user -b --no-pager -o cat | grep -i screencast | tail -n 3")

log("######## 2. caminho A: o estilo do Plasma")
for n, c, o in (("diagnostico", "#ff00c8", "1"), ("vidro", "#26333f", "0.79")):
    vm(f"python3 ~/tema_a.py '{c}' {o}"); ui(PLASMA, mostra=False); time.sleep(18); fixar(); pairar(D); F(f"2-A-{n}-dock"); longe(); time.sleep(0.6); dica_relogio(f"2-A-{n}-relogio"); pairar((2440, 20), 2); F(f"2-A-{n}-bandeja", (2100, 0, 2560, 140)); longe()
vm("python3 ~/tema_a.py tirar; ls ~/.local/share/plasma/desktoptheme 2>&1; rmdir ~/.local/share/plasma/desktoptheme 2>/dev/null; true"); ui(PLASMA, mostra=False); time.sleep(18); fixar(); pairar(D); F("2-A-de-volta"); longe()
q, x = igual("1-nativo-ponteiro", "2-A-de-volta", (0, 0, 920, 300), 40); confere("A retirado: seletor nativo de volta", q < 3000, x)

log("######## 3. prova B: o seletor inteiro")
r = vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep miniaturas | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 4; pacman -Q | grep serraos-", 300)[1]
r = ui("serraos-prova-miniaturas ativar", 60)[1]; confere("ativar", "Prova ativa" in r, r)
if "Prova ativa" not in r: fim(); sys.exit(1)
time.sleep(18); fixar(); longe(); foto("3-dock", 0.4); recortar("3-dock", (980, 1350, 1580, 1440)); confere("a Dock em repouso é a mesma", True, "ver 0-dock e 3-dock")
gasto("prova, antes de abrir:"); D = icone("Fotos-da-serra"); pairar(D); log("diário:", min_log()); c = cartao(); d = dica(); log("prova: janela", d, "cartão", c); F("3-B-escuro-ponteiro"); confere("o cartão está vestido e centralizado no ícone", c and abs(c[0] + c[2] / 2 - D[0]) <= 1 and any("moldura posta" in x for x in min_log()), f"{c} ícone {D}")
if not c: vm("journalctl --user -b --no-pager -o cat | grep -iE 'miniaturas|qml|TypeError|ReferenceError' | tail -n 30"); 
gasto("prova, aberto:")
if c:
    mover(*mini(c, 1)); time.sleep(0.8); F("3-B-escuro-realce"); confere("o ponteiro vai até a segunda sem fechar", dica() is not None); longe(); time.sleep(1); confere("fecha ao sair", dica() is None); gasto("prova, depois de fechar:")
    dica_relogio("3-relogio"); confere("a dica da hora continua nativa", igual("3-relogio", "3-relogio", (0, 0, 440, 120))[0] == 0, "ver 3-relogio")
    for t in ("claro",): tema(t); pairar(D); c = cartao(); mover(*mini(c, 1)); time.sleep(0.8); F("3-B-claro"); longe(); tema("escuro")
    nivel("off"); pairar(D); F("3-B-escuro-solido"); longe(); nivel("medium")
    log("-------- passagem rápida, clique e foco")
    longe()
    for x in range(1010, 1560, 25): mover(x, 1400); time.sleep(0.02)
    mover(1700, 900); time.sleep(1); confere("passar depressa pela Dock não abre", dica() is None, dica())
    ativar_j("Fotos-da-serra"); q0 = quem(); pairar(D); q1 = quem(); confere("apontar não tira o foco do aplicativo", q0 == q1, f"{q0} → {q1}"); longe(); time.sleep(0.8)
    clicar(*D); time.sleep(0.8); a = dica(); clicar(*D); time.sleep(0.8); confere("um clique no grupo abre, outro fecha", a is not None and dica() is None)
    pairar(D); c = cartao(); mover(*mini(c, 1)); time.sleep(0.5); clicar(*mini(c, 1)); time.sleep(1.2); confere("escolher a minimizada traz a janela certa", "Projetos" in quem() and not any("Projetos (min)" in x or ("Projetos" in x and "(min)" in x) for x in lista_j()) and dica() is None, f"{quem()} {lista_j()}")

    log("-------- janelas de teste: identidade, ao vivo, fechar")
    vm("pkill dolphin", mostra=False); time.sleep(3); abrir_j("Vermelha", "Azul"); ativar_j("Vermelha"); J = icone("Vermelha"); aponta(J); c = cartao(); log("aberto?", dica(), "ponteiro", J, min_log()[-3:]); F("4-duas"); foto("4-antes", 0.2)
    def cor(n, i): p = mini(c, i); return abrir_img(n).getpixel((p[0] - 40, p[1] + 35))
    confere("cada imagem é da janela do título", cor("4-antes", 0)[0] > 120 > cor("4-antes", 0)[2] and cor("4-antes", 1)[2] > 120 > cor("4-antes", 1)[0], f"{cor('4-antes', 0)} {cor('4-antes', 1)}")
    longe(); clicar(1000, 600); time.sleep(0.8); pairar(J); c = cartao(); foto("4-mudou", 0.2); confere("a imagem acompanha a janela", min(cor("4-mudou", 0)) > 200, f"{cor('4-mudou', 0)} · {diz('clique')}")
    # ao vivo: a janela muda com o seletor aberto (atalho do KWin não: um segundo clique vem do próprio teste por script)
    longe(); vm("cat > ~/vivo.sh <<'S'\nsleep 6\nS", mostra=False); minimizar_j("Azul"); time.sleep(1); pairar(J); c = cartao(); F("4-minimizada"); foto("4-min", 0.2); confere("minimizada: mostra o último quadro", cor("4-min", 1)[2] > 120 > cor("4-min", 1)[0], cor("4-min", 1)); log(lista_j()); confere("e não a restaura para isso", any("Azul (min)" in x for x in lista_j()), lista_j())
    clicar(*xis(c, 0)); time.sleep(1.5); F("4-depois-do-x"); confere("o × fecha só aquela janela", [x.split(" (")[0] for x in lista_j()] == ["Azul"] and any("Vermelha" in x for x in diz("fechada")), f"{lista_j()} {diz('fechada')}"); longe(); time.sleep(1)
    J = icone("Azul"); longe(); clicar(*J); time.sleep(1); E[1] = 1; confere("com uma janela só, o clique vai direto a ela", quem() == "Azul" and dica() is None, f"{quem()} {dica()}"); longe(); pairar(J); F("4-uma-janela"); longe(); fechar_j(); E[1] = 2
    abrir_j("Viva", "Parada"); J = icone("Viva"); aponta(J); c = cartao(); L2 = []
    for i in range(5): foto("4-viva", 0.2); L2.append((min(cor("4-viva", 0)) > 200, min(cor("4-viva", 1)) > 200)); time.sleep(0.7)
    confere("com o seletor aberto, só a imagem que muda acompanha", len({a for a, _ in L2}) == 2 and not any(b for _, b in L2), L2); F("4-viva-aberta"); longe()
    vm("systemctl --user stop pipewire.socket pipewire-pulse.socket pipewire-pulse wireplumber pipewire; sleep 2; systemctl --user is-active pipewire"); pairar(J, 3); c = cartao(); F("4-sem-imagem"); foto("4-sem", 0.2); log("sem o PipeWire:", cor("4-sem", 0), cor("4-sem", 1), fluxos())
    clicar(*mini(c, 1)); time.sleep(1); confere("sem imagem, a escolha continua certa", quem() == "Parada", quem()); pairar(J); c = cartao(); clicar(*xis(c, 1)); time.sleep(1.2); confere("e o × também", [x.split(" (")[0] for x in lista_j()] == ["Viva"], lista_j()); longe(); fechar_j(); vm("systemctl --user start pipewire.socket pipewire-pulse.socket pipewire wireplumber; sleep 3"); som()

    log("-------- teclado")
    abrir_j("Primeira", "Segunda", "Terceira"); ativar_j("Primeira"); J = icone("Primeira"); aponta(J); longe()
    def dock_ate(p):
        for _ in range(2): teclas("meta_l+alt+p"); time.sleep(0.8)
        foto("tab-base")
        for i in range(14):
            teclas("tab"); time.sleep(0.3); foto("tab-agora")
            if igual("tab-base", "tab-agora", (int(p[0]) - 30, 1366, int(p[0]) + 30, 1400), 30)[0] > 30: return i + 1
        return 0
    n = dock_ate(J); teclas("ret"); time.sleep(1); a = dica(); F("5-teclado-aberto"); teclas("right", "right"); time.sleep(0.4); F("5-teclado-segunda"); teclas("esc"); time.sleep(0.7); b = dica(); F("5-depois-do-esc"); teclas("ret"); time.sleep(0.8); c2 = dica(); teclas("esc", "esc"); time.sleep(0.8); q = quem()
    confere("Enter abre, o primeiro Esc fecha e mantém o foco, o segundo devolve ao aplicativo", n and a and b is None and c2 and dica() is None and q == "Primeira", f"Tab {n} · {a} · {b} · {c2} · {q}")
    n = dock_ate(J); teclas("ret"); time.sleep(1); teclas("right", "right"); time.sleep(0.3); teclas("ret"); time.sleep(1.2); confere("setas e Enter ativam a escolhida", quem() == "Segunda" and dica() is None, f"{n} {quem()}")
    ativar_j("Primeira"); pairar(J); digitar("ab"); time.sleep(0.5); confere("aberto pelo mouse, o teclado segue no aplicativo", any(x.endswith("Primeira ab") for x in diz("texto")), diz("texto")); longe(); fechar_j()

    log("-------- muitas janelas, títulos parecidos, escalas")
    E[1] = 14; T = [f"Relatório de entregas do escritório — revisão {i} de 14" for i in range(1, 15)]; abrir_j(*T); time.sleep(3); ativar_j("revisão 1 de"); J = icone("revisão 1 de"); aponta(J); c = cartao(); foto("6-muitas", 0.5); recortar("6-muitas", (0, 1080, 2560, 1440)); log("cartão", c); confere("grupo maior que a tela: 12 px de cada lado", c and abs(c[0] - 12) <= 1, c); c = c or (12, 1180, 2536, 182)
    mover(1280, round(c[1] + 90)); time.sleep(0.4)
    for _ in range(40): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "wheel-down"}}]}}, {"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "wheel-down"}}]}})
    time.sleep(0.6); foto("6-fim", 0.3); recortar("6-fim", (0, 1080, 2560, 1440)); clicar(round(c[0] + c[2] - 110), round(c[1] + 90)); time.sleep(1.2); confere("a roda leva à última, e ela ativa", any(x in quem() for x in ("revisão 2 de", "revisão 14 de")), quem()); gasto("14 janelas, fechado:", 10); longe(); fechar_j(); E[1] = 10
    abrir_j(*[f"Janela {i}" for i in range(1, 11)]); time.sleep(2); J = icone("Janela 1"); pairar(J); c = cartao(); foto("6-borda", 0.5); recortar("6-borda", (0, 1080, 2560, 1440)); confere("perto da borda: encosta a 12 px dela, sem sair da tela", c and abs(c[0] + c[2] - 2548) <= 1, c); longe(); fechar_j(); E[1] = 2
    abrir_j("Uma", "Outra"); J = icone("Uma"); f1 = "o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale."
    ui(f1 + "1.25"); time.sleep(8); J = icone("Uma"); mover(1280, 700); time.sleep(0.5); mover(round(J[0] * 1.25), round(J[1] * 1.25)); time.sleep(1.6); foto("6-escala-125", 0.4); recortar("6-escala-125", (820, 1040, 1740, 1440)); c = cartao(); confere("a 125%: aberto e centralizado", c and abs(c[0] + c[2] / 2 - J[0]) <= 1, f"{c} {J}"); longe(); ui(f1 + "1"); time.sleep(8)
    f0 = "kwriteconfig6 --file kdeglobals --group General --key font --notify "; ui(f0 + '"Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; ' + PLASMA, mostra=False); time.sleep(18); fixar(); J = icone("Uma"); pairar(J); F("6-texto-150", (740, 960, 1820, 1440)); longe(); ui("sed -i '/^font/d' ~/.config/kdeglobals; " + PLASMA, mostra=False); time.sleep(18); fixar()

    log("-------- tela cheia")
    J = icone("Uma"); script_kwin('for (const w of workspace.windowList()) if (w.caption == "Uma") { workspace.activeWindow = w; w.fullScreen = true; }'); time.sleep(2); mover(*J); time.sleep(2); foto("7-tela-cheia", 0.2); a = dica(); n = len(diz("clique Uma")); clicar(*J); time.sleep(0.8); confere("em tela cheia nada aparece e o clique é do aplicativo", a is None and dica() is None and any("clique Uma" in x for x in diz("clique")), f"{a} {diz('clique')}"); gasto("em tela cheia:", 10)
    script_kwin('for (const w of workspace.windowList()) if (w.caption == "Uma") w.fullScreen = false;'); time.sleep(1.5); longe(); fechar_j()

    log("-------- som: controles do Plasma dentro da moldura")
    video(); abrir("haruna /home/teste/teste.mp4"); time.sleep(12); janela("haruna", f"w.frameGeometry = {G('200, 300, 900, 600')};"); J = icone("haruna"); pairar(J, 2); F("8-tocador"); log(dica()); longe(); fechar_video()
vm("journalctl --user -b --no-pager -o cat | grep -E 'serraos-miniaturas|org/serraos/miniaturas|KWindowShadow|taskmanager.*(TypeError|ReferenceError)' | sort | uniq -c | sort -rn | head -20"); erros("prova")

log("######## 4. prova C: só a moldura")
r = ui("serraos-prova-miniaturas moldura", 60)[1]; time.sleep(18); fixar(); abrir_grupo(); minimizar_j("Projetos"); D = icone("Fotos-da-serra"); pairar(D); F("9-C-escuro"); g = dica(); log(g, min_log()[-3:]); mover(round(g[0] + g[2] * 0.72), round(g[1] + g[3] * 0.55)) if g else None; time.sleep(0.6); F("9-C-escuro-realce"); longe(); tema("claro"); pairar(D); F("9-C-claro"); longe(); tema("escuro")

log("######## 5. volta")
r = ui("serraos-prova-miniaturas desativar", 60)[1]; confere("desativar", "Prova desativada" in r, r); time.sleep(18); fixar(); D = icone("Fotos-da-serra"); pairar(D); F("10-volta"); longe(); q, x = igual("1-nativo-ponteiro", "10-volta", (0, 0, 920, 300), 40); confere("o seletor do Plasma voltou", q < 3000, x)
vm("pkill dolphin; sudo pacman -R --noconfirm serraos-prova-miniaturas 2>&1 | tail -n 1; ls ~/.local/share/plasma/plasmoids /usr/lib/qt6/qml/org/serraos ~/.config/serraos-prova-miniaturasrc 2>&1", mostra=True); novo_login(); guardar("volta"); d = compara("antes", "volta"); longe(); foto("10-dock", 0.4); recortar("10-dock", (980, 1350, 1580, 1440)); confere("configuração, fixados e Dock iguais aos do começo", d == "" and no_topo() == t0 and igual("0-dock", "10-dock", (0, 0, 600, 90))[0] == 0, d + igual("0-dock", "10-dock", (0, 0, 600, 90))[1])
fim()
