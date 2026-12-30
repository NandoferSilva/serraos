#!/usr/bin/env python3
"""Maré na Dock, rodada 3: a candidata 0.7.13-1, atualizada sobre a 0.7.11-1 publicada, só na VM. PARTES escolhe os trechos."""
import os
AQD = os.path.dirname(os.path.abspath(__file__)); P3 = os.path.join(AQD, "..", "piloto-03", "prova.py"); FD = open(P3).read()
exec(compile(FD[:FD.index("\npreparar(com_prova=False)")], P3, "exec"))
for f_ in ("def dolphins(", "def ritmo(", "def acabar(", "def pct(", "def tarefa_("): i_ = FD.index(f_); j_ = FD.index("\ndef ", i_ + 5); exec(FD[i_:j_], globals())
AQ3 = os.path.join(AQD, "..", "piloto-03"); janelas_de = lambda c: consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("%s") >= 0) SAI(w.caption);' % c); DK = "org.kde.dolphin"
preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm("cd ~; curl -fsS http://10.0.2.2:8099/janelas.qml -o janelas.qml; curl -fsS http://10.0.2.2:8099/obreiro.py -o obreiro.py; mkdir -p ~/.local/share/plasma/plasmoids; for s in 3 4; do curl -fsS http://10.0.2.2:8099/sonda$s.tar | tar x -C ~/.local/share/plasma/plasmoids; done; sudo pacman -S --noconfirm --needed python-dbus python-gobject 2>&1 | tail -n 1")
novo_login(); som()
PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda3"); if (p.widgets("org.serraos.lancador").length) p.addWidget("org.serraos.sonda4"); });'); time.sleep(5); assentar()
N4 = [0]
def sonda4(v="ler", a="", espera=0.25):
    N4[0] += 1; n = N4[0]
    ui("dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:panels().forEach(function (p) { p.widgets(\"org.serraos.sonda4\").forEach(function (w) { w.currentConfigGroup = [\"General\"]; w.writeConfig(\"comando\", \"%d;%s;%s\"); }); });'" % (n, v, a), mostra=False)
    for _ in range(12):
        time.sleep(espera); r = vm(f"journalctl --user -b --no-pager -o cat | grep -a 'SONDA4 #{n} →' | tail -n 1", mostra=False)[1]
        if "→" in r: return r.split("→", 1)[1].strip()
    log("sonda da Dock sem resposta:", v); return "null"
def dock(app=DK): return next((t for t in js(sonda4()) or [] if t["app"].replace(".desktop", "") == app), None)
def quadros(s=8): return int(sonda4("quadros", s, 0.6 + s / 10) or -1)
def meio4(t): x, y, w, h = t["r"]; return round(x + w / 2), round(y + h / 2)
OB = "busctl --user call org.serra.Obreiro /teste org.serra.Obreiro "
def ob(m, *a): vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); " + OB + m + " " + " ".join(shlex.quote(str(x)) for x in a), mostra=False); time.sleep(0.4)
def obreiro(): vm("systemctl --user stop obreiro 2>/dev/null; systemd-run --user --collect -q --unit=obreiro python3 /home/teste/obreiro.py; sleep 1.5; systemctl --user is-active obreiro || journalctl --user -u obreiro --no-pager -o cat | tail -n 5")
def mareia(a): r = ui("serraos-pure-glass progresso " + a, 60)[1]; time.sleep(1.2); log(r.strip()); return r
def estado_(): return next((l for l in ui("serraos-pure-glass estado", mostra=False)[1].splitlines() if l.startswith("Progresso na Dock")), "sem a linha")
FAIXA = (960, 1350, 1600, 1440)
def D4(n, e=0.0, cx=FAIXA): foto(n, e); recortar(n, cx)
def fora(): mover(900, 500); time.sleep(0.5)
def pronta():
    """para as outras partes: a candidata já instalada, numa sessão nova"""
    r = candidata(); confere("0.7.11-1 → 0.7.13-1 pelo pacman, sem o pacote da prova", "serraos-pure-glass 0.7.13-1" in r and "prova" not in vm("pacman -Qq | grep serraos", mostra=False)[1], r[-300:]); novo_login(); som(); assentar(); fora()
    t = js(sonda4()); confere("na sessão nova, sem ligar nada: uma água por tarefa", bool(t) and all(k["mare"] and k["mare"]["serve"] for k in t) and estado_() == "Progresso na Dock: do SerraOS", f"{len(t or [])} {estado_()}")
