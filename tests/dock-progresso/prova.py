#!/usr/bin/env python3
"""Maré na Dock, rodada 1: prova separada sobre a 0.7.11-1 publicada, só na VM. PARTES escolhe os trechos."""
import os
AQD = os.path.dirname(os.path.abspath(__file__)); P3 = os.path.join(AQD, "..", "piloto-03", "prova.py"); FD = open(P3).read()
exec(compile(FD[:FD.index("\npreparar(com_prova=False)")], P3, "exec"))
for f_ in ("def dolphins(", "def ritmo(", "def acabar(", "def pct(", "def tarefa_("): i_ = FD.index(f_); j_ = FD.index("\ndef ", i_ + 5); exec(FD[i_:j_], globals())
AQ3 = os.path.join(AQD, "..", "piloto-03"); janelas_de = lambda c: consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("%s") >= 0) SAI(w.caption);' % c); DK = "org.kde.dolphin"
preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm("cd ~; curl -fsS http://10.0.2.2:8099/janelas.qml -o janelas.qml; curl -fsS http://10.0.2.2:8099/obreiro.py -o obreiro.py; mkdir -p ~/.local/share/plasma/plasmoids; for s in 3 4; do curl -fsS http://10.0.2.2:8099/sonda$s.tar | tar x -C ~/.local/share/plasma/plasmoids; done; sudo pacman -S --noconfirm --needed python-dbus python-gobject 2>&1 | tail -n 1; curl -fsSO http://10.0.2.2:8099/serraos-prova-mare.pkg.tar.zst")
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
def mareia(a): r = ui("serraos-prova-mare " + a, 60)[1]; time.sleep(2.5); log(r.strip()); return r
FAIXA = (960, 1350, 1600, 1440)
def D4(n, e=0.0, cx=FAIXA): foto(n, e); recortar(n, cx)
def fora(): mover(900, 500); time.sleep(0.5)
def instala():
    r = vm("sudo pacman -U --noconfirm ~/serraos-prova-mare.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-prova-mare serraos-pure-glass plasma-desktop; ls /usr/lib/qt6/qml/org/serraos/mare")[1]; confere("prova instalada ao lado da 0.7.11-1", "serraos-prova-mare 0.1.2-1" in r and "serraos-pure-glass 0.7.11-1" in r, r)
def copiar_(): janela("copias", "w.minimized = false;"); time.sleep(0.6); copiar()
def tudo_fora(): janela("lento", "w.minimized = true;"); janela("copias", "w.minimized = true;")
def erros4(): return vm("journalctl --user -b --no-pager -o cat | grep -a -E 'serraos-mare|serraos/mare|prova.mare' | grep -v -a -E 'tarefas da Dock:|SONDA|COMMAND|pacman|systemd|loaded library|checking directory|looking at|Found metadata|keys' | sort | uniq -c | sort -rn | head -20", mostra=False)[1].strip()

