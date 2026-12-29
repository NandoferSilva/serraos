#!/usr/bin/env python3
"""Piloto 03, rodada 1: os avisos flutuantes e o histórico com o desenho do SerraOS, prova reversível sobre a 0.7.9-1 publicada. Só na VM, com dados fictícios.
PARTES escolhe os trechos; cada VM parte da mesma base do PC (Central, miniaturas, bandeja e indicadores ativos, vidro Médio, destaque dourado)."""
import os, sys, json, shlex
AQ3 = os.path.dirname(os.path.abspath(__file__)); B2 = os.path.join(AQ3, "..", "piloto-02", "prova.py"); FB = open(B2).read()
exec(compile(FB[:FB.index("\npreparar(com_prova=False)")], B2, "exec"))
QT = "/home/teste/.config/QtProject/qtlogging.ini"; NOTI = "org.kde.plasma.notifications"
CANTO = (1980, 0, 2560, 900)
NS = [0]
def sonda(v, a="", b="", espera=0.25):
    NS[0] += 1; n = NS[0]
    ui("dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:panels().forEach(function (p) { p.widgets(\"org.serraos.sonda3\").forEach(function (w) { w.currentConfigGroup = [\"General\"]; w.writeConfig(\"comando\", \"%d;%s;%s;%s\"); }); });'" % (n, v, a, b), mostra=False)
    for _ in range(12):
        time.sleep(espera); r = vm(f"journalctl --user -b --no-pager -o cat | grep -a 'SONDA3 #{n} →' | tail -n 1", mostra=False)[1]
        if "→" in r: return r.split("→", 1)[1].strip()
    log("sonda sem resposta:", v); return "null"
def js(r):
    try: return json.loads(r)
    except ValueError: log("sonda:", r[:300]); return None
def avisos(): return js(sonda("avisos")) or []
def aviso(t):
    for a in avisos():
        if t in a["titulo"]: return a
    return None
def painel(): return js(sonda("painel")) or {"vis": False, "botoes": [], "textos": [], "imagens": [], "vestidos": 0, "x": 0, "y": 0, "w": 0, "h": 0, "util": [0, 0], "qual": ""}
def meio_(r): x, y, w, h = r[-4:] if len(r) == 5 else r[1:5]; return x + w // 2, y + h // 2
def botao(o, nome, perto=None):
    l = [b for b in o["botoes"] if b[0] == nome]
    if perto is not None: l.sort(key=lambda b: abs(b[2] - perto))
    return meio_(l[0]) if l else None
def texto(o, t): return next((x for x in o["textos"] if t in x[0]), None)
def janelas_a():
    """a posição observada pelo KWin, e não a que o Plasma pretende"""
    r = consulta('for (const w of workspace.windowList()) if (w.notification || w.criticalNotification) { const g = w.frameGeometry; SAI([g.x, g.y, g.width, g.height].map(Math.round).join(",") + " ativa=" + w.active + " critica=" + w.criticalNotification); }')
    return sorted([(*[int(v) for v in x.split(" ")[0].split(",")], "ativa=true" in x, "critica=true" in x) for x in r], key=lambda g: g[1])
def monitorar(): vm("systemctl --user stop vigia-avisos 2>/dev/null; rm -f ~/sinais; systemd-run --user --collect -q --unit=vigia-avisos bash -c \"dbus-monitor --session \\\"type='signal',interface='org.freedesktop.Notifications'\\\" > ~/sinais\"", mostra=False); time.sleep(0.6)
def sinais():
    """[(sinal, id, texto)] desde que o vigia ligou"""
    r = []; t = vm("sleep 0.4; cat ~/sinais", mostra=False)[1]
    for bl in t.split("\nsignal ")[0:]:
        m = re.search(r"member=(\w+)", bl)
        if not m or m.group(1) in ("NameAcquired", "NameLost"): continue
        i = re.search(r"uint32 (\d+)", bl); s = re.search(r'string "(.*)"', bl.split("member=" + m.group(1), 1)[1]); razao_ = re.findall(r"uint32 (\d+)", bl)
        r.append((m.group(1), int(i.group(1)) if i else 0, s.group(1) if s else (razao_[1] if len(razao_) > 1 else "")))
    return r