def copiar_(): janela("copias", "w.minimized = false;"); time.sleep(0.6); copiar()
def tudo_fora(): janela("lento", "w.minimized = true;"); janela("copias", "w.minimized = true;")
def erros4(): return vm("journalctl --user -b --no-pager -o cat | grep -a -E 'serraos-mare|serraos/mare|prova.mare' | grep -v -a -E 'tarefas da Dock:|SONDA|COMMAND|pacman|systemd|loaded library|checking directory|looking at|Found metadata|keys' | sort | uniq -c | sort -rn | head -20", mostra=False)[1].strip()

def tarefa_teste(n, p, app=DK): ob("Nova ssu", n, app, p); time.sleep(1.2); fora(); return dock(app)
def atualiza_():
    """a atualização como no PC, a escolha da barra do Plasma no meio de uma tarefa, e a volta à 0.7.11-1"""
    obreiro(); fora(); D4("atu-0-base", 1); q0 = quadros(); guardar("u0"); t = tarefa_teste("a", 45); D4("atu-1-base-tarefa"); confere("na 0.7.11-1: a barra do Plasma", t["nativa"] == 1 and t["mare"] is None and t["valor"] == 45, t)
    r = candidata(); confere("0.7.11-1 → 0.7.13-1 pelo pacman, sem o pacote da prova", "serraos-pure-glass 0.7.13-1" in r and "prova" not in vm("pacman -Qq | grep serraos", mostra=False)[1], r[-300:]); t = dock(); confere("entre atualizar e entrar de novo: a barra do Plasma segue", t["nativa"] == 1 and t["valor"] == 45, t); ob("Fim su", "a", 0); limpar_()
    novo_login(); som(); assentar(); fora(); D4("atu-2-nova", 1); q1 = quadros(); t = js(sonda4()); n, x = igual("atu-0-base", "atu-2-nova", (0, 1340, 2560, 1440), 10); confere("sessão nova, sem progresso: a Dock é a mesma", n < 40, x); confere("sem ligar nada: uma água por tarefa, todas em repouso", bool(t) and all(k["mare"] and k["mare"]["serve"] and k["mare"]["estado"] == "nada" for k in t) and estado_() == "Progresso na Dock: do SerraOS", f"{len(t or [])} {estado_()}"); confere("em repouso, nenhum redesenho a mais", q1 <= q0 + 1, f"{q0} {q1}")
    guardar("u1"); d = prefs4("u0", "u1"); confere("a atualização não muda nenhuma preferência", d == "", d); r = vm("LC_ALL=C pacman -Qkk serraos-pure-glass plasma-desktop plasma-workspace 2>&1 | tail -n 3", mostra=False)[1]; confere("arquivos íntegros", r.count(" 0 altered files") == 3, r)
    obreiro(); t = tarefa_teste("b", 45); D4("atu-3-nova-tarefa"); confere("com tarefa: a água, e a barra verde não aparece", t["nativa"] == 0 and t["mare"]["estado"] == "cheia" and t["mare"]["nivel"] == 0.45, t)
    log("a ajuda:", ui("serraos-pure-glass", mostra=False)[1][-420:]); mareia("voltar"); ob("Vai su", "b", 52); fora(); t = dock(); D4("atu-4-do-plasma"); confere("escolher a do Plasma no meio da tarefa: ela aparece na hora, com o valor de agora", t["nativa"] == 1 and t["mare"] is None and t["valor"] == 52 and estado_() == "Progresso na Dock: do Plasma", f"{t} {estado_()}")
    mareia("ativar"); fora(); t = dock(); confere("e a água volta na hora, no mesmo valor", t["nativa"] == 0 and t["mare"] and t["mare"]["nivel"] == 0.52 and estado_() == "Progresso na Dock: do SerraOS", t); guardar("u2"); d = prefs4("u1", "u2"); confere("ir e voltar não deixa nada nas preferências", d == "", d)
    mareia("voltar"); ob("Fim su", "b", 0); limpar_(); novo_login(); som(); assentar(); obreiro(); t = tarefa_teste("c", 45); confere("a escolha pela do Plasma vale também depois de entrar de novo", t["nativa"] == 1 and t["mare"] is None, t); mareia("ativar"); ob("Fim su", "c", 0); limpar_()
    r = vm("sudo pacman -U --noconfirm http://10.0.2.2:8099/serraos-pure-glass-0.7.11-1-x86_64.pkg.tar.zst 2>&1 | tail -n 2; ls /usr/lib/qt6/qml/org/serraos | tr '\\n' ' '; pacman -Q serraos-pure-glass; LC_ALL=C pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1")[1]; novo_login(); som(); assentar(); fora(); D4("atu-5-volta", 1); n, x = igual("atu-0-base", "atu-5-volta", (0, 1340, 2560, 1440), 10); obreiro(); t = tarefa_teste("d", 45); D4("atu-6-volta-tarefa"); m, y = igual("atu-1-base-tarefa", "atu-6-volta-tarefa", FAIXA, 14)
    confere("volta à 0.7.11-1: a barra do Plasma, igual à do começo", "serraos-pure-glass 0.7.11-1" in r and " mare" not in r and " 0 altered files" in r and t["nativa"] == 1 and t["mare"] is None and n < 40 and m < 60, f"{r} {x} {y}"); ob("Fim su", "d", 0); limpar_(); guardar("u3"); d = prefs4("u0", "u3"); confere("e as preferências são as do começo", d == "", d)