def ligar_():
    """instalar não muda nada; ligar também não, enquanto não há progresso; e desligar volta ao mesmo"""
    guardar("d0"); fora(); D4("lig-0-base", 1); q0 = quadros(); instala(); D4("lig-1-instalada", 0.5); mareia("ativar"); fora(); D4("lig-2-ligada", 1); q1 = quadros(); t = js(sonda4()); log(t)
    n, x = igual("lig-0-base", "lig-2-ligada", (0, 1340, 2560, 1440), 10); confere("ligada, sem progresso: a Dock é a mesma, sem nenhum espaço a mais", n < 40, x); confere("cada tarefa tem a sua água, e nenhuma se move", bool(t) and all(k["mare"] and k["mare"]["serve"] and k["mare"]["estado"] == "nada" for k in t), len(t or [])); confere("em repouso, a Dock não se redesenha", q1 <= q0 + 1, f"{q0} {q1}")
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
def usar_():
    """ponteiro, miniaturas, clique e indicadores com a água na tela"""
    dolphins(); obreiro(); tema("claro"); limpar_(); ob("Nova ssu", "u", DK, 55); time.sleep(1); fora(); t = dock(); p = meio4(t); D4("usa-1-sem-ponteiro"); mover(*p); time.sleep(0.25); D4("usa-2-ponteiro"); time.sleep(1.6); foto("usa-3-miniaturas", 0.1); recortar("usa-3-miniaturas", (860, 1080, 1700, 1440)); u = dock(); confere("o ponteiro parado abre as miniaturas", u["dica"], u["dica"]); fora(); time.sleep(1)
    a0 = quem(); clicar(*p); time.sleep(1.2); a1 = quem(); clicar(*p); time.sleep(1.2); a2 = quem(); fora(); log(a0, a1, a2); confere("o clique percorre as janelas do Dolphin, como antes", any(k in a1 for k in ("lento", "copias")) and a1 != a2, f"{a1} | {a2}"); D4("usa-4-ativa")
    janela("lento", "w.minimized = true;"); janela("copias", "w.minimized = true;"); time.sleep(1); D4("usa-5-minimizada"); janela("copias", "w.minimized = false;"); time.sleep(0.8); clicar(1300, 900); D4("usa-6-segundo-plano", 1)
    tema("escuro"); time.sleep(4); fora(); D4("usa-7-escuro"); mover(*p); time.sleep(0.3); D4("usa-8-escuro-ponteiro"); fora(); foto("usa-9-antes", 0.1)
    # Dock escondida
    PL_('panels().forEach(function (p) { if (p.widgets("org.serraos.lancador").length) p.hiding = "autohide"; });'); time.sleep(3); mover(900, 400); time.sleep(4); foto("usa-10-escondida", 0.1); ob("Anda suu", "u", 90, 1000); time.sleep(3); q = quadros(6); t = dock(); confere("com a Dock escondida: nenhum quadro, mesmo com a tarefa andando", t["mare"]["oculta"] and q <= 1, f"{q} {t['mare']}")
    for _ in range(14): mover(1280, 1425); mover(1280, 1439); time.sleep(0.05)
    time.sleep(1.5); mover(1280, 1425); time.sleep(0.5); q = quadros(4); t = dock(); foto("usa-11-revelada", 0.1); confere("ao aparecer, volta com o valor certo", not t["mare"]["oculta"] and q > 5 and abs(t["mare"]["nivel"] * 100 - t["valor"]) <= 2, f"{q} {t['mare']} {t['valor']}")
    PL_('panels().forEach(function (p) { if (p.widgets("org.serraos.lancador").length) p.hiding = "none"; });'); time.sleep(3); fora()
    # tela cheia
    for rot, l in (("sozinha", ("Cheia",)), ("num grupo de três", ("Cheia", "Outra", "Mais"))):
        abrir_j(*l); janela("Cheia", "w.fullScreen = true;"); ativar_j("Cheia"); time.sleep(3); q = quadros(6); t = dock(); foto("usa-13-cheia", 0.1); mareia("voltar"); ativar_j("Cheia"); time.sleep(1.5); q2 = quadros(6); mareia("ativar"); ativar_j("Cheia"); time.sleep(2); log("quadros em 6 s, com a prova e com a barra do Plasma:", q, q2); confere(f"janela em tela cheia, {rot}: a Dock só acompanha o número, com os mesmos quadros da barra do Plasma", q <= q2 + 1 and t["mare"]["brilho"] == 0 and t["mare"]["nivel"] * 100 == t["valor"], f"{q} {t['mare']} {t['valor']}"); janela("Cheia", "w.fullScreen = false;"); time.sleep(3); q = quadros(3); confere(f"ao sair da tela cheia, {rot}: o movimento volta", q > 20, q); fechar_j()
    # animações desligadas
    ui("kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor 0", mostra=False); time.sleep(3); t = dock(); q = quadros(6); D4("usa-12-sem-animacao"); u = dock(); confere("animações desligadas no Plasma: só o nível, um redesenho por avanço", t["mare"]["sereno"] and t["mare"]["brilho"] == 0 and q <= 12 and u["mare"]["nivel"] * 100 == u["valor"], f"{q} {u['mare']} {u['valor']}"); ui("kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor --delete", mostra=False); time.sleep(2); ob("Fim su", "u", 0); limpar_()