def de(i, l=None, qual=None): return [(s, t) for s, k, t in (l if l is not None else sinais()) if k == i and s != "ActivationToken" and (qual is None or s == qual)]
def envia(app, titulo, corpo="", acoes=(), hints=None, t=20000, icone="firefox"):
    h = hints or {}; a = [x for p in acoes for x in p]
    c = ["busctl", "--user", "call", "org.freedesktop.Notifications", "/org/freedesktop/Notifications", "org.freedesktop.Notifications", "Notify", "susssasa{sv}i", app, "0", icone, titulo, corpo, str(len(a)), *a, str(len(h))]
    for k, (s, v) in h.items(): c += [k, s] + ([str(len(v)), *v] if s == "as" else [str(v)])
    r = vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); " + " ".join(shlex.quote(x) for x in c + ["--expect-reply=true"][:0]), mostra=False)[1]
    m = re.search(r"u (\d+)", r)
    if not m: log("envio recusado:", r)
    time.sleep(0.7); return int(m.group(1)) if m else 0
def limpar_():
    vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); for i in $(seq 1 90); do echo $i; done | xargs -P 8 -I{} busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u {} >/dev/null 2>&1; true", mostra=False); time.sleep(0.8)
def F(n, e=0.5, cx=CANTO): foto(n, e); recortar(n, cx)
def folga(): mover(900, 1000); time.sleep(0.4)
def prova3(a): r = ui("serraos-prova-avisos " + a, 60)[1]; time.sleep(2); return r
def abrir_h(): sonda("abrir", NOTI); time.sleep(1.3); return painel()
def fechar_h(): sonda("fechar"); time.sleep(0.6)
def diario3(f=""): return [x for x in vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-avisos:'", mostra=False)[1].splitlines() if f in x]
def erros3(): return vm("journalctl --user -b --no-pager -o cat | grep -a -E 'org.serraos.avisos|serraos/avisos|org.serraos.prova.avisos|serraos-avisos: (sem|não)' | grep -v -a -E 'loaded library|: aviso |: ligado|SONDA3|checking directory|looking at|Found metadata|keys|systemd|COMMAND' | sort | uniq -c | sort -rn | head -20", mostra=False)[1].strip()
def prefs(a, b): return "\n".join(l for l in compara(a, b).splitlines() if "comando=" not in l and "sonda3" not in l)
def acha_app(p, app): t = [x for x in p["textos"] if app in x[0]]; return t[0] if t else None

preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm(f"printf '[Rules]\\nserraos.avisos.debug=true\\nserraos.bandeja.debug=true\\n' > {QT}; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml; mkdir -p ~/.local/share/plasma/plasmoids && curl -fsS http://10.0.2.2:8099/sonda3.tar | tar x -C ~/.local/share/plasma/plasmoids; mkdir -p ~/quadros && cd ~/quadros && for f in ampla alta pequena rosto muito-larga; do curl -fsSO http://10.0.2.2:8099/$f.png; done; ls -l ~/quadros")
vm("curl -fsS http://10.0.2.2:8099/prova.pkg.tar.zst -o ~/serraos-prova-avisos.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-prova-avisos.pkg.tar.zst 2>&1 | tail -n 2")
novo_login(); som(); PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda3"); });'); time.sleep(5); assentar(); monitorar()
confere("a base é a 0.7.9-1 publicada, como no PC", "serraos-pure-glass 0.7.9-1" in vm("pacman -Q serraos-pure-glass", mostra=False)[1] and "Painéis da bandeja: do SerraOS" in ui("serraos-pure-glass estado", mostra=False)[1])
def dois(ta=25000, tb=25000):
    a = envia("Mensagens", "Mãe", "Mensagem de voz (1:15)", [("abrir", "Abrir"), ("calar", "Silenciar")], t=ta, icone="internet-mail"); b = envia("Agenda", "Reunião às 15h", "Sala da varanda", [("ver", "Ver"), ("adiar", "Adiar")], t=tb, icone="office-calendar"); return a, b
def par_():
    """a cena crítica: dois avisos ao mesmo tempo, uma ação de verdade, a passagem para o histórico e a volta ao nativo"""
    folga(); limpar_(); dois(); F("par-0-nativo"); log("nativo:", janelas_a()); limpar_(); guardar("p0"); C0 = ui("serraos-prova-avisos estado", mostra=False)[1]
    r = prova3("ativar"); log(r); a, b = dois(); F("par-1-dois"); g = janelas_a(); A = avisos(); log("janelas:", g, "medidas:", sonda("medidas")); log(A)
    confere("os dois avisos vestidos", len(A) == 2 and all(x["vestidos"] == 1 for x in A), [x["vestidos"] for x in A]); confere("366 de largura, 11 entre eles e 15 da borda, na posição observada", len(g) == 2 and all(k[2] == 366 and k[0] + k[2] == 2560 - 15 for k in g) and g[1][1] - g[0][1] - g[0][3] == 11, g)
    # o ponteiro segura o de "Mensagens" enquanto o outro expira
    limpar_(); a, b = dois(14000, 5000); x = aviso("Mãe"); mover(x["x"] + 60, x["y"] + 50); time.sleep(8); x = aviso("Mãe"); y = aviso("Reunião"); confere("com o ponteiro em cima de um, só o outro expira", x is not None and y is None, [k["titulo"] for k in avisos()]); time.sleep(9); x = aviso("Mãe"); confere("e o tempo dele segue parado", x is not None and x["tempo"] == 0, x and (x["tempo"], x["falta"])); F("par-2-pausado", 0.1)
    clicar(*botao(x, "Abrir")); time.sleep(0.9); s = sinais(); confere("Abrir: uma vez, na origem certa, depois de o outro sair", de(a, s, "ActionInvoked") == [("ActionInvoked", "abrir")] and de(b, s, "ActionInvoked") == [], f"{de(a, s)} | {de(b, s)}"); folga()
    # ação no de baixo quando o de cima sai no meio do gesto
    a, b = dois(3500, 20000); L = sorted(avisos(), key=lambda k: k["y"]); baixo = aviso("Mãe" if L[-1]["titulo"] == "Mãe" else "Reunião"); log("ordem na tela:", [k["titulo"] for k in L]); time.sleep(4.5); z = avisos(); log("depois de o outro sair:", [(k["titulo"], k["y"]) for k in z]); y = aviso("Reunião"); clicar(*botao(y, "Adiar")); time.sleep(0.8); s = sinais(); confere("depois de os avisos mudarem de lugar, o clique segue no aviso certo", de(b, s, "ActionInvoked") == [("ActionInvoked", "adiar")] and de(a, s, "ActionInvoked") == [], f"{de(a, s)} {de(b, s)}"); folga()
    # dispensar um deixa o outro usável
    a, b = dois(); x = aviso("Reunião"); clicar(*botao(x, "Fechar" if botao(x, "Fechar") else "Close")); time.sleep(0.9); x = aviso("Mãe"); confere("fechar um deixa o outro", x is not None and aviso("Reunião") is None); clicar(*botao(x, "Silenciar")); time.sleep(0.8); s = sinais(); confere("e o que ficou responde", de(a, s, "ActionInvoked") == [("ActionInvoked", "calar")] and de(b, s, "ActionInvoked") == [], f"{de(a, s)} {de(b, s)}"); folga()
    # histórico
    a, b = dois(3000, 3000); time.sleep(5); p = abrir_h(); F("par-3-historico", 0.6, (1980, 0, 2560, 900)); log(p); confere("os dois expirados passam para o histórico, com o nosso conteúdo", p["vis"] and texto(p, "Mãe") and texto(p, "Reunião às 15h") and p["vestidos"] >= 2, p["vestidos"]); confere("largura útil de 432", p["util"][0] == 432, p["util"])
    q = texto(p, "Mãe"); clicar(*botao(p, "Abrir", q[2])); time.sleep(0.9); s = sinais(); confere("a ação no histórico: uma vez, na origem certa", de(a, s, "ActionInvoked") == [("ActionInvoked", "abrir")] and de(b, s, "ActionInvoked") == [], f"{de(a, s)} {de(b, s)}"); fechar_h()
    # volta com avisos na tela
    a, b = dois(); g1 = janelas_a(); r = prova3("voltar"); F("par-4-volta-na-hora"); A = avisos(); log(r, janelas_a(), sonda("medidas")); confere("voltar com avisos na tela: nativos na hora, sem sobra", len(A) == 2 and all(k["vestidos"] == 0 for k in A), [k["vestidos"] for k in A]); limpar_()
    folga(); dois(); F("par-5-nativo-depois"); q, x = igual("par-0-nativo", "par-5-nativo-depois", (0, 44, 580, 600), 24); confere("depois de voltar, os avisos são iguais aos do começo", q < 150, x); limpar_(); p = abrir_h(); F("par-6-historico-nativo"); confere("e o histórico também é o do Plasma", p["vestidos"] == 0, p["util"]); fechar_h(); guardar("p1"); d = prefs("p0", "p1"); confere("nenhuma preferência mudou", d == "", d); r = prova3("ativar"); limpar_()
def diario_():
    """erros da prova e quedas"""
    r = erros3(); confere("nenhum aviso inesperado da prova no diário", r == "", r); log("ligado e despido:", diario3("ligado")[-3:]); quedas("no fim"); confere("o Plasma não caiu", vm("coredumpctl list --no-pager 2>/dev/null | grep -c -i plasmashell", mostra=False)[1].split()[:1] == ["0"])
TODAS = {k[:-1]: f for k, f in dict(par_=par_, diario_=diario_).items()}
prova3("ativar") if "par" not in os.environ.get("PARTES", "") else None
for n in os.environ.get("PARTES", "").split() or TODAS: parte(n, TODAS[n])
fim()