def prefs4(a, b): return "\n".join(l for l in prefs(a, b).splitlines() if "sonda4" not in l)
def pausar(q="Pausar"): a = tarefa_(); b = botao(a, q) if a else None; b and clicar(*b); time.sleep(1.2); fora(); return b is not None
def copia_():
    """uma cópia de verdade pelo Dolphin, do começo ao fim, nos dois temas"""
    dolphins(); obreiro()
    for cor in ("claro", "escuro"):
        tema(cor); time.sleep(4); limpar_(); fora(); D4(f"cop-{cor}-0-antes", 0.5); ritmo(4); copiar_(); time.sleep(5); tudo_fora(); fora(); t = dock(); D4(f"cop-{cor}-1-comeco"); log(t); m = t["mare"]
        confere(f"{cor} · no começo: a água no lugar da barra verde", t["mostra"] and m["estado"] == "cheia" and t["nativa"] == 0 and m["situacao"] == "andando" and 0 < m["nivel"] < 0.35, t)
        for _ in range(60):
            t = dock()
            if t["valor"] >= 42: break
            time.sleep(0.5)
        S = []
        for k in range(6): foto(f"cop-{cor}-2-metade-{k}", 0.12); recortar(f"cop-{cor}-2-metade-{k}", FAIXA)
        t = dock(); confere(f"{cor} · na metade: o nível é o do Plasma", abs(t["mare"]["nivel"] * 100 - t["valor"]) <= 2 and t["valor"] >= 42, t); b = t["mare"]["r"]; r = t["r"]
        confere(f"{cor} · 60 × 52 na Dock de 64, com a faixa dos indicadores livre", b and abs(b[2] - 60) <= 1 and abs(b[3] - 52) <= 1 and b[1] >= r[1] + 2 and b[1] + b[3] <= r[1] + r[3] - 8, f"{b} {r}")
        ok = pausar(); time.sleep(1); t1 = dock(); D4(f"cop-{cor}-3-pausada", 0.1); D4(f"cop-{cor}-3-pausada-b", 2); q = quadros(6); t2 = dock(); n, x = igual(f"cop-{cor}-3-pausada", f"cop-{cor}-3-pausada-b", FAIXA, 6)
        confere(f"{cor} · pausada pelo aviso: tudo parado, sem reflexo", ok and t1["mare"]["situacao"] == "pausada" and t1["mare"]["onda"] == t2["mare"]["onda"] and t2["mare"]["brilho"] == 0 and n == 0, f"{t1['mare']} {x}"); confere(f"{cor} · e a Dock não se redesenha na pausa", q <= 1, q)
        pausar("Continuar"); time.sleep(2); t3 = dock(); confere(f"{cor} · retomada: volta a andar de onde parou", t3["mare"]["situacao"] == "andando" and t3["mare"]["onda"] != t2["mare"]["onda"] and t3["valor"] >= t2["valor"], t3["mare"])
        nao_perturbe(); fora(); t = dock(); D4(f"cop-{cor}-4-silencio"); a = (t["ve"], t["mare"]["estado"], t["mare"]["situacao"]); nao_perturbe(); fora(); t = dock(); D4(f"cop-{cor}-5-contagem"); confere(f"{cor} · a contagem segue a regra do Plasma: some com o Não perturbe e volta sem ele; a água continua", a == (False, "cheia", "andando") and t["ve"] and t["conta"] == 1, f"{a} {t['ve']} {t['conta']}")
        ritmo(20); Q = []; t0 = time.time()
        for _ in range(120):
            t = dock(); Q.append((round(time.time() - t0, 1), t["valor"], t["mare"]["estado"], t["mare"]["nivel"]))
            if not t["mostra"] and t["mare"]["estado"] == "nada": break
        fim_ = esperar_copia(); time.sleep(1); fora(); D4(f"cop-{cor}-6-depois", 0.5); q = quadros(5); log("fim:", Q[-6:]); confere(f"{cor} · no fim: some, a cópia chega inteira e a Dock descansa", fim_ and Q[-1][2] == "nada" and q <= 2, f"{Q[-3:]} {q}"); limpar_()
        n, x = igual(f"cop-{cor}-0-antes", f"cop-{cor}-6-depois", FAIXA, 14); log("Dock antes e depois:", x)