def custo_():
    """a mesma tarefa, 1% por segundo, com a barra do Plasma, com a água parada e com ela em movimento. Sem gravação e sem consulta durante a medida"""
    obreiro(); vm("pkill dolphin; pkill dolphin", mostra=False); abrir("dolphin --new-window /home/teste"); time.sleep(6); janela("dolphin", "w.minimized = true;"); tema("escuro"); T = {}
    med = "p=$(pgrep -xo plasmashell); k=$(pgrep -xo kwin_wayland); s() { awk '{print $14+$15}' /proc/$1/stat; }; a=$(s $p); c=$(s $k); sleep 20; echo CPU $(( ($(s $p)-a)*1000/2000 )) $(( ($(s $k)-c)*1000/2000 ))"
    def medir(): r = re.search(r"CPU (\d+) (\d+)", vm(med, 60, False)[1]); return int(r[1]), int(r[2])
    modos = (("nativa", "voltar"), ("parada", "parada"), ("animada", "ativar"), ("animada, 30 sempre", "ativar 33 33"), ("animada, 20 sempre", "ativar 50 50"))
    for volta in range(3):
        for n, c in modos:
            mareia(c); limpar_(); ob("Nova ssu", "c", DK, 20); time.sleep(0.5); a = tarefa_(); b = a and botao(a, "Minimizar"); b and clicar(*b); fora(); ob("Anda suu", "c", 95, 1000); time.sleep(3); r = medir(); q = quadros(5) / 5; t = dock(); T.setdefault(n, []).append((*r, q)); log(volta, n, r, "quadros/s", q, t["mare"], t["nativa"]); ob("Fim su", "c", 0); time.sleep(1); limpar_()
    mareia("ativar"); fora(); time.sleep(3); T["ligada, sem tarefa"] = [(*medir(), quadros(5) / 5)]; mareia("voltar"); fora(); time.sleep(3); T["desligada, sem tarefa"] = [(*medir(), quadros(5) / 5)]
    log("CUSTO (Plasma e KWin em ms de processador por segundo; quadros da Dock por segundo):")
    for n, v in T.items(): log("  ", n, v, "mediana", [sorted(x)[len(x) // 2] for x in zip(*v)])
    confere("sem tarefa, ligada custa o mesmo que desligada", abs(T["ligada, sem tarefa"][0][0] - T["desligada, sem tarefa"][0][0]) <= 6 and T["ligada, sem tarefa"][0][2] <= 0.4, T["ligada, sem tarefa"]); mareia("ativar")
def falta_():
    """se uma peça do Plasma mudar de nome, fica a barra dele; e a volta à base"""
    Q = "/usr/lib/qt6/qml/org/serraos/mare"; obreiro(); limpar_(); vm(f"systemctl --user stop plasma-plasmashell.service; ls -l {Q}; cat {Q}/qmldir; sudo cp -r {Q} /var/tmp/mare; sudo sed -i 's/\"TaskProgressOverlay.qml\"/\"NaoExiste.qml\"/' {Q}/Mares.qml {Q}/qml/Mares.qml 2>/dev/null; sudo sed -i '/^prefer/d' {Q}/qmldir; grep -rl NaoExiste {Q}"); reabrir(); ob("Nova ssu", "f", DK, 50); time.sleep(1.5); fora(); t = dock(); D4("fal-1-sem-peca"); confere("sem a peça: a barra do Plasma, como sempre", t["nativa"] == 1 and t["mare"] is None, t); d = erros4(); confere("com um aviso no diário", "fica a nativa" in d, d); ob("Fim su", "f", 0); limpar_()
    vm(f"systemctl --user stop plasma-plasmashell.service; sudo rm -rf {Q}; sudo cp -r /var/tmp/mare {Q}"); reabrir(); ob("Nova ssu", "g", DK, 50); time.sleep(1.5); t = dock(); confere("com a peça de volta: a água", t["mare"] and t["nativa"] == 0, t); mareia("voltar"); fora(); t = dock(); D4("fal-2-voltar-no-meio"); confere("desligar no meio de uma tarefa: a barra do Plasma volta na hora", t["nativa"] == 1 and t["mare"] is None, t); ob("Fim su", "g", 0); limpar_()
    r = vm("sudo pacman -R --noconfirm serraos-prova-mare 2>&1 | tail -n 1; ls /usr/lib/qt6/qml/org/serraos/mare /usr/share/plasma/plasmoids/org.serraos.prova.mare 2>&1; LC_ALL=C pacman -Qkk serraos-pure-glass plasma-desktop 2>&1 | tail -n 2")[1]; reabrir(); fora(); D4("lig-9-fim", 1); n, x = igual("lig-0-base", "lig-9-fim", (0, 1340, 2560, 1440), 14) if os.path.exists("previa/r07-7-lig-0-base.png") else (0, "sem foto inicial"); confere("sem o pacote: arquivos do Plasma e do Pure Glass intactos, Dock igual à do começo", r.count("0 altered files") == 2 and n < 60, f"{r} {x}")
    guardar("d9"); d = "\n".join(l for l in prefs("d0", "d9").splitlines() if not re.search(r"sonda4|prova\.mare|modo=|passo=", l)) if vm("ls ~ | head -40", mostra=False) else ""; log("diferenças nas preferências:", d or "nenhuma")
def video_():
    """gravação pela porta da máquina virtual, sem nada rodando dentro dela para isso: a Dock em tamanho real e a hora de cada quadro."""
    dolphins(); os.makedirs("previa/quadros", exist_ok=True);
    for cor in ("claro", "escuro"):
        tema(cor); time.sleep(4); limpar_(); ritmo(1); copiar_(); time.sleep(1); tudo_fora(); mover(900, 300); time.sleep(1); a = tarefa_(); b = a and botao(a, "Pausar"); foto(f"vid-{cor}", 0.1); log(cor, a and (a["x"], a["y"]), dock()); L = []; marcas = []; ritmo(13); t0 = time.time()
        def quadro():
            k = len(L); qmp({"execute": "screendump", "arguments": {"filename": "/dev/shm/q.ppm", "format": "ppm"}}); d = open("/dev/shm/q.ppm", "rb").read(); w = int(d.split(None, 3)[1]); h = int(d.split(None, 3)[2]); off = len(d) - w * h * 3; x0, x1, y0, y1 = 880, 1680, h - 120, h
            open(f"/dev/shm/{cor}-{k:04d}.rgb", "wb").write(b"".join(d[off + (y * w + x0) * 3: off + (y * w + x1) * 3] for y in range(y0, y1))); L.append(round(time.time() - t0, 3))
        pausa = retoma = False
        while time.time() - t0 < 36:
            quadro(); s = time.time() - t0
            if b and not pausa and s > 12: pausa = True; clicar(*b); marcas.append(("pausa", s)); mover(900, 300)
            if b and pausa and not retoma and s > 17: retoma = True; clicar(*b); marcas.append(("retoma", s)); mover(900, 300)
        log(cor, "quadros:", len(L), "por segundo:", round(len(L) / L[-1], 1), marcas); json.dump([L, marcas], open(f"/dev/shm/{cor}.json", "w")); esperar_copia(); limpar_()
    os.system("tar -cJf previa/quadros.tar.xz -C /dev/shm --wildcards --exclude=q.ppm $(cd /dev/shm && ls | grep -E '^(claro|escuro)')"); confere("gravação feita", os.path.getsize("previa/quadros.tar.xz") > 1000)
def diario_():
    e = erros4(); confere("nenhum erro da prova no diário", e == "" or "falta" in os.environ.get("PARTES", ""), e); quedas("no fim"); q = vm("coredumpctl list --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|kwin'", mostra=False)[1].strip(); confere("nem o Plasma nem o KWin caíram", q in ("0", ""), q)
TD = dict(ligar=ligar_, copia=copia_, duas=duas_, usar=usar_, custo=custo_, falta=falta_, video=video_, diario=diario_)
P_ = os.environ.get("PARTES", "").split() or list(TD)
if "ligar" not in P_: instala(); mareia("ativar")
for n in P_: parte(n, TD[n])
fim()