def duas_():
    """a soma é a do Plasma: a cópia do Dolphin e outra tarefa dele, de teste"""
    dolphins(); obreiro(); tema("escuro"); limpar_(); ob("Nova ssu", "a", DK, 60); time.sleep(1.5); fora(); t = dock(); confere("uma tarefa em 60%", t["valor"] == 60 and t["mare"]["nivel"] == 0.6, t)
    ob("Nova ssu", "b", DK, 20); time.sleep(1.2); t = dock(); D4("dua-1-media"); confere("entra outra em 20%: a média cai para 40%, e a água desce até lá", t["valor"] == 40 and t["mare"]["nivel"] == 0.4 and t["conta"] == 2, t)
    ob("Pausa sb", "a", "true"); time.sleep(1); t = dock(); o = t["mare"]["onda"]; time.sleep(0.6); u = dock(); confere("pausa de uma só: continua andando", u["mare"]["situacao"] == "andando" and u["mare"]["onda"] != o, u["mare"])
    ob("Pausa sb", "b", "true"); time.sleep(1.2); t = dock(); q = quadros(5); D4("dua-2-pausadas"); confere("as duas pausadas: repousa", t["mare"]["situacao"] == "pausada" and q <= 1, f"{t['mare']} {q}"); ob("Pausa sb", "b", "false"); time.sleep(0.8)
    ob("Fim su", "b", 1); time.sleep(1.2); t = dock(); confere("cancelar uma: fica o valor da outra, que está pausada", t["valor"] == 60 and t["mare"]["nivel"] == 0.6 and t["mare"]["situacao"] == "pausada", t)
    vm("true"); ob("Pausa sb", "a", "false"); time.sleep(0.6); r = []; ob("Fim su", "a", 1)
    for _ in range(3): r.append(dock()["mare"])
    confere("cancelar a última: some sem completar", all(m["nivel"] <= 0.6 for m in r) and r[-1]["estado"] == "nada", r); limpar_()
    copiar_(); time.sleep(4); ob("Nova ssu", "c", DK, 90); time.sleep(1); t = dock(); confere("com a cópia de verdade: duas contadas, e o nível é a média do Plasma", t["conta"] == 2 and abs(t["mare"]["nivel"] * 100 - t["valor"]) <= 2 and t["valor"] > 45, t); ob("Fim su", "c", 0); time.sleep(1.2); t = dock(); confere("a de teste termina: fica só a cópia", t["conta"] == 1 and t["mare"]["estado"] == "cheia" and t["valor"] < 60, t); acabar(); limpar_()
    # a via direta: programa que informa o progresso sem passar pelas tarefas do Plasma
    f = next((k["app"] for k in js(sonda4()) if "irefox" in k["app"]), None)
    if f:
        f = f.replace(".desktop", ""); ob("Direto sdb", f, 0.4, "true"); time.sleep(1.5); t = dock(f); D4("dua-3-direto"); confere("outro programa, pela via direta: a mesma água, sem inventar o estado", t["valor"] == 40 and t["mare"]["estado"] == "cheia" and t["nativa"] == 0 and t["mare"]["situacao"] == "?", t); time.sleep(4.5); q = quadros(6); confere("e repousa poucos segundos depois do último avanço", q <= 1, q); ob("Direto sdb", f, 0.41, "true"); q = quadros(3); confere("um avanço traz o movimento de volta", q > 5, q); ob("Direto sdb", f, 0, "false"); time.sleep(1); confere("e sai quando ele avisa", dock(f)["mare"]["estado"] == "nada")
def miniaturas_():
    """uma cópia de verdade com as miniaturas abertas, uma janela escolhida por elas, outra tarefa, pausas e cancelamento"""
    dolphins(); obreiro(); tema("escuro"); time.sleep(3); limpar_(); janela("lento", "w.minimized = false;"); ritmo(2); copiar_(); time.sleep(4); fora(); t = dock(); p = meio4(t); pairar(p, 1.6); c = card(2); u = dock(); foto("min-1-abertas", 0.1); recortar("min-1-abertas", (860, 1080, 1700, 1440)); confere("com a cópia andando, o ponteiro abre as duas miniaturas, e a água continua", c is not None and u["dica"] and u["mare"]["estado"] == "cheia" and u["mare"]["situacao"] == "andando" and u["nativa"] == 0, f"{c} {u}")
    a0 = quem(); k = 0 if a0.startswith("copias") else 1; clicar(*mini(c, k, 2)); time.sleep(1.2); a1 = quem(); u = dock(); confere("clicar numa miniatura traz a janela dela, e a água segue", a1 != a0 and any(x in a1 for x in ("lento", "copias")) and u["mare"]["estado"] == "cheia" and u["valor"] >= t["valor"], f"{a0} → {a1} {u['mare']}"); fora()
    ob("Nova ssu", "m", DK, 90); time.sleep(1.2); t = dock(); confere("entra outra tarefa: a média e a contagem do Plasma", t["conta"] == 2 and abs(t["mare"]["nivel"] * 100 - t["valor"]) <= 2 and t["valor"] > 44, t); ob("Pausa sb", "m", "true"); pairar(p, 1.6); a = dock()["mare"]["onda"]; time.sleep(0.8); u = dock(); confere("pausa de uma só, com as miniaturas abertas: continua", u["dica"] and u["mare"]["situacao"] == "andando" and u["mare"]["onda"] != a, u["mare"]); fora()
    real = lambda q: next((clicar(*meio_(b)) or True for x in avisos() if "opia" in x["titulo"] for b in x["botoes"] if b[0] == q), False)
    ok = real("Pausar"); time.sleep(1.5); fora(); u = dock(); q = quadros(6); confere("as duas pausadas, a de verdade pelo aviso: repousa", ok and u["mare"]["situacao"] == "pausada" and q <= 1, f"{u['mare']} {q}"); C = {}
    for m in ("ativar", "voltar", "ativar"):
        mareia(m); l = [quem()]
        for _ in range(3): clicar(*p); time.sleep(1.2); l.append(quem())
        C.setdefault(m, []).append(l); fora(); time.sleep(0.6)
    log("cliques no ícone com a tarefa pausada:", C); u = dock(); confere("clicar no ícone durante a pausa percorre as janelas como com a barra do Plasma, e não retoma nada", len(set(C["ativar"][0][1:])) == 2 and len(set(C["voltar"][0][1:])) == 2 and u["mare"]["situacao"] == "pausada", f"{C} {u['mare']}")
    ok = real("Continuar"); time.sleep(1.5); u = dock(); confere("retomar a de verdade: volta a andar", ok and u["mare"]["situacao"] == "andando", u["mare"]); nao_perturbe(); fora(); u = dock(); a = (u["ve"], u["mare"]["estado"]); nao_perturbe(); fora(); u = dock(); confere("Não perturbe esconde a contagem, e ela volta com 2", a == (False, "cheia") and u["ve"] and u["conta"] == 2, f"{a} {u['ve']} {u['conta']}")
    ob("Fim su", "m", 1); time.sleep(1); v0 = dock()["mare"]["nivel"]; pairar(p, 1.6); ok = real("Cancelar"); r = []
    for _ in range(4): r.append(dock())
    fora(); confere("cancelar a de verdade: some sem completar, e não fica arquivo", ok and r[-1]["mare"]["estado"] == "nada" and max(x["mare"]["nivel"] for x in r) <= v0 + 0.05 and copiado()[1] == [], f"{v0} {[x['mare']['nivel'] for x in r]} {copiado()}"); limpar_()
def usar_():
    """ponteiro, miniaturas, clique e indicadores com a água na tela"""
    dolphins(); obreiro(); tema("claro"); limpar_(); ob("Nova ssu", "u", DK, 55); time.sleep(1); fora(); t = dock(); p = meio4(t); D4("usa-1-sem-ponteiro"); mover(*p); time.sleep(0.25); D4("usa-2-ponteiro"); time.sleep(1.6); foto("usa-3-miniaturas", 0.1); recortar("usa-3-miniaturas", (860, 1080, 1700, 1440)); u = dock(); confere("o ponteiro parado abre as miniaturas", u["dica"], u["dica"]); fora(); time.sleep(1)
    a0 = quem(); clicar(*p); time.sleep(1.2); a1 = quem(); clicar(*p); time.sleep(1.2); a2 = quem(); fora(); log(a0, a1, a2); confere("o clique percorre as janelas do Dolphin, como antes", any(k in a1 for k in ("lento", "copias")) and a1 != a2, f"{a1} | {a2}"); D4("usa-4-ativa")
    janela("lento", "w.minimized = true;"); janela("copias", "w.minimized = true;"); time.sleep(1); D4("usa-5-minimizada"); janela("copias", "w.minimized = false;"); time.sleep(0.8); clicar(1300, 900); D4("usa-6-segundo-plano", 1)
    tema("escuro"); time.sleep(4); fora(); D4("usa-7-escuro"); mover(*p); time.sleep(0.3); D4("usa-8-escuro-ponteiro"); fora(); foto("usa-9-antes", 0.1)
    # Dock escondida
    PL_('panels().forEach(function (p) { if (p.widgets("org.serraos.lancador").length) p.hiding = "autohide"; });'); time.sleep(3); mover(900, 400); time.sleep(4); foto("usa-10-escondida", 0.1); ob("Anda suu", "u", 98, 2000); time.sleep(4); q = quadros(6); t = dock(); confere("com a Dock escondida: nenhum quadro, mesmo com a tarefa andando", t["mare"]["oculta"] and q <= 1, f"{q} {t['mare']}")
    for _ in range(14): mover(1280, 1425); mover(1280, 1439); time.sleep(0.05)
    time.sleep(1.5); mover(1280, 1425); time.sleep(0.5); q = quadros(4); t = dock(); foto("usa-11-revelada", 0.1); confere("ao aparecer, volta com o valor certo", not t["mare"]["oculta"] and q > 5 and abs(t["mare"]["nivel"] * 100 - t["valor"]) <= 2, f"{q} {t['mare']} {t['valor']}")
    PL_('panels().forEach(function (p) { if (p.widgets("org.serraos.lancador").length) p.hiding = "none"; });'); time.sleep(3); fora()
    # tela cheia
    for rot, l in (("sozinha", ("Cheia",)), ("num grupo de três", ("Cheia", "Outra", "Mais"))):
        abrir_j(*l); janela("Cheia", "w.fullScreen = true;"); ativar_j("Cheia"); time.sleep(3); q = quadros(6); t = dock(); foto("usa-13-cheia", 0.1); mareia("voltar"); ativar_j("Cheia"); time.sleep(1.5); q2 = quadros(6); mareia("ativar"); ativar_j("Cheia"); time.sleep(2); log("quadros em 6 s, com a prova e com a barra do Plasma:", q, q2); confere(f"janela em tela cheia, {rot}: a Dock só acompanha o número, com os mesmos quadros da barra do Plasma", q <= q2 + 1 and t["mare"]["brilho"] == 0 and t["mare"]["nivel"] * 100 == t["valor"], f"{q} {t['mare']} {t['valor']}"); janela("Cheia", "w.fullScreen = false;"); time.sleep(3); q = quadros(3); confere(f"ao sair da tela cheia, {rot}: o movimento volta", q > 20, q); fechar_j()
    # animações desligadas
    ui("kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor 0", mostra=False); time.sleep(3); t = dock(); log("animação:", vm("cat ~/.config/kdeglobals | grep -n -i -B3 AnimationDuration", mostra=False)[1], t["mare"]["sereno"]);
    if not t["mare"]["sereno"]: time.sleep(5); log("mais 5 s:", dock()["mare"]["sereno"], vm("journalctl --user -b --no-pager -o cat | tail -n 12", mostra=False)[1]); ui("kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor 0.0", mostra=False); time.sleep(3); t = dock(); log("avisando de novo:", t["mare"]["sereno"])
    q = quadros(6); D4("usa-12-sem-animacao"); u = dock(); confere("animações desligadas no Plasma: só o nível, um redesenho por avanço", t["mare"]["sereno"] and t["mare"]["brilho"] == 0 and q <= 12 and u["mare"]["nivel"] * 100 == u["valor"], f"{q} {u['mare']} {u['valor']}"); ui("kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor --delete", mostra=False); time.sleep(2); ob("Fim su", "u", 0); limpar_()
def animacao_():
    """desligar e religar as animações do Plasma, várias vezes: o que o Plasma informa e o que a água faz"""
    obreiro(); limpar_(); ob("Nova ssu", "n", DK, 50); time.sleep(1); R = []
    for k in range(10):
        for v in (0, 1):
            ui("kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor " + (str(v) if v == 0 or k % 2 else "1.0"), mostra=False); time.sleep(2.5); R.append((v, int(sonda4("duracao")), dock()["mare"]["sereno"]))
    log("pedido, duração no Plasma, água parada:", R); confere("a água segue sempre o que o Plasma informa", all((d < 2) == s_ for _, d, s_ in R), R); log("pedidos que o Plasma não percebeu:", [x for x in R if (x[0] == 0) != (x[1] < 2)]); ui("kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor --delete", mostra=False); ob("Fim su", "n", 0); limpar_()
def custo_():
    """a mesma tarefa, 1% por segundo, com a barra do Plasma e com a água, em cada situação. Sem gravação e sem consulta durante a medida"""
    obreiro(); vm("pkill dolphin; pkill dolphin", mostra=False); abrir("dolphin --new-window /home/teste"); time.sleep(6); janela("dolphin", "w.minimized = true;"); tema("escuro"); T = {}
    med = "p=$(pgrep -xo plasmashell); k=$(pgrep -xo kwin_wayland); s() { awk '{print $14+$15}' /proc/$1/stat; }; a=$(s $p); c=$(s $k); sleep 15; echo CPU $(( ($(s $p)-a)*1000/1500 )) $(( ($(s $k)-c)*1000/1500 ))"
    def medir(rot, m): r = re.search(r"CPU (\d+) (\d+)", vm(med, 60, False)[1]); q = quadros(8) / 8; t = dock(); T.setdefault((rot, m), []).append((int(r[1]), int(r[2]), q)); log(rot, "·", m, "·", r[0], "quadros/s", q, t and (t["valor"], t["nativa"], t["mare"]))
    dock_ = lambda v: PL_('panels().forEach(function (p) { if (p.widgets("org.serraos.lancador").length) p.hiding = "%s"; });' % v)
    def nova(p=5): limpar_(); ob("Nova ssu", "c", DK, p); time.sleep(0.5); a = tarefa_(); b = a and botao(a, "Minimizar"); b and clicar(*b); fora(); ob("Anda suu", "c", 98, 1000); time.sleep(3)
    for volta in range(2):
        for m, c in (("Plasma", "voltar"), ("Maré", "ativar")):
            mareia(c); fora(); time.sleep(3); medir("sem tarefa", m); nova(); medir("Dock à vista", m)
            dock_("autohide"); time.sleep(3); mover(900, 400); time.sleep(4); medir("Dock escondida", m); dock_("none"); time.sleep(3); ob("Fim su", "c", 0); time.sleep(1); nova()
            abrir_j("Cheia"); janela("Cheia", "w.fullScreen = true;"); ativar_j("Cheia"); time.sleep(3); medir("tela cheia na frente", m); fechar_j(); fora(); ob("Fim su", "c", 0); time.sleep(1); nova(); ob("Pausa sb", "c", "true"); vm("systemctl --user kill -s STOP obreiro", mostra=False); time.sleep(3); medir("pausada", m); vm("systemctl --user kill -s CONT obreiro", mostra=False); ob("Fim su", "c", 0); time.sleep(1); limpar_()
    log("CUSTO (Plasma e KWin em ms de processador por segundo; quadros da Dock por segundo):")
    for k, v in T.items(): log("  ", *k, v)
    for s_ in ("sem tarefa", "Dock escondida", "tela cheia na frente", "pausada"):
        a, b = T[s_, "Plasma"], T[s_, "Maré"]; med_ = lambda l, n: sum(x[n] for x in l) / len(l); confere(f"{s_}: os mesmos quadros da barra do Plasma", med_(b, 2) <= med_(a, 2) + 0.3, f"{a} | {b}"); confere(f"{s_}: o mesmo processador no Plasma, dentro da variação", med_(b, 0) <= med_(a, 0) + 8, f"{med_(a, 0)} | {med_(b, 0)}")
    mareia("ativar")
def falta_():
    """sem uma peça do Plasma, sem o desenho ou sem o módulo inteiro: a barra do Plasma, e a Dock completa"""
    Q = "/usr/lib/qt6/qml/org/serraos/mare"; fora(); D4("fal-0-antes", 0.5); vm(f"sudo cp -r {Q} /var/tmp/mare")
    for rot, faz, quer in (("sem a peça do Plasma", f"sudo sed -i '/^prefer/d' {Q}/qmldir; sudo sed -i 's/\"TaskProgressOverlay.qml\"/\"NaoExiste.qml\"/' {Q}/Mares.qml", "fica a nativa"), ("sem o desenho", f"sudo sed -i '/^prefer/d' {Q}/qmldir; sudo sed -i 's/mare.frag.qsb/naoexiste.qsb/' {Q}/Agua.qml", "recusou o desenho"), ("sem o módulo inteiro", f"sudo rm -rf {Q}", "sem o módulo do SerraOS")):
        obreiro(); limpar_(); desde = vm("date +%s", mostra=False)[1].strip(); vm(f"systemctl --user stop plasma-plasmashell.service; sudo rm -rf {Q}; sudo cp -r /var/tmp/mare {Q}; {faz}", mostra=False); reabrir(); t = tarefa_teste("f", 50); time.sleep(1); t = dock(); D4("fal-" + re.sub(r"\W+", "-", rot)); d = vm(f"journalctl --user --since @{desde} --no-pager -o cat | grep -a serraos-mare | sort -u | tail -n 3", mostra=False)[1].strip()
        confere(f"{rot}: a barra do Plasma, como sempre", t["nativa"] == 1 and t["valor"] == 50 and (t["mare"] is None or t["mare"]["estado"] == "nada"), t); confere(f"{rot}: com um aviso no diário", quer in d, d); ob("Fim su", "f", 0); limpar_(); fora(); D4("fal-x", 1); n, x = igual("fal-0-antes", "fal-x", FAIXA, 14); confere(f"{rot}: o resto da Dock inteiro", n < 60, x)
    vm("systemctl --user stop plasma-plasmashell.service; sudo pacman -U --noconfirm ~/r7/serraos-pure-glass-0.7.13*.zst 2>&1 | tail -n 1"); reabrir(); obreiro(); t = tarefa_teste("g", 50); confere("com o módulo de volta: a água", t["mare"] and t["nativa"] == 0, t); ob("Fim su", "g", 0); limpar_()
def diario_():
    e = erros4(); confere("nenhum erro da prova no diário", e == "" or "falta" in os.environ.get("PARTES", ""), e); quedas("no fim"); q = vm("coredumpctl list --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|kwin'", mostra=False)[1].strip(); confere("nem o Plasma nem o KWin caíram", q in ("0", ""), q)
def lista_():
    """a lista de ícones muda no meio de uma tarefa: um aplicativo abre, fecha, ganha outra janela. Primeiro na 0.7.12-1 publicada, para ver o defeito; depois na candidata"""
    for v in ("0.7.12-1", "0.7.13-1"):
        r = candidata() if v == "0.7.13-1" else vm("sudo pacman -U --noconfirm http://10.0.2.2:8099/serraos-pure-glass-0.7.12-1-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass")[1]; confere(f"instalada a {v}", f"serraos-pure-glass {v}" in r, r[-300:]); novo_login(); som(); assentar(); obreiro(); fora(); k = v[:-2]; R = []
        tarefa_teste("l", 50); ob("Anda suu", "l", 90, 1000); time.sleep(1.5); a = dock(); D4(f"lis-{k}-0")
        def olha(rot):
            t = dock(); n = 0
            for f in range(3): D4(f"lis-{k}-{rot}-{f}", 0.15)
            R.append((rot, t["nativa"], t["mare"] and t["mare"]["estado"], t["valor"], t["mare"] and round(t["mare"]["nivel"] * 100), t["mare"] and t["mare"]["onda"])); log(k, *R[-1])
        olha("antes"); abrir_j("Outra janela"); fora(); time.sleep(1); olha("aplicativo-novo"); fechar_j(); fora(); olha("aplicativo-fechado")
        abrir("dolphin --new-window /home/teste"); time.sleep(5); fora(); olha("dolphin-aberto"); abrir("dolphin --new-window /home/teste/Documentos"); time.sleep(5); fora(); olha("dolphin-duas-janelas"); vm("pkill dolphin; pkill dolphin", mostra=False); time.sleep(3); fora(); olha("dolphin-fechado")
        boa = all(x[1] == 0 and x[2] == "cheia" and abs(x[3] - x[4]) <= 2 for x in R)
        if v == "0.7.12-1": confere("na 0.7.12-1: o defeito aparece (a barra do Plasma junto com a água)", not boa, R)
        else: confere("na candidata: sempre a água sozinha, no valor de agora", boa, R); o = [x[5] for x in R[:3]]; confere("e a onda segue de onde estava quando outro aplicativo abre e fecha", o[0] < o[1] < o[2], o); mareia("voltar"); fora(); t = dock(); confere("a do Plasma no meio da tarefa: na hora", t["nativa"] == 1 and t["mare"] is None, t); mareia("ativar"); fora(); t = dock(); confere("e a água de volta", t["nativa"] == 0 and t["mare"]["estado"] == "cheia", t)
        ob("Fim su", "l", 0); limpar_(); time.sleep(1); t = dock(); confere(f"{v}: no fim, nada à vista", t["mare"] is None or t["mare"]["estado"] == "nada", t)
TD = dict(lista=lista_, atualiza=atualiza_, copia=copia_, duas=duas_, miniaturas=miniaturas_, usar=usar_, animacao=animacao_, custo=custo_, falta=falta_, diario=diario_)
P_ = os.environ.get("PARTES", "").split() or list(TD)
if "atualiza" not in P_ and "lista" not in P_: pronta()
for n in P_: parte(n, TD[n])
fim()
