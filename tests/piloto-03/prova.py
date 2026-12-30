#!/usr/bin/env python3
"""Piloto 03, rodada 3: os avisos flutuantes e o histórico dentro da candidata 0.7.10-1, atualizada sobre a 0.7.9-1 publicada. Só na VM, com dados fictícios.
PARTES escolhe os trechos; cada VM parte da mesma base do PC (Central, miniaturas, bandeja e indicadores ativos, vidro Médio, destaque dourado) e atualiza por um repositório local."""
import os, sys, json, shlex
AQ3 = os.path.dirname(os.path.abspath(__file__)); B2 = os.path.join(AQ3, "..", "piloto-02", "prova.py"); FB = open(B2).read()
exec(compile(FB[:FB.index("\npreparar(com_prova=False)")], B2, "exec"))
QT = "/home/teste/.config/QtProject/qtlogging.ini"; NOTI = "org.kde.plasma.notifications"
CANTO = (2080, 800, 2560, 1440)                 # onde o Plasma da VM põe os avisos; o histórico abre em cima
ALTO = (1980, 0, 2560, 900)
PL_ = lambda js: ui("dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:" + js + "'", mostra=False)[1]
NS = [0]; DESDE = [""]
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
EM = "busctl --user call org.serra.Emissor / org.serra.Emissor "
def monitorar(): vm("systemctl --user stop emissor 2>/dev/null; rm -f ~/sinais; systemd-run --user --collect -q --unit=emissor python3 /home/teste/emissor.py; sleep 1.5; systemctl --user is-active emissor || journalctl --user -u emissor --no-pager -o cat | tail -n 5")
def sinais():
    """[(sinal, número do aviso, texto)] desde que o emissor ligou"""
    return [tuple(json.loads(l)) for l in vm("sleep 0.3; cat ~/sinais 2>/dev/null", mostra=False)[1].splitlines() if l.startswith("[")]
def de(i, l=None, qual=None): return [(s, t) for s, k, t in (l if l is not None else sinais()) if k == i and (s == qual if qual else s != "NotificationClosed")]
ULT = [0]
def envia(app, titulo, corpo="", acoes=(), hints=None, t=20000, icone="firefox"):
    e = {"Spectacle": "org.kde.spectacle", "Sistema": None}.get(app, "teste-" + re.sub(r"\W", "", app).lower()); hints = dict(hints or {}, **({"desktop-entry": ("s", e)} if e else {}), **({"x-kde-appname": ("s", "spectacle")} if app == "Spectacle" else {}))      # "Sistema" fica como aplicativo desconhecido, que o Plasma não guarda no histórico
    d = dict(app=app, titulo=titulo, corpo=corpo, acoes=[x for p in acoes for x in p], hints=hints or {}, t=t, icone=icone)
    r = vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); " + EM + "Envia s " + shlex.quote(json.dumps(d)), mostra=False)[1]
    m = re.search(r"u (\d+)", r)
    if not m: log("envio recusado:", r)
    time.sleep(0.7); ULT[0] = max(ULT[0], int(m.group(1)) if m else 0); return int(m.group(1)) if m else 0
def limpar_(): vm(f"export XDG_RUNTIME_DIR=/run/user/$(id -u); {EM} Fecha u {max(20, ULT[0] + 8)}", mostra=False); time.sleep(0.8)
def F(n, e=0.5, cx=CANTO): foto(n, e); recortar(n, cx)
def folga(): mover(900, 1000); time.sleep(0.4)
def prova3(a): r = ui("serraos-pure-glass avisos " + a, 60)[1]; time.sleep(2); return r
def abrir_h(): sonda("abrir", NOTI); time.sleep(1.3); return painel()
def fechar_h(): sonda("fechar"); time.sleep(0.6)
def diario3(f=""): return [x for x in vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-avisos:'", mostra=False)[1].splitlines() if f in x]
def erros3(): return vm("journalctl --user -b --no-pager -o cat | grep -a -E 'org.serraos.avisos|serraos/avisos|org.serraos.bandeja/contents/ui/Avisos|serraos-avisos: (sem|não)' | grep -v -a -E 'loaded library|: aviso |: ligado|SONDA3|checking directory|looking at|Found metadata|keys|systemd|COMMAND' | sort | uniq -c | sort -rn | head -20", mostra=False)[1].strip()
def prefs(a, b):
    """fora: o que a sonda grava, e o número da vaga do miniaplicativo da prova, que muda a cada vez que ela entra"""
    return "\n".join(l for l in compara(a, b).splitlines() if not re.search(r"comando=|sonda3|\[Applets\]\[\d+\](\[Configuration\]\[General\])?$|[<>] (immutability=1|AppletOrder=.*)$", l))
def acha_app(p, app): t = [x for x in p["textos"] if app in x[0]]; return t[0] if t else None

preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm(f"printf '[Rules]\\nserraos.avisos.debug=true\\nserraos.bandeja.debug=true\\n' > {QT}; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml; mkdir -p ~/.local/share/plasma/plasmoids && curl -fsS http://10.0.2.2:8099/sonda3.tar | tar x -C ~/.local/share/plasma/plasmoids; mkdir -p ~/quadros && cd ~/quadros && curl -fsS http://10.0.2.2:8099/emissor.py -o ~/emissor.py; sudo pacman -S --noconfirm --needed python-dbus python-gobject 2>&1 | tail -n 1; for f in ampla alta pequena rosto muito-larga; do curl -fsSO http://10.0.2.2:8099/$f.png; done; ls -l ~/quadros", 300)
APPS = {"Mensagens": "internet-mail", "Agenda": "office-calendar", "Conversas": "internet-chat", "OneDrive": "folder-cloud", "Serra Filmes": "video-x-generic", "Chegada": "dialog-information", **{f"Origem {k}": "applications-other" for k in range(1, 10)}}
vm("mkdir -p ~/.local/share/applications; cd ~/.local/share/applications; " + "; ".join("printf '[Desktop Entry]\\nType=Application\\nName=%s\\nIcon=%s\\nExec=true\\nNoDisplay=true\\n' > teste-%s.desktop" % (n, i, re.sub(r"\W", "", n).lower()) for n, i in APPS.items()) + "; ls | head -40"); ui("kbuildsycoca6 2>&1 | tail -n 1", mostra=False)
novo_login(); som(); PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda3"); });'); time.sleep(5); assentar(); monitorar()
for n, i in [*APPS.items(), ("Spectacle", "spectacle")]: envia(n, "Primeira vez", "o Plasma anota cada aplicativo novo", t=700, icone=i)
time.sleep(1); limpar_()
confere("a base é a 0.7.9-1 publicada, como no PC", "serraos-pure-glass 0.7.9-1" in vm("pacman -Q serraos-pure-glass", mostra=False)[1] and "Painéis da bandeja: do SerraOS" in ui("serraos-pure-glass estado", mostra=False)[1])
def dois(ta=25000, tb=25000):
    a = envia("Mensagens", "Mãe", "Mensagem de voz (1:15)", [("abrir", "Abrir"), ("calar", "Silenciar")], t=ta, icone="internet-mail"); b = envia("Agenda", "Reunião às 15h", "Sala da varanda", [("ver", "Ver"), ("adiar", "Adiar")], t=tb, icone="office-calendar"); return a, b
# ---- a atualização, como no PC
NOVO, ANTIGO = "serraos-pure-glass 0.7.10-1", "serraos-pure-glass 0.7.9-1"
dois(); A = avisos(); F("atu-0-base"); confere("na 0.7.9-1 os avisos são os do Plasma", len(A) == 2 and all(x["vestidos"] == 0 for x in A)); limpar_(); guardar("u0")
r = candidata(); confere("0.7.9-1 → candidata pelo pacman, sem o pacote da prova", NOVO in r and "serraos-prova-avisos" not in vm("pacman -Qq", mostra=False)[1], r[-400:])
dois(); A = avisos(); confere("entre atualizar e entrar de novo: o Plasma aberto segue com os avisos nativos", len(A) == 2 and all(x["vestidos"] == 0 for x in A)); limpar_()
novo_login(); som(); assentar(); monitorar(); dois(); A = avisos(); F("atu-1-depois"); confere("depois de entrar de novo, sem ligar nada: os do SerraOS", len(A) == 2 and all(x["vestidos"] == 1 for x in A) and "Avisos e histórico: do SerraOS" in ui("serraos-pure-glass estado", mostra=False)[1], [x["vestidos"] for x in A]); limpar_(); guardar("u1"); d_ = prefs("u0", "u1"); confere("a atualização não muda nenhuma preferência", d_ == "", d_)
def par_():
    """a cena crítica: dois avisos ao mesmo tempo, uma ação de verdade, a passagem para o histórico e a volta ao nativo"""
    prova3("voltar"); folga(); limpar_(); dois(); F("par-0-nativo"); log("nativo:", janelas_a()); limpar_(); guardar("p0")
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
    limpar_(); p = abrir_h(); l = next((t for t in p["textos"] if "impar" in t[0]), None); l and clicar(*meio_(l)); fechar_h(); a, b = dois(3000, 3000); time.sleep(5); p = abrir_h(); F("par-3-historico", 0.6, (1980, 0, 2560, 900)); log(p); confere("os dois expirados passam para o histórico, com o nosso conteúdo", p["vis"] and texto(p, "Mãe") and texto(p, "Reunião às 15h") and p["vestidos"] >= 2, p["vestidos"]); log("moldura:", sonda("moldura")); log("alturas:", [x[-170:] for x in vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-bandeja: altura' | tail -n 6", mostra=False)[1].splitlines()]); confere("largura útil de 432", p["util"][0] == 432, p["util"])
    q = texto(p, "Mãe"); clicar(*botao(p, "Abrir", q[2])); time.sleep(0.9); s = sinais(); confere("a ação no histórico: uma vez, na origem certa", de(a, s, "ActionInvoked") == [("ActionInvoked", "abrir")] and de(b, s, "ActionInvoked") == [], f"{de(a, s)} {de(b, s)}"); fechar_h()
    # volta com avisos na tela
    a, b = dois(); g1 = janelas_a(); r = prova3("voltar"); F("par-4-volta-na-hora"); A = avisos(); log(r, janelas_a(), sonda("medidas")); confere("voltar com avisos na tela: nativos na hora, sem sobra", len(A) == 2 and all(k["vestidos"] == 0 for k in A), [k["vestidos"] for k in A]); limpar_()
    folga(); dois(); F("par-5-nativo-depois"); q, x = igual("par-0-nativo", "par-5-nativo-depois", (0, 0, 480, 560), 24); confere("depois de voltar, os avisos são iguais aos do começo", q < 150, x); limpar_(); p = abrir_h(); F("par-6-historico-nativo", cx=ALTO); confere("e o histórico também é o do Plasma", p["vestidos"] == 0, p["util"]); fechar_h(); guardar("p1"); d = prefs("p0", "p1"); confere("nenhuma preferência mudou", d == "", d); r = prova3("ativar"); limpar_()
def ajudante_():
    """a primeira cena com o ajudante do PC: o segundo aviso continua vivo quando o primeiro expira"""
    vm("curl -fsS http://10.0.2.2:8099/avisa.py -o ~/avisa.py", mostra=False); folga(); limpar_()
    for n, t, c, l in (("mar", "Mar", "Este some sozinho.", "nadar=Nadar navegar=Navegar"), ("montanha", "Montanha", "Deixe o ponteiro aqui.", "subir=Subir descer=Descer")): vm(f"rm -f ~/r-{n}; systemd-run --user --collect -q --unit=aj-{n} bash -c \"python3 -I -u /home/teste/avisa.py 12000 'Teste do SerraOS' '{t}' '{c}' - 0 {l} > /home/teste/r-{n} 2>&1\"", mostra=False); time.sleep(0.5)
    time.sleep(1); a = aviso("Montanha"); mover(a["x"] + 60, a["y"] + a["h"] - 12); F("aju-1-dois", 0.2)
    for _ in range(30):
        time.sleep(1)
        if aviso("Mar") is None: break
    time.sleep(3); b = aviso("Montanha"); vivo = vm("systemctl --user is-active aj-montanha", mostra=False)[1]; confere("o primeiro expirou e o segundo continua vivo, em outro lugar", b is not None and "inactive" not in vivo and "active" in vivo and b["y"] != a["y"], f"{a['y']} → {b and b['y']} {vivo}")
    clicar(*botao(b, "Subir")); time.sleep(3); m, k = (vm(f"tail -n +2 ~/r-{n}", mostra=False)[1].split() for n in ("montanha", "mar")); confere("o clique depois de o aviso andar: uma resposta, no aviso certo", m == ["subir"] and k == [], f"{m} {k}"); folga(); limpar_()
def destaque_():
    """o destaque só na ação única de função conhecida. Ações de mentira, sem efeito"""
    AN = {"x-kde-appname": ("s", "spectacle")}
    for n, app, ac, h, quer in (("Spectacle, anotar", "Spectacle", [("1", "Annotate")], URL_("ampla.png"), ["Annotate"]), ("mesmo texto, outro programa", "Conversas", [("1", "Anotar")], URL_("ampla.png"), []), ("Spectacle com duas", "Spectacle", [("1", "Anotar"), ("2", "Excluir")], URL_("ampla.png"), []), ("única desconhecida", "Agenda", [("x", "Continuar")], {}, []), ("única que apaga, em alemão", "Agenda", [("entfernen", "Endgültig löschen")], {}, []), ("única que apaga, em japonês", "Agenda", [("a1", "完全に削除")], {}, []), ("duas equivalentes", "Agenda", [("s", "Aceitar"), ("n", "Recusar")], {}, []), ("responder e outra", "Conversas", [("inline-reply", "Responder"), ("lida", "Lida")], {}, [])):
        i = envia(app, "Destaque", n, ac, dict(h), icone="spectacle" if app == "Spectacle" else "office-calendar"); time.sleep(0.8); a = aviso("Destaque"); F("des-" + re.sub(r"\W+", "-", n)); nomes = [b[0] for b in a["botoes"] if b[0] in [x[1] for x in ac]]; confere(f"destaque · {n}", a["principais"] == quer and nomes == [x[1] for x in ac], f"{a['principais']} {nomes}")
        if n == "única que apaga, em alemão": clicar(*botao(a, "Endgültig löschen")); time.sleep(0.8); s = de(i, None, "ActionInvoked"); confere("neutra, mas funciona uma vez", s == [("ActionInvoked", "entfernen")], s)
        folga(); limpar_()
    envia("Spectacle", "Destaque no histórico", "captura", [("1", "Anotar")], URL_("ampla.png"), t=900, icone="spectacle"); envia("Mensagens", "Só a padrão", "um botão", [("default", "")], t=900, icone="internet-mail"); time.sleep(2.5); p = abrir_h(); F("des-historico", cx=ALTO); log("no histórico:", p["principais"], [b[0] for b in p["botoes"]]); fechar_h()
SEM = lambda r, q: r[0] + r[2] <= q[0] or q[0] + q[2] <= r[0] or r[1] + r[3] <= q[1] or q[1] + q[3] <= r[1]       # retângulos que não se tocam
URL_ = lambda *n: {"x-kde-urls": ("as", ["file://" + x if x.startswith("/") else "file:///home/teste/quadros/" + x for x in n])}
def inteiro(a, prop=None, rot=""):
    """a imagem do arquivo aparece inteira e na proporção dela, sem encostar em nenhum botão"""
    im = [x for x in a["imagens"] if x[0] > 0 and x[4] > 0]; ok = bool(im); x = im[-1] if im else [0] * 6
    if im: ok = abs(x[4] / x[5] - (prop or x[0] / x[1])) < 0.04 and all(SEM(x[2:], b[1:]) for b in a["botoes"]) and x[2] >= a["x"] and x[2] + x[4] <= a["x"] + a["w"] and x[3] + x[5] <= a["y"] + a["h"]
    confere(f"{rot}: imagem inteira, na proporção, fora dos botões", ok, f"{x} {a['botoes']}"); return x
def janelas_de(c): return consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("%s") >= 0) SAI(w.caption);' % c)
def captura_():
    """capturas de tela: a real do Spectacle, com Anotar, e os casos de arquivo"""
    folga(); limpar_(); teclas("shift+print"); a = None
    for k_ in range(16):
        if k_ == 8: log("pelo comando:", ui("timeout 25 spectacle -b -f -d 200; ls -R ~/Imagens ~/Pictures 2>/dev/null | head", 60, False)[1])
        time.sleep(0.5); a = next((x for x in avisos() if "Spectacle" in x["app"]), None)
        if a and any(i[0] > 0 for i in a["imagens"]): break
    if not a: confere("o Spectacle avisou", False, vm("journalctl --user -b --no-pager -o cat | grep -i spectacle | tail -n 8", mostra=False)[1])
    else: spectacle_(a)
    captura_arquivos()
def spectacle_(a):
    F("cap-1-spectacle", 0.4); log(a); inteiro(a, 2560 / 1440, "Spectacle"); confere("o caminho do arquivo inteiro na mensagem", any("Captura" in t[0] or "Screenshot" in t[0] for t in a["textos"]) and not any(t[5] for t in a["textos"]), a["textos"])
    n = [b[0] for b in a["botoes"]]; an = next((x for x in n if "nota" in x.lower()), None); confere("Anotar está lá, com o menu do arquivo, e é o destaque", an is not None and any("opç" in x.lower() for x in n) and a["principais"] == [an], f"{n} {a['principais']}")
    clicar(*botao(a, an)); time.sleep(6); j = janelas_de("spectacle"); log("janelas do Spectacle:", j); foto("cap-2-anotar", 0.1); confere("Anotar abre o Spectacle uma vez", len(j) == 1, j); vm("pkill -x spectacle", mostra=False); time.sleep(2); folga(); limpar_()
def captura_arquivos():
    envia("Spectacle", "Região em pé", "alta.png salva em Imagens.", [("1", "Anotar")], URL_("alta.png"), icone="spectacle"); a = aviso("Região"); time.sleep(1); a = aviso("Região"); F("cap-3-alta"); inteiro(a, rot="em pé")
    m = botao(a, next(x for x in [b[0] for b in a["botoes"]] if "opç" in x.lower())); clicar(*m); time.sleep(1.2); F("cap-4-menu", 0.1, (1700, 700, 2560, 1440)); log("menu:", consulta('for (const w of workspace.windowList()) if (w.popupWindow) SAI(w.width + "×" + w.height);')); teclas("esc"); time.sleep(0.6); x = aviso("Região"); confere("o menu do arquivo abre e o aviso continua", x is not None); folga(); limpar_()
    i = envia("Spectacle", "Clique na imagem", "ampla.png", [("1", "Anotar")], URL_("ampla.png"), icone="spectacle"); time.sleep(1); a = aviso("Clique"); x = inteiro(a, rot="ampla com ação"); clicar(x[2] + x[4] // 2, x[3] + x[5] // 2); time.sleep(11); j = consulta("for (const w of workspace.windowList()) if (w.normalWindow) SAI(w.resourceClass);"); log("janelas:", consulta("for (const w of workspace.windowList()) if (w.normalWindow) SAI(w.resourceClass + ' ' + w.caption);"), vm("LC_ALL=C xdg-mime query default image/png; pgrep -a gwenview; journalctl --user -b --no-pager -o cat | grep -a -i gwenview | tail -n 4", mostra=False)[1]); confere("clicar na imagem abre o arquivo uma vez, sem chamar a ação", len(j) == 1 and de(i, None, "ActionInvoked") == [], f"{j} {de(i)}"); teclas("esc"); vm("pkill gwenview", mostra=False); folga(); limpar_()
    envia("Spectacle", "Arquivo que não existe", "nao-existe.png salva em Imagens.", [("1", "Anotar")], URL_("nao-existe.png"), icone="spectacle"); time.sleep(0.6); a = aviso("Arquivo que"); F("cap-5-sumiu"); confere("arquivo indisponível: diz que não encontrou e mantém as ações", texto(a, "não encontrado") and botao(a, "Anotar"), a["textos"]); limpar_()
    L = "/home/teste/quadros/uma-pasta-com-um-nome-bem-comprido/outra-pasta-dentro-dela/Captura_de_tela_com_um_nome_realmente_longo_20261229_181305.png"; vm(f"mkdir -p {shlex.quote(os.path.dirname(L))}; cp ~/quadros/ampla.png {shlex.quote(L)}", mostra=False)
    envia("Spectacle", "Caminho longo", "Salva em " + L, [("1", "Anotar")], URL_(L), icone="spectacle"); time.sleep(1); a = aviso("Caminho"); F("cap-6-longo"); inteiro(a, rot="caminho longo"); confere("o caminho longo quebra a linha e aparece inteiro", not any(t[5] for t in a["textos"]) and all(t[1] + t[3] <= a["x"] + a["w"] for t in a["textos"]), a["textos"]); limpar_()
def imagens_():
    """a página do Firefox e as imagens recebidas"""
    fx_preparar(); vm("cat >> ~/ff/user.js <<'J'\nuser_pref(\"permissions.default.desktop-notification\", 1);\nuser_pref(\"dom.securecontext.allowlist\", \"10.0.2.2\");\nJ", mostra=False); limpar_()
    for q, t in (("pessoa", "Mãe"), ("canal", "Serra Filmes"), ("simples", "Só texto")):
        abrir(f"firefox --profile /home/teste/ff --new-window 'http://10.0.2.2:8099/aviso.html?q={q}'"); a = None
        for _ in range(25):
            time.sleep(1); a = aviso(t)
            if a: break
        folga(); a = aviso(t); F(f"img-1-firefox-{q}", 0.3); log(q, a)
        if not a: confere(f"Firefox · {q}: avisou", False); continue
        im = [x for x in a["imagens"] if x[0] > 0]
        if q == "simples": confere("Firefox · só texto: sem vão de imagem", not im and a["h"] < 125, f"{im} {a['h']}")
        else: confere(f"Firefox · {q}: a imagem recebida é da mensagem, e o ícone do Firefox fica na origem", bool(im) and "Firefox" in a["app"] and im[-1][2] > a["x"] + a["w"] // 2, im); inteiro(a, rot=f"Firefox · {q}")
        if q == "pessoa": x = texto(a, "Mensagem de voz"); clicar(x[1] + 30, x[2] + x[4] // 2); time.sleep(1.5); j = janelas_de("firefox"); log("avisos depois do clique:", [x["titulo"] for x in avisos()]); time.sleep(2); j = janelas_de("firefox"); confere("clicar no aviso chega à página uma vez", any("Cliques 1" in y for y in j), j); folga()
        fx_fim(); limpar_()
    for n, prop in (("ampla", 1280 / 720), ("muito-larga", 1800 / 420), ("pequena", 120 / 68), ("alta", 600 / 1120)):
        envia("Serra Filmes", f"Quadro {n}", "Imagem que veio como arquivo local", hints=URL_(n + ".png"), icone="firefox"); time.sleep(1); a = aviso("Quadro"); F(f"img-2-arquivo-{n}"); x = inteiro(a, prop, n); log(n, "na tela:", x[4], "×", x[5]); n == "pequena" and confere("a imagem pequena não é ampliada além do original", 0 < x[4] <= 120, x); limpar_()
    
    for n in ("rosto", "ampla"): envia("Conversas", f"Recebida {n}", "Imagem recebida na mensagem", hints={"image-path": ("s", f"/home/teste/quadros/{n}.png")}, icone="internet-mail"); a = aviso("Recebida"); F(f"img-3-recebida-{n}"); log(n, a["imagens"], a["h"]); limpar_()
def texto_():
    """só texto, texto longo, resposta e o destino de cada aviso no histórico"""
    folga(); limpar_(); envia("OneDrive", "Sincronização concluída", "Todos os arquivos estão atualizados.", icone="folder-cloud"); a = aviso("Sincron"); F("txt-1-simples"); confere("só texto: sem vão de imagem, perto dos 96 da referência", 86 <= a["h"] <= 112 and not a["imagens"], a["h"]); limpar_()
    envia("OneDrive", "Texto longo", "Uma linha comprida de teste, para ver onde o aviso para de crescer. " * 14, icone="folder-cloud"); a = aviso("Texto longo"); F("txt-2-longo"); clicar(a["x"] + 120, a["y"] + 40, "right") if 0 else None; mover(a["x"] + 150, a["y"] + 120); [qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "wheel-down"}}]}}) for _ in range(30) for d in (True, False)]; F("txt-3-longo-rolado", 0.6); q, x = igual("txt-2-longo", "txt-3-longo-rolado", (99, 300, 465, 640), 60); confere("texto longo: tem altura limitada e a roda leva ao resto", a["h"] < 260 and q > 400, f"{a['h']} {x}"); folga(); limpar_()
    envia("OneDrive", "Com formatação", "Parte em <b>negrito</b> e um <a href='file:///home/teste'>endereço</a> &amp; sinais", icone="folder-cloud"); F("txt-4-formatado"); limpar_()
    # resposta: quem recebe é só o vigia de sinais
    i = envia("Conversas", "Mãe", "Você chega que horas?", [("inline-reply", "Responder"), ("lida", "Marcar como lida")], t=30000, icone="internet-mail"); a = aviso("Mãe"); F("txt-5-responder"); confere("antes do clique, o aviso não tem o foco", not a["ativa"] and not any(g[4] for g in janelas_a()), a["ativa"]); clicar(*botao(a, "Responder")); time.sleep(0.8); teclas("a", "t", "e", "spc", "j", "a", pausa=0.08); a = aviso("Mãe"); F("txt-6-escrevendo"); log(a); time.sleep(1); teclas("ret"); time.sleep(0.9); s = de(i); confere("a resposta sai uma vez, com o texto digitado", [x for x in s if x[0] == "NotificationReplied"] == [("NotificationReplied", "ate ja")] and not [x for x in s if x[0] == "ActionInvoked"], s); folga(); limpar_()
    i = envia("Conversas", "Desistir", "Esc volta aos botões", [("inline-reply", "Responder")], t=30000); a = aviso("Desistir"); log("única ação de resposta:", a["botoes"]); x = next((t for t in a["textos"] if "resposta" in t[0].lower() or "reply" in t[0].lower()), None); clicar(*(meio_(x) if x else botao(a, "Responder"))); time.sleep(0.6); teclas("o", "i", pausa=0.08); teclas("esc"); time.sleep(0.6); a = aviso("Desistir"); F("txt-7-desistiu"); confere("Esc desiste sem fechar o aviso nem enviar", a is not None and not [x for x in de(i) if x[0] == "NotificationReplied"], f"{a is not None} {de(i)}"); v = [t[0].strip() for t in a["textos"]]; confere("e o texto digitado não ficou no campo", "oi" not in v and a["ativa"] in (True, False), v); folga(); limpar_()
    # destino: expirar vai para o histórico; fechar não; limpar esvazia
    p = abrir_h(); log("botões do cabeçalho:", [t[0] for t in p["textos"]][:14]); fechar_h()
    envia("Agenda", "Este expira", "vai para o histórico", t=2500, icone="office-calendar"); time.sleep(4.5); envia("Agenda", "Este é fechado", "não vai", icone="office-calendar"); a = aviso("Este é"); clicar(*botao(a, next(b[0] for b in a["botoes"] if b[0] in ("Fechar", "Close")))); time.sleep(0.8); folga(); p = abrir_h(); F("txt-8-destino", cx=ALTO); confere("expirado fica no histórico; o fechado sai, como no Plasma", texto(p, "Este expira") is not None and texto(p, "Este é fechado") is None, [t[0] for t in p["textos"]])
    q = texto(p, "Este expira"); b = [x for x in p["botoes"] if x[0] in ("Fechar", "Close")]; b.sort(key=lambda x: abs(x[2] - q[2])); clicar(*meio_(b[0])); time.sleep(0.9); p = painel(); confere("fechar a única entrada tira a entrada", texto(p, "Este expira") is None, [t[0] for t in p["textos"]]); fechar_h()
    for k in range(4): envia("Agenda", f"Compromisso {k + 1}", "para o grupo", t=1500, icone="office-calendar")
    for k in range(2): envia("Conversas", f"Recado {k + 1}", "outro grupo", t=1500, icone="internet-mail")
    time.sleep(4); p = abrir_h(); F("txt-9-grupos", cx=ALTO); log("alturas:", p["h"], p["util"], [t[0] for t in p["textos"]]); mais = next((t for t in p["textos"] if "ostrar" in t[0] or "Show" in t[0]), None)
    if mais: clicar(*meio_(mais)); time.sleep(1); p2 = painel(); F("txt-10-expandido", cx=ALTO); confere("expandir o grupo mostra o resto, com o nosso conteúdo", len([t for t in p2["textos"] if "Compromisso" in t[0]]) == 4 and p2["vestidos"] > p["vestidos"], f"{p['vestidos']} {p2['vestidos']}")
    else: log("sem o botão de expandir:", [t[0] for t in p["textos"]])
    p = painel(); l = next((t for t in p["textos"] if "impar" in t[0]), None); np_ = [t for t in p["textos"] if "perturb" in t[0].lower()]; confere("o acesso ao Não perturbe segue no cabeçalho", bool(np_), np_)
    if np_: clicar(*meio_(np_[0])); time.sleep(1.2); F("txt-11-nao-perturbe", 0.1, (1700, 0, 2560, 900)); log("menu:", consulta('for (const w of workspace.windowList()) if (w.popupWindow) SAI(w.width + "×" + w.height + " " + w.caption);'), sonda("medidas")); teclas("esc"); time.sleep(0.8); p = abrir_h(); l = next((t for t in p["textos"] if "impar" in t[0]), None)
    if l: clicar(*meio_(l)); time.sleep(1.5); p = abrir_h(); F("txt-12-vazio", cx=ALTO); confere("limpar esvazia, e o estado vazio aparece", p["vestidos"] == 0 and any("Sem notifica" in t[0] for t in p["textos"]), [t[0] for t in p["textos"]])
    else: confere("achei o botão de limpar", False, [t[0] for t in p["textos"]])
    if "true" in sonda("medidas"): nao_perturbe()
    fechar_h()
def igualdade_():
    """o que é regra do Plasma: a mesma sequência com a prova e sem ela"""
    R = {}
    for rot in ("com", "sem"):
        prova3("ativar" if rot == "com" else "voltar"); r = R[rot] = {}
        def zera(): limpar_(); p = abrir_h(); l = next((t for t in p["textos"] if "impar" in t[0]), None); l and clicar(*meio_(l)); time.sleep(0.5); fechar_h(); folga()
        tit = lambda p: [t[0].strip() for t in p["textos"] if re.match("Compromisso|Recado|Mostrar", t[0])]
        zera()
        for k in range(4): envia("Agenda", f"Compromisso {k + 1}", "para o grupo", t=1500, icone="office-calendar")
        for k in range(2): envia("Conversas", f"Recado {k + 1}", "outro grupo", t=1500, icone="internet-mail")
        time.sleep(4); p = abrir_h(); F(f"igu-{rot}-grupos", cx=ALTO); r["grupos"] = tit(p); m = next((t for t in p["textos"] if "Mostrar" in t[0]), None)
        if m: clicar(*meio_(m)); time.sleep(1); r["expandido"] = tit(painel()); F(f"igu-{rot}-expandido", cx=ALTO)
        # a ação padrão: onde o clique vale
        for onde_, alvo in (("título", "Padrão"), ("mensagem", "clique aqui"), ("vazio", None)):
            i = envia("Mensagens", f"Padrão {onde_}", "clique aqui", [("default", "Abrir")], icone="internet-mail"); x = aviso("Padrão"); t = texto(x, alvo) if alvo else None; clicar(*((t[1] + 20, t[2] + t[4] // 2) if t else (x["x"] + x["w"] // 2 + 40, x["y"] + x["h"] - 28))); time.sleep(0.9); r["padrão · " + onde_] = [y for _, y in de(i)]; r["fecha · " + onde_] = aviso("Padrão") is None; folga(); limpar_()
        zera(); envia("Agenda", "Compromisso único", "só um", t=900, icone="office-calendar"); time.sleep(2.2); p = abrir_h(); q = texto(p, "Compromisso único"); l = [(abs(x[2] - q[2]), meio_(x)) for x in p["botoes"] + p["textos"] if x[0] == "Fechar"]
        if l: clicar(*min(l)[1])
        else: log("sem botão de fechar:", [t[0] for t in p["textos"]])
        time.sleep(1.2); p = painel(); F(f"igu-{rot}-ultima", cx=ALTO); r["depois da última"] = [p["qual"], p["vis"]]; fechar_h(); V = "org.kde.plasma.volume"; L = []
        for k in (V, V, NOTI, V): sonda("abrir", k); time.sleep(1.4); L.append(painel()["h"]) if k == V else None
        r["alturas do Volume"] = L; fechar_h(); log(rot, r)
    for k in R["sem"]: confere(f"igual ao Plasma: {k}", R["com"].get(k) == R["sem"][k], f"{R['com'].get(k)} | {R['sem'][k]}")
    prova3("ativar")
def expandir_():
    """abrir e recolher um grupo no histórico, com a prova e sem ela"""
    R = {}
    for rot in ("com", "sem"):
        prova3("ativar" if rot == "com" else "voltar"); limpar_(); p = abrir_h(); l = next((t for t in p["textos"] if "impar" in t[0]), None); l and clicar(*meio_(l)); time.sleep(0.5); fechar_h(); folga(); r = R[rot] = []
        for k in range(5): envia("Agenda", f"Compromisso {k + 1}", "para o grupo", t=700, icone="office-calendar"); time.sleep(1.4)
        tit = lambda p: [t[0].strip() for t in p["textos"] if re.match("Compromisso|Mostrar", t[0])]
        p = abrir_h(); r.append(tit(p)); F(f"exp-{rot}-1", cx=ALTO)
        # o botão "Mostrar mais" não aparece neste caso nem no Plasma (visto na rodada anterior); o caminho pelo teclado é o mesmo comando
        V_ = [0]
        for n, q in ((2, "right"), (3, "left")):
            teclas("down", "down", q); time.sleep(1.2); p = painel(); r.append(tit(p)); F(f"exp-{rot}-{n}", cx=ALTO); V_[0] = max(V_[0], p["vestidos"]); log(rot, n, r[-1], "altura", p["h"], "vestidos", p["vestidos"])
            m = next((t for t in p["textos"] if "Mostrar" in t[0]), None)
            if m and q == "right": clicar(*meio_(m)); time.sleep(1.2); p = painel(); r.append(tit(p)); log(rot, "pelo botão:", r[-1]); teclas("down", "down", "right"); time.sleep(1)
        if rot == "com": confere("as entradas que aparecem ao abrir o grupo vêm vestidas", len(r) > 1 and len(r[1]) >= 5 and V_[0] >= 6, r)
        fechar_h()
    confere("abrir e recolher o grupo: igual ao Plasma", R["com"] == R["sem"], R); prova3("ativar")
def critico_():
    """o aviso crítico ao lado de um comum, nos dois temas, e a mesma foto sem cor"""
    for t in ("escuro", "claro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); acento(CORES4["dourado"]); folga(); limpar_()
        envia("Sistema", "Disco quase cheio", "Restam 2 GB na pasta do usuário.", [("abrir", "Abrir"), ("depois", "Depois")], {"urgency": ("y", 2)}, t=0, icone="drive-harddisk"); envia("Agenda", "Reunião às 15h", "Sala da varanda", t=20000, icone="office-calendar"); time.sleep(0.6); A = avisos(); F(f"cri-{t}", 0.3); im = abrir_img(f"cri-{t}"); im.convert("L").convert("RGB").save(f"previa/r07-7-cri-{t}-cinza.png"); log(t, [(x["titulo"], x["h"], x["tempo"]) for x in A])
        prova3("voltar"); limpar_(); envia("Sistema", "Disco quase cheio", "Restam 2 GB na pasta do usuário.", [("abrir", "Abrir"), ("depois", "Depois")], {"urgency": ("y", 2)}, t=0, icone="drive-harddisk"); envia("Agenda", "Reunião às 15h", "Sala da varanda", t=20000, icone="office-calendar"); F(f"cri-{t}-nativo", 1); prova3("ativar"); limpar_()
    tema("escuro")
def puxar(a, b, cancela=False):
    """aperta, anda aos poucos e solta; com cancela, Esc antes de soltar"""
    ev = lambda d: qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}})
    mover(*a); time.sleep(0.5); ev(True); time.sleep(0.25)
    for k in range(1, 26): mover(round(a[0] + (b[0] - a[0]) * k / 25), round(a[1] + (b[1] - a[1]) * k / 25)); time.sleep(0.06)
    time.sleep(0.8); foto("arr-no-ar", 0.05)
    if cancela: teclas("esc"); time.sleep(0.6)
    ev(False); time.sleep(1.5)
FOTO_ = "Uma fotografia da serra com um nome bem comprido de propósito, para ver onde ele quebra.png"
def arraste_():
    """o arquivo de uma cópia concluída: clicar, arrastar, desistir, menu, e o mesmo no histórico. O Plasma e a candidata, com o mesmo arquivo"""
    exec(open(os.path.join(AQ3, "..", "r07-3", "copia.py")).read(), globals()); vm(f"mkdir -p ~/alvo; sudo rm -f /mnt/lento/arquivo-de-teste.bin; (cat ~/quadros/ampla.png; head -c 50000000 /dev/urandom) > /tmp/f.png; sudo cp /tmp/f.png '/mnt/lento/{FOTO_}'; sudo chmod a+r /mnt/lento/*; ls -l /mnt/lento"); time.sleep(2); janela("lento", "workspace.activeWindow = w;"); clicar(900, 1120); teclas("ctrl+a", "ctrl+c"); time.sleep(1.5); parado()
    abrir("dolphin --new-window /home/teste/alvo"); time.sleep(6); janela("alvo", f"w.frameGeometry = {G('200, 120, 800, 500')};")
    la = lambda d: [x for x in vm(f"ls -A ~/{d}", mostra=False)[1].splitlines() if x]; visor = lambda: janelas_de("gwenview"); menu = lambda: consulta('for (const w of workspace.windowList()) if (w.popupWindow) SAI(w.width + "×" + w.height);')
    def copia_uma():
        vm("rm -f ~/alvo/*; pkill gwenview", mostra=False); limpar_(); copiar()
        for _ in range(60):
            time.sleep(1); a = next((x for x in avisos() if "oncl" in " ".join(t[0] for t in x["textos"]) or "inished" in " ".join(t[0] for t in x["textos"])), None)
            if a: break
        mover(2300, 1300); time.sleep(1.5); return next((x for x in avisos() if "opia" in x["titulo"]), None)
    centro = lambda d: (d[1] + d[3] // 2, d[2] + d[4] // 2)
    for rot in ("com", "sem"):
        prova3("ativar" if rot == "com" else "voltar"); r = RA[rot] = {}; a = copia_uma(); F(f"arr-{rot}-1-concluida")
        if not a: confere(f"{rot}: a cópia concluída avisou", False); continue
        log(rot, a); r["superfície no aviso"] = len(a["arrasta"])
        if not a["arrasta"]: continue
        d = a["arrasta"][0]
        if rot == "com": x = texto(a, "fotografia"); confere("o ícone fica à direita do texto, sem encostar, e o nome longo aparece inteiro", x is not None and d[1] >= x[1] + x[3] + 8 and not any(t[5] for t in a["textos"]) and d[1] + d[3] <= a["x"] + a["w"] - 10, f"{x} {d}"); log("destaque:", a["principais"])
        puxar(centro(d), (600, 420), True); r["desistir com Esc: menu, no destino, visor"] = [bool(menu()), len(la("alvo")), len(visor())]; teclas("esc"); mover(2300, 1300); time.sleep(1); a = next((x for x in avisos() if "opia" in x["titulo"]), None); r["o aviso continua depois de desistir"] = a is not None
        if a is None: a = copia_uma()
        puxar(centro(a["arrasta"][0]), (600, 420)); foto(f"arr-{rot}-2-solto", 0.1); m = menu(); r["menu ao soltar"] = bool(m)
        if m: teclas("down", "down", "ret"); time.sleep(4)
        r["copiado: no destino, na origem, visor"] = [la("alvo") == [FOTO_], la("copias") == [FOTO_], len(visor())]; teclas("esc"); folga()
        p = abrir_h(); r["superfície no histórico"] = len(p["arrasta"]); F(f"arr-{rot}-3-historico", cx=ALTO)
        if p["arrasta"]: vm("rm -f ~/alvo/*", mostra=False); puxar(centro(p["arrasta"][0]), (600, 420)); m = menu(); foto(f"arr-{rot}-4-solto-historico", 0.1); (teclas("down", "down", "ret"), time.sleep(4)) if m else None; r["do histórico: menu, no destino, visor"] = [bool(m), la("alvo") == [FOTO_], len(visor())]; teclas("esc")
        p = abrir_h(); d = p["arrasta"]
        if d: clicar(*centro(d[0])); time.sleep(9); r["clique no histórico: janelas"] = len(visor())
        vm("pkill gwenview", mostra=False); fechar_h(); a = copia_uma()
        if a and a["arrasta"]: clicar(*centro(a["arrasta"][0]), "right"); time.sleep(1); r["botão direito: menu"] = bool(menu()); foto(f"arr-{rot}-5-menu", 0.1); teclas("esc"); time.sleep(0.6); mover(2300, 1300); time.sleep(0.5); a = next((x for x in avisos() if "opia" in x["titulo"]), None)
        if a and a["arrasta"]: clicar(*centro(a["arrasta"][0])); time.sleep(9); r["clique no aviso: janelas"] = len(visor())
        vm("pkill gwenview; rm -f ~/copias/*", mostra=False); limpar_(); log(rot, r)
    for k in RA["sem"]: confere(f"arquivo concluído, igual ao Plasma: {k}", RA["com"].get(k) == RA["sem"][k], f"{RA['com'].get(k)} | {RA['sem'][k]}")
    c = RA["com"]; confere("clique abre uma vez, no aviso e no histórico", c.get("clique no aviso: janelas") == 1 and c.get("clique no histórico: janelas") == 1, c); confere("arrastar deixa uma cópia e não abre nada; desistir não faz nada", c.get("copiado: no destino, na origem, visor") == [True, True, 0] and c.get("desistir com Esc: menu, no destino, visor") == [False, 0, 0], c)
    prova3("ativar"); vm("pkill dolphin; pkill dolphin", mostra=False)
def dolphins(de_novo=False):
    """as duas janelas da cópia abertas e o arquivo na área de transferência"""
    if "copiar" not in globals(): exec(open(os.path.join(AQ3, "..", "r07-3", "copia.py")).read(), globals()); return
    l = " ".join(janelas_de("dolphin"))
    if "lento" in l and "copias" in l and not de_novo: return
    vm("pkill dolphin; pkill dolphin", mostra=False); time.sleep(2); abrir("dolphin --new-window /mnt/lento"); time.sleep(6); abrir("dolphin --new-window /home/teste/copias"); time.sleep(6); janela("lento", f"w.frameGeometry = {G('200, 700, 800, 500')};"); janela("copias", f"w.frameGeometry = {G('1050, 700, 800, 500')};"); janela("lento", "workspace.activeWindow = w;"); clicar(900, 1120); teclas("ctrl+a", "ctrl+c"); time.sleep(1.5); parado()
def ritmo(mb):
    """o disco de teste mais lento, para a cópia durar o ensaio inteiro, ou solto, para ela acabar logo"""
    vm("n=$(cut -d' ' -f1 /sys/fs/cgroup/user.slice/io.max | head -n 1); echo \"$n rbps=%d\" | sudo tee /sys/fs/cgroup/user.slice/io.max" % (mb * 1000000), mostra=False)
def acabar(): ritmo(60); esperar_copia(); time.sleep(2.5); ritmo(6)
def estados_(n, passo=0.4):
    """o que a tarefa mostra, quadro a quadro: Pausar ou Continuar, e a porcentagem"""
    r = []; t0 = time.time()
    for _ in range(n):
        a = tarefa_(); nomes = [b[0].strip() for b in a["botoes"] + a["textos"]] if a else []; r.append((round(time.time() - t0, 1), next((q for q in ("Continuar", "Pausar") if q in nomes), "?"), pct(a) if a else -1)); time.sleep(passo)
    return r
def pct(o): return next((int(t[0][:-1]) for t in o["textos"] if re.fullmatch(r"\d+%", t[0])), -1)
def tarefa_(): return next((x for x in avisos() if "opia" in x["titulo"]), None)
def minimizar_():
    """minimizar recolhe só o aviso: no histórico, a mesma tarefa anda, para e continua. Mostrar detalhes não esconde nada"""
    dolphins()
    limpar_(); ritmo(3); copiar(); time.sleep(5); folga(); a = tarefa_(); F("min-1-compacta"); h0 = a["h"]; n = [b[0] for b in a["botoes"]]; confere("um traço de Minimizar em cima e uma seta só, a de Mostrar detalhes", n.count("Minimizar") == 1 and n.count("Mostrar detalhes") == 1 and "Detalhes" not in n, n); mover(*botao(a, "Minimizar")); time.sleep(1.2); F("min-2-dica", 0.1)
    clicar(*botao(a, "Mostrar detalhes")); time.sleep(0.8); a = tarefa_(); confere("mostrar detalhes mantém o aviso", a is not None and a["h"] > h0 + 25 and botao(a, "Ocultar detalhes") is not None, a and a["h"]); clicar(*botao(a, "Ocultar detalhes")); time.sleep(0.8); a = tarefa_(); confere("ocultar também, na mesma altura de antes", a is not None and a["h"] == h0 and botao(a, "Mostrar detalhes") is not None, a and a["h"])
    p0 = pct(a); clicar(*botao(a, "Minimizar")); time.sleep(1.2); confere("minimizar recolhe o aviso", tarefa_() is None); folga(); p = abrir_h(); p1 = pct(p); F("min-3-historico", 0.2, ALTO); time.sleep(4); p2 = pct(painel()); confere("no histórico, a mesma tarefa continua andando", p2 > p1 >= p0 >= 0 and sum(bool(re.fullmatch(r"\d+%", t[0])) for t in p["textos"]) == 1, f"{p0} → {p1} → {p2}")
    clicar(*botao(painel(), "Pausar")); time.sleep(2); p3 = pct(painel()); time.sleep(4); p = painel(); p4 = pct(p); clicar(*botao(p, "Continuar")); time.sleep(5); p5 = pct(painel()); confere("e pode ser pausada e retomada por ali", p3 == p4 < p5, f"{p3} {p4} → {p5}"); p = painel(); b = botao(p, "Restaurar"); log("restaurar:", [x[0] for x in p["botoes"]])
    if b: clicar(*b); time.sleep(1.5); a = tarefa_(); F("min-4-de-volta"); confere("restaurar traz o aviso de volta, na mesma tarefa", a is not None and pct(a) >= p5, a and pct(a))
    fechar_h(); nao_perturbe(); topo_sinal("min-5-np-andando"); s1 = sonda("sinal"); acabar(); topo_sinal("min-6-np-concluida"); s2 = sonda("sinal"); log("Não perturbe com a cópia:", s1, "·", s2, [x["titulo"] for x in avisos()]); confere("com Não perturbe, a tarefa segue no topo, e o indicador dele volta quando ela acaba", "Copiando" in s1 and "Copiando" not in s2 and "notifications-disabled" in s2, s2); nao_perturbe(); time.sleep(1); limpar_()
def grafico_():
    """o gráfico de velocidade do Plasma dentro dos detalhes: altura, custo e o cartão compacto"""
    dolphins()
    gasto = lambda n=8: int(vm(f"p=$(systemctl --user show -p MainPID --value plasma-plasmashell.service); a=$(awk '{{print $14+$15}}' /proc/$p/stat); sleep {n}; b=$(awk '{{print $14+$15}}' /proc/$p/stat); echo $(( (b-a)*10/{n} ))", 60, False)[1].split()[-1]); T = {}
    for rot in ("com", "sem"):
        prova3("ativar" if rot == "com" else "voltar"); limpar_(); ritmo(3); copiar(); time.sleep(3); folga(); a = tarefa_(); h0 = a["h"]; F(f"gfc-{rot}-1-fechado"); g0 = a["graficos"]; c0 = gasto(); b = botao(a, "Mostrar detalhes") if rot == "com" else meio_(texto(a, "Detalhes")); clicar(*b); time.sleep(0.6); folga(); H = []; time.sleep(1); F(f"gfc-{rot}-2-aberto")
        for _ in range(6): H.append(tarefa_()["h"]); time.sleep(0.5)
        c1 = gasto(); F(f"gfc-{rot}-3-aberto-depois"); a = tarefa_(); g1 = a["graficos"]; H.append(a["h"]); T[rot] = (c0, c1); log(rot, "fechado, aberto (ms de processador por segundo):", c0, c1, "alturas:", h0, H, "gráficos:", g0, g1)
        alvo = lambda q: meio_(next(b for b in tarefa_()["botoes" if rot == "com" else "textos"] if b[0].strip() == q))      # o texto da dica tem o mesmo nome e fica em outro lugar
        for k_ in (1, 2):
            clicar(*alvo("Pausar")); E1 = estados_(12); log(rot, "com os detalhes abertos, depois de Pausar:", E1)
            if E1[-1][1] == "Continuar": clicar(*alvo("Continuar")); E2 = estados_(12); log(rot, "depois de Continuar:", E2); confere(f"{rot}: pausa e continua com os detalhes abertos ({k_})", E2[-1][1] == "Pausar" and (rot == "sem" or E2[-1][2] > E1[-1][2]), f"{E1[-1]} {E2[-1]}")      # o do Plasma não escreve a porcentagem com os detalhes abertos
        folga(); F(f"gfc-{rot}-5-depois-da-pausa"); a = tarefa_()
        if rot == "com": confere("fechado não há gráfico; aberto há um, sem pular de altura", g0 == 0 and g1 == 1 and len(set(H)) == 1, f"{g0} {g1} {H}"); clicar(*botao(a, "Ocultar detalhes")); time.sleep(0.8); a = tarefa_(); confere("fechar volta ao cartão de antes, sem gráfico", a["h"] == h0 and a["graficos"] == 0, f"{h0} {a['h']} {a['graficos']}")
        folga(); p = abrir_h(); q = botao(p, "Mostrar detalhes") if rot == "com" else None
        if q: clicar(*q); time.sleep(1); p = painel(); F("gfc-com-4-historico", 0.1, ALTO); confere("no histórico, os detalhes ficam só com o número", p["graficos"] == 0 and any("/s" in t[0] for t in p["textos"]), p["graficos"])
        fechar_h(); acabar(); limpar_()
    log("CUSTO", T); confere("fechado, o gráfico não custa mais que o do Plasma", T["com"][0] <= T["sem"][0] + 40, T); prova3("ativar")
def custo_():
    """o cartão fechado com o gráfico à espera e sem gráfico nenhum, um de cada vez, com a mesma cópia"""
    dolphins(); T = {"com o gráfico": [], "sem o gráfico": [], "do Plasma": []}; vm(f"cp -r {D3} ~/inteiro; mkdir -p ~/variante && curl -fsS http://10.0.2.2:8099/faltas/grafico.tar | tar -x -C ~/variante", mostra=False)
    gasto = lambda n=20: round(int(vm(f"p=$(systemctl --user show -p MainPID --value plasma-plasmashell.service); a=$(awk '{{print $14+$15}}' /proc/$p/stat); sleep {n}; b=$(awk '{{print $14+$15}}' /proc/$p/stat); echo $((b-a))", 60, False)[1].split()[-1]) * 10 / n, 1)
    for volta in range(3):
        for rot, de_onde in (("com o gráfico", "inteiro"), ("sem o gráfico", "variante/avisos"), ("do Plasma", "inteiro")):
            vm(f"systemctl --user stop plasma-plasmashell.service; sudo rm -rf {D3}; sudo cp -r ~/{de_onde} {D3}", mostra=False); ui("serraos-pure-glass avisos " + ("voltar" if rot == "do Plasma" else "ativar"), mostra=False); reabrir(); monitorar(); dolphins(True); limpar_(); ritmo(6); copiar(); time.sleep(8); folga(); a = tarefa_(); T[rot].append(gasto()); log(rot, T[rot][-1], a and (a["vestidos"], a["h"], a["graficos"])); acabar(); limpar_()
    log("CUSTO FECHADO (ms de processador por segundo):", T); m = {k: sorted(v)[1] for k, v in T.items()}; confere("fechado, o gráfico à espera não pesa", m["com o gráfico"] <= m["sem o gráfico"] + 8, m); DESDE[0] = "sim"
def faltas2_():
    """sem o gráfico ou sem o ícone do Plasma: o resto do aviso continua"""
    dolphins()
    for n in ("grafico", "icone"):
        vm(f"systemctl --user stop plasma-plasmashell.service; cd ~ && rm -rf variante && mkdir variante && curl -fsS http://10.0.2.2:8099/faltas/{n}.tar | tar -x -C variante && sudo rm -rf {D3} && sudo cp -r variante/avisos {D3}", mostra=False); reabrir(); monitorar(); dolphins(True); limpar_(); copiar(); time.sleep(6); folga(); a = tarefa_(); ok = a is not None and a["vestidos"] == 1; clicar(*botao(a, "Mostrar detalhes")); time.sleep(1); a = tarefa_(); F(f"fa2-{n}-detalhes"); log(n, a["h"], a["graficos"]); confere(f"sem {n}: aviso vestido e detalhes com o número", ok and any("/s" in t[0] for t in a["textos"]) and (n != "grafico" or a["graficos"] == 0 and a["h"] < 260), f"{a['h']} {a['graficos']}")
        esperar_copia(); time.sleep(2.5); a = tarefa_(); F(f"fa2-{n}-concluida"); confere(f"sem {n}: a tarefa concluída segue com o botão de abrir", a is not None and a["principais"] != [] and (n != "icone" or not a["arrasta"]), a and (a["principais"], a["arrasta"])); limpar_()
    DESDE[0] = "sim"
RA = {}
def voltinha(onde_, n, k="tab"):
    r = []
    for _ in range(n):
        teclas(k, pausa=0.1); f = js(sonda("foco", *onde_)); r.append(f)
    return r
def ciclo(L):
    """a primeira volta do Tab, até um controle se repetir"""
    r = []
    for x in L:
        if x and x[0] != "nenhum":
            if any(y[-4:] == x[-4:] for y in r): break
            r.append(x)
    return r
def teclado_():
    """Tab e Shift+Tab no histórico com uma cópia em andamento, e num aviso flutuante sozinho"""
    dolphins()
    TF = {}
    for rot in ("com", "sem"):
        prova3("ativar" if rot == "com" else "voltar"); limpar_(); p = abrir_h(); l = next((t for t in p["textos"] if "impar" in t[0]), None); l and clicar(*meio_(l)); fechar_h(); i = envia("Agenda", "Reunião às 15h", "Sala da varanda", [("ver", "Ver"), ("adiar", "Adiar"), ("depois", "Depois")], t=700, icone="office-calendar"); time.sleep(1.5); ritmo(1.5); copiar(); janela("lento", "w.minimized = true;"); janela("copias", "w.minimized = true;"); time.sleep(4); folga(); abrir_h(); L = voltinha((), 13); [log(rot, "tab", k + 1, x) for k, x in enumerate(L)]
        def ir(q):
            """do começo: no fim da lista o próprio Plasma prende o Tab entre o último botão e o Não perturbe"""
            fechar_h(); abrir_h()
            for tecla_, n in (("tab", 14), ("shift+tab", 14), ("tab", 14)):
                for _ in range(n):
                    teclas(tecla_, pausa=0.1); f = js(sonda("foco"))
                    if f and f[1] == q: return True
                if tecla_ == "tab" and f and f[1] == "Não perturbe": teclas("tab", pausa=0.1)
            log("não cheguei a", q); return False
        ir("Depois"); B = voltinha((), 6, "shift+tab"); [log(rot, "volta do último", k + 1, x) for k, x in enumerate(B)]; ir("Não perturbe"); N3 = voltinha((), 4, "shift+tab"); log(rot, "volta do Não perturbe:", [x[1] for x in N3]); VN = globals().setdefault("VN_", {}); VN[rot] = [x[1] for x in N3]
        if rot == "com":
            C = ciclo(L); nomes = [x[1] for x in C]; quer = ("Mostrar detalhes", "Pausar", "Cancelar", "Ver", "Adiar", "Depois"); confere("Tab alcança cada ação, com foco visível", all(q in nomes for q in quer) and all(x[2] for x in C if x[1] in quer), nomes)
            N_ = [x for x in C if x[0].startswith("Botao")]; confere("em cada linha, da esquerda para a direita", all(b[-4] > a_[-4] for a_, b in zip(N_, N_[1:]) if abs((a_[-3] + a_[-1] / 2) - (b[-3] + b[-1] / 2)) < 6) and [x[1] for x in N_ if x[1] in ("Ver", "Adiar", "Depois")] == ["Ver", "Adiar", "Depois"], [(x[1], x[-4], x[-3]) for x in N_]); V1 = [tuple(x[-4:]) for x in C]; V2 = [tuple(x[-4:]) for x in B if x]; k0 = nomes.index("Depois"); confere("Shift+Tab faz o caminho inverso", V2 == [V1[k0 - k] for k in range(1, 7)], [x[1] for x in B])
            for q in ("Adiar", "Mostrar detalhes", "Pausar", "Cancelar"):
                ir(q); time.sleep(1.2); F(f"tec-foco-{q.split()[0]}", 0.1, ALTO)
                if q == "Mostrar detalhes": teclas("spc"); time.sleep(0.8); f = js(sonda("foco")); teclas("spc"); time.sleep(0.6); f2 = js(sonda("foco")); confere("Espaço abre e fecha os detalhes, com o foco no mesmo botão", f[1] == "Ocultar detalhes" and f2[1] == "Mostrar detalhes", f"{f} {f2}")
                if q == "Pausar": teclas("spc"); time.sleep(1.5); f = js(sonda("foco")); p3 = pct(painel()); time.sleep(3); p4 = pct(painel()); F("tec-pausado", 0.1, ALTO); confere("Espaço em Pausar para a cópia, e o foco fica no mesmo botão, agora Continuar", p3 == p4 and f[1] == "Continuar", f"{p3} {p4} {f}"); teclas("spc"); time.sleep(3); p5 = pct(painel()); f = js(sonda("foco")); confere("Espaço de novo retoma, sem cancelar nada", p5 > p4 and f[1] == "Pausar", f"{p4} → {p5} {f}")
            ir("Adiar"); teclas("spc"); time.sleep(1); s = de(i, None, "ActionInvoked"); confere("Espaço numa ação do histórico: uma vez, a certa", s == [("ActionInvoked", "adiar")], s)
        fechar_h(); time.sleep(1); acabar(); limpar_()
        # um aviso flutuante sozinho, com o foco no aplicativo em uso
        abrir_j("Alvo"); janela("Alvo", "w.frameGeometry = {x: 600, y: 500, width: 960, height: 640};"); ativar_j("Alvo"); time.sleep(1); folga(); limpar_(); j0 = envia("Agenda", "Teclado no aviso", "Sala da varanda", [("ver", "Ver"), ("adiar", "Adiar")], t=0, icone="office-calendar"); A = avisos(); g = janelas_a(); confere(f"{rot}: um aviso só na tela", len(A) == 1 and len(g) == 1, [x["titulo"] for x in A])
        r = []; teclas("tab", "tab", "tab", pausa=0.15); f = js(sonda("foco", "aviso", 0)); r.append(["com o foco no aplicativo", "Alvo" in quem(), f[0] != "nenhum" and f[3], any(k[4] for k in janelas_a())]); x = avisos()[0]; clicar(x["x"] + 120, x["y"] + x["h"] - 6); time.sleep(0.6); teclas("tab", "tab", pausa=0.15); f = js(sonda("foco", "aviso", 0)); r.append(["depois de clicar no aviso", "Alvo" in quem(), f[0] != "nenhum" and f[3], any(k[4] for k in janelas_a())]); teclas("spc"); time.sleep(0.6); r.append(["ações chamadas", [t for _, t in de(j0, None, "ActionInvoked")]]); TF[rot] = r; log(rot, "aviso sozinho:", r); F(f"tec-aviso-{rot}", 0.2); vm("pkill -f janelas.qml", mostra=False); folga(); limpar_()
    confere("Shift+Tab a partir do Não perturbe: igual ao Plasma", VN_["com"] == VN_["sem"], VN_); confere("Tab num aviso sozinho: igual ao Plasma", TF["com"] == TF["sem"], TF); vm("pkill dolphin; pkill dolphin", mostra=False); prova3("ativar")
def ponteiro_():
    """cinco avisos do mesmo aplicativo: o ponteiro consegue ver todos?"""
    for rot in ("com", "sem"):
        prova3("ativar" if rot == "com" else "voltar"); limpar_(); p = abrir_h(); l = next((t for t in p["textos"] if "impar" in t[0]), None); l and clicar(*meio_(l)); fechar_h(); folga(); tit = lambda p: [t[0].strip() for t in p["textos"] if re.match("Compromisso|Mostrar", t[0])]
        for k in range(5): envia("Agenda", f"Compromisso {k + 1}", "para o grupo", t=700, icone="office-calendar"); time.sleep(1.3)
        log(rot, "ao abrir:", tit(abrir_h())); fechar_h(); log(rot, "ao reabrir:", tit(abrir_h())); envia("Conversas", "Recado", "outro grupo", t=700, icone="internet-mail"); time.sleep(1.6); p = painel(); log(rot, "com outro grupo depois:", tit(p)); fechar_h(); p = abrir_h(); log(rot, "reaberto com dois grupos:", tit(p)); m = next((t for t in p["textos"] if "Mostrar" in t[0]), None)
        if m: clicar(*meio_(m)); time.sleep(1.2); p = painel(); log(rot, "pelo ponteiro:", tit(p))
        q = texto(p, "Compromisso 5"); l = [(abs(x[2] - q[2]), meio_(x)) for x in p["botoes"] + p["textos"] if x[0] == "Fechar"] if q else []
        if l: clicar(*min(l)[1]); time.sleep(1); log(rot, "depois de fechar o primeiro:", tit(painel()))
        F(f"pon-{rot}", cx=ALTO); fechar_h()
    prova3("ativar")
def rolagem_():
    """muitas entradas: altura, rolagem e chegada com o painel aberto"""
    limpar_()
    for k in range(9): envia(f"Origem {k + 1}", f"Aviso número {k + 1}", "Uma linha de texto fictício", [("ver", "Ver")], t=1200, icone="firefox")
    time.sleep(3); p = abrir_h(); F("rol-1-cheio", 0.6, (1980, 0, 2560, 1440)); confere("a altura para antes da Dock e a largura é 432", p["y"] + p["h"] < 1440 * 0.65 and p["util"][0] == 432, f"{p['y']} {p['h']} {p['util']}"); t = texto(p, "Uma linha de texto"); mover(t[1] + 40, t[2] + t[4] // 2); [qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "wheel-down"}}]}}) for _ in range(20) for d in (True, False)]; time.sleep(1); F("rol-2-rolado", 0.3, (1980, 0, 2560, 1440)); p = painel(); confere("rolar mostra as mais antigas vestidas", texto(p, "Aviso número 1") is not None, [t[0] for t in p["textos"] if "Aviso" in t[0]])
    q = texto(p, "Aviso número 1"); clicar(*botao(p, "Ver", q[2])); time.sleep(0.8); s = [x for x in sinais() if x[0] == "ActionInvoked"][-1:]; confere("a ação na lista rolada é a da entrada certa", bool(s) and s[0][2] == "ver", s)
    envia("Chegada", "Chegou com o painel aberto", "sem repetir", t=6000); time.sleep(0.5); A = avisos(); p = painel(); F("rol-3-chegou", 0.2, (1980, 0, 2560, 1440)); g = janelas_a(); confere("quem chega com o histórico aberto não cobre o painel", bool(g) and (g[0][1] >= p["y"] + p["h"] or g[0][1] + g[0][3] <= p["y"]), f"{g} painel {p['y']}+{p['h']}"); log("avisos na tela:", [(x["titulo"], x["x"], x["y"]) for x in A], "no painel:", len([t for t in p["textos"] if "Chegou com" in t[0]])); fechar_h(); limpar_()
def topo_sinal(n): foto(n, 0.1); recortar(n, (2180, 0, 2560, 44))
def copia_():
    """cópia de verdade pelo Dolphin: uma tarefa só, atualizada no lugar"""
    limpar_(); exec(open(os.path.join(AQ3, "..", "r07-3", "copia.py")).read(), globals()); topo_sinal("cop-0-topo-parado"); log("sinal parado:", sonda("sinal")); copiar(); time.sleep(5); folga(); A = [x for x in avisos() if x["titulo"]]; F("cop-1-andando"); log(A)
    t = lambda: next((x for x in avisos() if "Dolphin" in x["app"] or "opia" in x["titulo"]), None); a = t(); pc = lambda a: next((int(x[0][:-1]) for x in a["textos"] if re.fullmatch(r"\d+%", x[0])), -1); p1 = pc(a); time.sleep(5); a = t(); p2 = pc(a); confere("uma tarefa só, com a porcentagem subindo no lugar", len(avisos()) == 1 and p2 > p1 >= 0, f"{p1} → {p2}"); topo_sinal("cop-2-topo-andando"); log("sinal andando:", sonda("sinal")); nomes = [b[0] for b in a["botoes"]]; log(nomes, "altura", a["h"])
    b = lambda *q: botao(t(), next(x for x in [k[0] for k in t()["botoes"]] if x in q)); clicar(*b("Pausar", "Pause")); time.sleep(2); a = t(); p3 = pc(a); F("cop-3-pausada"); time.sleep(4); p4 = pc(t()); confere("pausar para de verdade", p4 == p3 and any(x in [k[0] for k in a["botoes"]] for x in ("Retomar", "Continuar", "Resume")), f"{p3} {p4} {[k[0] for k in a['botoes']]}"); clicar(*b("Retomar", "Continuar", "Resume")); time.sleep(5); p5 = pc(t()); confere("retomar continua de onde parou", p5 > p4, f"{p4} → {p5}")
    clicar(*b("Mostrar detalhes")); time.sleep(0.8); x = t(); F("cop-4-detalhes"); confere("detalhes: origem, destino e quantidade", x["h"] > a["h"] + 25 and sum("lento" in y[0] or "copias" in y[0] for y in x["textos"]) >= 2, x["textos"]); clicar(*b("Ocultar detalhes")); time.sleep(0.5)
    nao_perturbe(); topo_sinal("cop-5-topo-np"); s = sonda("sinal"); log("com Não perturbe:", s, sonda("medidas")); nao_perturbe(); time.sleep(1)
    fim_ = esperar_copia(); time.sleep(2.5); a = t(); F("cop-7-concluida"); log(a); topo_sinal("cop-8-topo-depois"); log("sinal depois:", sonda("sinal")); confere("a cópia terminou inteira", fim_); limpar_(); folga(); copiar(); time.sleep(5)
    p = abrir_h(); F("cop-6-historico", cx=ALTO); log(p["textos"]); confere("a mesma tarefa aparece no histórico, com porcentagem", any(re.fullmatch(r"\d+%", x[0]) for x in p["textos"]) and p["vestidos"] >= 1); l = next((x for x in p["textos"] if "impar" in x[0]), None); log("limpar:", l)
    if l: clicar(*meio_(l)); time.sleep(1)
    fechar_h(); n1 = copiado()[0]; time.sleep(4); n2 = copiado()[0]; confere("limpar o histórico não cancela a cópia", n2 > n1, f"{n1} → {n2} MB"); clicar(*b("Cancelar", "Cancel")); time.sleep(4); confere("o cancelamento é só o pedido", copiado()[1] == [], copiado()); log("na tela:", [(x["app"], [y[0] for y in x["textos"]]) for x in avisos()])
    limpar_(); folga(); copiar(); time.sleep(6); clicar(*b("Cancelar", "Cancel")); time.sleep(3); n = copiado(); time.sleep(3); confere("cancelar na cópia descartável: para uma vez, sem deixar o arquivo", copiado()[0] < 299 and copiado()[1] == n[1], f"{n} {copiado()}"); F("cop-9-cancelada"); vm("pkill dolphin; pkill dolphin", mostra=False); limpar_()
def foco_():
    """foco, teclado, crítico, Não perturbe, tela cheia e bloqueio"""
    limpar_(); abrir_j("Alvo"); janela("Alvo", "w.frameGeometry = {x: 600, y: 500, width: 960, height: 640};"); ativar_j("Alvo"); time.sleep(1); tx = lambda: (diz("texto Alvo") or [""])[-1]
    teclas("a", "b", pausa=0.08); a, b = dois(); teclas("c", "d", pausa=0.08); q = quem(); confere("avisos que chegam não tomam o foco", tx().endswith("abcd") and "Alvo" in q and not any(g[4] for g in janelas_a()), f"{tx()} {q}"); x = aviso("Mãe"); clicar(*botao(x, "Abrir")); time.sleep(0.6); teclas("e", pausa=0.08); confere("clicar numa ação também não", tx().endswith("abcde") and "Alvo" in quem(), f"{tx()} {quem()}"); clicar(700, 900); limpar_()
    i = envia("Conversas", "Responder daqui", "campo", [("inline-reply", "Responder"), ("lida", "Lida")], t=30000); x = aviso("Responder daqui"); clicar(*botao(x, "Responder")); time.sleep(0.7); x = aviso("Responder daqui"); confere("Responder: o campo recebe o teclado por ação do usuário", x["ativa"] and "TextInput" in x["foco"], f"{x['ativa']} {x['foco']}"); teclas("o", "i", pausa=0.08); clicar(700, 900); time.sleep(0.6); teclas("f", pausa=0.08); x = aviso("Responder daqui"); F("foc-1-pendente"); confere("clicar fora devolve o teclado à janela e o texto espera", tx().endswith("abcdef") and x is not None and not x["ativa"], tx()); limpar_()
    # crítico e Não perturbe
    envia("Sistema", "Crítico", "Aviso crítico de teste", hints={"urgency": ("y", 2)}, t=0, icone="dialog-warning"); time.sleep(0.3); F("foc-2-critico"); log(janelas_a(), aviso("Crítico")["tempo"]); limpar_(); nao_perturbe(); log("medidas:", sonda("medidas")); envia("Conversas", "Calado", "não aparece", t=3000); envia("Sistema", "Crítico no silêncio", "aparece", hints={"urgency": ("y", 2)}, t=0, icone="dialog-warning"); A = [x["titulo"] for x in avisos()]; F("foc-3-nao-perturbe"); confere("Não perturbe: o comum não aparece, o crítico segue a regra do Plasma", "Calado" not in A and "Crítico no silêncio" in A, A); limpar_(); nao_perturbe(); time.sleep(1.5); log("resumo ao sair do Não perturbe:", [(x["app"], x["titulo"]) for x in avisos()]); F("foc-4-resumo"); limpar_()
    # o resumo do que chegou durante o Não perturbe
    nao_perturbe(); [envia("Conversas", f"Perdido {k}", "chegou no silêncio", t=2000) for k in (1, 2)]; time.sleep(2); nao_perturbe(); time.sleep(1); A = avisos(); F("foc-7-resumo", 0.1); confere("ao sair do Não perturbe, o resumo do Plasma vem vestido", len(A) == 1 and A[0]["vestidos"] == 1, [(x["app"], x["titulo"], x["vestidos"]) for x in A]); limpar_()
    R = {}
    for rot in ("com a prova", "sem a prova"):
        if rot == "sem a prova": prova3("voltar")
        janela("Alvo", "w.fullScreen = true;"); ativar_j("Alvo"); time.sleep(3); envia("Conversas", "Comum em tela cheia", "?", t=6000); envia("Sistema", "Crítico em tela cheia", "?", hints={"urgency": ("y", 2)}, t=0); R[rot, "cheia"] = sorted(x["titulo"] for x in avisos()); teclas("g", "h", pausa=0.08); time.sleep(0.4); confere(f"{rot}: com o crítico na tela cheia, o teclado segue no aplicativo", tx().endswith("gh") and "Alvo" in quem() and not any(g[4] for g in janelas_a()), f"{tx()[-8:]} {quem()}"); F("foc-5-cheia-" + rot.split()[0]); janela("Alvo", "w.fullScreen = false;"); time.sleep(2); limpar_()
        envia("Conversas", "Segredo antigo", "conteudo reservado", t=0); ui("loginctl lock-session", mostra=False); time.sleep(5); envia("Conversas", "Segredo novo", "conteudo reservado", t=0); teclas("shift"); time.sleep(2); foto("foc-6-bloqueio-" + rot.split()[0], 0.2); recortar("foc-6-bloqueio-" + rot.split()[0], CANTO); log("com a tela bloqueada, o Plasma tem:", [(x["titulo"], x["vis"], x["y"]) for x in avisos()]); vm("loginctl unlock-sessions || sudo loginctl unlock-sessions", mostra=False); time.sleep(4); limpar_()
    prova3("ativar"); confere("em tela cheia: a mesma política do Plasma", R["com a prova", "cheia"] == R["sem a prova", "cheia"], R); q, x = igual("foc-6-bloqueio-com", "foc-6-bloqueio-sem", (0, 0, 480, 640), 24); confere("na tela de bloqueio nada muda", q < 200, x); vm("pkill -f janelas.qml", mostra=False)
def contraste(o, im, limite_t=4.5):
    """texto e traço finos contra o vidro em volta deles, na foto; devolve o pior de cada tipo"""
    P_ = []
    def um(nome, r, lim):
        x, y, w, h = r; c = im.crop((x, y, x + w, y + h)); px = list(c.getdata())
        if not px: return
        f = meio(px); e = extremo(px, f); P_.append((round(razao(e, f), 2), lim, nome))
    for t in o["textos"]:
        if t[2] >= o["y"] and t[2] + t[4] <= o["y"] + o["h"]: um(t[0][:28], t[1:5], limite_t)
    for b in o["botoes"]:
        if b[2] >= o["y"] and b[2] + b[4] <= o["y"] + o["h"]: um("botão " + b[0], [b[1] + 4, b[2] + 4, b[3] - 8, b[4] - 8], limite_t)
    return sorted(P_)
def leitura3_():
    """claro e escuro nos níveis, sobre fundo oposto, sem desfoque: contraste medido na tela"""
    T = []
    def um(rot):
        folga(); limpar_(); envia("Spectacle", "Janela ativa", "Captura.png salva em Imagens", [("1", "Anotar")], URL_("ampla.png"), t=30000, icone="spectacle"); envia("Sistema", "Crítico", "Aviso crítico", [("um", "Um"), ("dois", "Dois")], {"urgency": ("y", 2)}, t=0, icone="dialog-warning"); envia("Mensagens", "Mãe", "Mensagem de voz (1:15)", [("abrir", "Abrir"), ("calar", "Silenciar")], t=30000, icone="internet-mail"); time.sleep(0.8); A = avisos(); foto(f"lei-{rot}", 0.1); im = abrir_img(f"lei-{rot}"); recortar(f"lei-{rot}", CANTO); pior = []
        for a in A:
            pior += contraste(a, im)
            if a["tempo"] > 0: y = a["y"] + a["h"] - 1; L = [im.getpixel((a["x"] + 26, y - k)) for k in range(0, 3)]; f = im.getpixel((a["x"] + 26, y - 6)); pior.append((round(max(razao(c, f) for c in L), 2), 3, "linha do tempo"))
        ruins = [p for p in sorted(pior) if p[0] < p[1]]; T.append((rot, sorted(pior)[:4], ruins)); log(rot, "piores:", sorted(pior)[:5]); confere(f"{rot}: textos e símbolos ≥ 4,5 e linha do tempo ≥ 3", not ruins, ruins[:6]); limpar_()
        for k in range(2): envia("Agenda", f"Compromisso {k + 1}", "Sala da varanda", [("ver", "Ver")], t=900, icone="office-calendar")
        time.sleep(2.4); p = abrir_h(); foto(f"lei-{rot}-hist", 0.3); im = abrir_img(f"lei-{rot}-hist"); recortar(f"lei-{rot}-hist", ALTO); c = contraste(p, im); r2 = [x for x in c if x[0] < x[1]]; log(rot, "histórico, piores:", c[:5]); confere(f"{rot}: histórico ≥ 4,5", not r2, r2[:6]); fechar_h(); limpar_()
    for t, oposto in (("escuro", "/home/teste/papeis/branco.png"), ("claro", "/home/teste/papeis/preto.png")):
        tema(t); ui(DESF.format("loadEffect"), mostra=False); acento(CORES4["dourado"]); papel(MANTIQUEIRA); nivel("medium"); um(f"{t}-medio"); nivel("low"); um(f"{t}-baixo"); nivel("off"); um(f"{t}-desativado"); papel(oposto); nivel("high"); um(f"{t}-alto-oposto"); nivel("medium"); ui(DESF.format("unloadEffect"), mostra=False); time.sleep(2); um(f"{t}-sem-desfoque"); ui(DESF.format("loadEffect"), mostra=False)
    papel(MANTIQUEIRA); tema("escuro"); nivel("medium")
    for x in T: log("QUADRO", x[0], x[1], "ABAIXO:", x[2])
def grande3_():
    """texto a 150%"""
    for t in ("escuro", "claro"):
        tema(t); ui('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"', mostra=False); reabrir(); folga(); limpar_(); dois(); envia("Spectacle", "Janela ativa", "Captura.png salva em Imagens", [("1", "Anotar")], URL_("ampla.png"), t=30000, icone="spectacle"); time.sleep(0.8); A = avisos(); F(f"gra-{t}", 0.2, (1880, 500, 2560, 1440)); g = janelas_a(); confere(f"{t} a 150%: tudo dentro, sem sobrepor", all(k[0] + k[2] == 2545 for k in g) and all(b[1] >= a["x"] and b[1] + b[3] <= a["x"] + a["w"] and b[2] + b[4] <= a["y"] + a["h"] for a in A for b in a["botoes"]) and all(g[i + 1][1] - g[i][1] - g[i][3] == 11 for i in range(len(g) - 1)), f"{g} {[a['botoes'] for a in A]}"); [inteiro(a, rot=f"{t} a 150%") for a in A if a["titulo"] == "Janela ativa"]; limpar_()
        for k in range(2): envia("Agenda", f"Compromisso {k + 1}", "Sala da varanda", [("ver", "Ver")], t=900, icone="office-calendar")
        time.sleep(3); p = abrir_h(); F(f"gra-{t}-hist", 0.4, (1800, 0, 2560, 1100)); log("moldura:", sonda("moldura"), [x[-150:] for x in vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-bandeja: altura' | tail -n 5", mostra=False)[1].splitlines()]); confere(f"{t} a 150%: os botões das duas entradas inteiros dentro do painel", len([b for b in p["botoes"] if b[0] == "Ver"]) == 2 and all(b[2] + b[4] <= p["y"] + p["h"] - 8 for b in p["botoes"]), f"{p['y']} {p['h']} {p['botoes']}"); confere(f"{t} a 150%: histórico inteiro", p["vestidos"] >= 2 and all(b[1] + b[3] <= p["x"] + p["w"] for b in p["botoes"]), p["util"]); fechar_h()
    ui("kwriteconfig6 --file kdeglobals --group General --key font --notify --delete", mostra=False); tema("escuro"); reabrir()
def integra_():
    """a bandeja já aberta, a troca de painel, avisos persistentes, repouso, reinício e a remoção do pacote"""
    limpar_(); guardar("i0"); envia("Agenda", "Para o histórico", "um", t=900, icone="office-calendar"); time.sleep(2.2); V = "org.kde.plasma.volume"; sonda("abrir", V); time.sleep(1.2); fechar_h(); sonda("abrir", V); time.sleep(1.2); p0 = painel(); p = abrir_h(); F("int-1-trocado", cx=ALTO); log([t[0] for t in p["textos"]]); confere("com a bandeja já aberta no Volume, o histórico entra vestido", p["qual"] == NOTI and p["vestidos"] >= 1 and p["util"][0] == 432, f"{p0['qual']} → {p['qual']} {p['util']}"); h1 = p["h"]; sonda("abrir", V); time.sleep(1.2); p1 = painel(); F("int-2-volume", cx=ALTO); confere("e o Volume volta com a altura dele", abs(p1["h"] - p0["h"]) <= 2, f"{p0['h']} {p1['h']}"); p = abrir_h(); confere("ida e volta: a mesma altura", abs(p["h"] - h1) <= 2, f"{h1} {p['h']}"); teclas("esc"); time.sleep(0.8); confere("Esc fecha o painel", not painel()["vis"]); abrir_h(); clicar(900, 1000); time.sleep(0.8); confere("clicar fora também", not painel()["vis"])
    i = envia("Sistema", "Persistente", "fica até eu fechar", [("ver", "Ver")], t=0, icone="dialog-information"); prova3("voltar"); a = aviso("Persistente"); n0 = a["vestidos"]; prova3("ativar"); a = aviso("Persistente"); confere("aviso persistente atravessa desligar e ligar", n0 == 0 and a["vestidos"] == 1, f"{n0} {a['vestidos']}"); clicar(*botao(a, "Ver")); time.sleep(0.8); confere("e a ação dele continua única", de(i, None, "ActionInvoked") == [("ActionInvoked", "ver")], de(i)); folga(); limpar_()
    acorda = lambda: int(vm("P=$(pgrep -xo plasmashell); s() { cat /proc/$P/task/*/status | awk '/^voluntary/{n+=$2} END{print n}'; }; a=$(s); sleep 30; echo $(( $(s) - a ))", 60, False)[1].split()[-1]); R = []
    for rot, k in (("com", None), ("sem", "voltar"), ("com, outra vez", "ativar")):
        if k: prova3(k); limpar_()
        time.sleep(12); R.append(acorda()); log(rot, R[-1], "despertares em 30 s")
    confere("em repouso, a prova não acrescenta trabalho", max(R[0], R[2]) <= R[1] + 60, R); novo_login(); assentar(); monitorar(); a, b = dois(); A = avisos(); F("int-3-depois-do-login"); confere("depois de sair e entrar: vestidos já no primeiro aviso", len(A) == 2 and all(x["vestidos"] == 1 for x in A), [x["vestidos"] for x in A]); limpar_(); guardar("i1"); d = prefs("i0", "i1"); confere("preferências preservadas", d == "", d)
    prova3("voltar"); novo_login(); assentar(); monitorar(); dois(); A = avisos(); e = ui("serraos-pure-glass estado", mostra=False)[1]; confere("a escolha pelos do Plasma vale também depois de entrar de novo", len(A) == 2 and all(x["vestidos"] == 0 for x in A) and "Avisos e histórico: do Plasma" in e, [x["vestidos"] for x in A]); limpar_(); prova3("ativar")
    ui("serraos-pure-glass bandeja voltar", 90); time.sleep(16); assentar(); monitorar(); dois(); A = avisos(); e = ui("serraos-pure-glass estado", mostra=False)[1]; r = ui("serraos-pure-glass avisos ativar", mostra=False)[1]; confere("com a bandeja do Plasma, os avisos também são os dele, e o comando explica", len(A) == 2 and all(x["vestidos"] == 0 for x in A) and "Avisos e histórico: do Plasma" in e and "bandeja ativar" in r, f"{[x['vestidos'] for x in A]} {r}"); limpar_(); ui("serraos-pure-glass bandeja ativar", 120); time.sleep(16); assentar(); monitorar(); dois(); A = avisos(); confere("e voltam com ela", len(A) == 2 and all(x["vestidos"] == 1 for x in A), [x["vestidos"] for x in A]); limpar_()
    guardar("i1b")      # desligar e ligar a bandeja dá outro número de vaga ao miniaplicativo
    log(vm("sudo pacman -U --noconfirm http://10.0.2.2:8099/serraos-pure-glass-0.7.9-1-x86_64.pkg.tar.zst 2>&1 | tail -n 2; ls -d /usr/lib/qt6/qml/org/serraos/avisos 2>&1; LC_ALL=C pacman -Qkk serraos-pure-glass plasma-workspace 2>&1 | tail -n 3")[1]); reabrir(); monitorar(); dois(); A = avisos(); F("int-4-base-de-volta"); e = ui("serraos-pure-glass estado", mostra=False)[1]; confere("candidata → 0.7.9-1 pelo pacman: avisos nativos, com bandeja e indicadores do SerraOS", ANTIGO in vm("pacman -Q serraos-pure-glass", mostra=False)[1] and len(A) == 2 and all(x["vestidos"] == 0 for x in A) and "Painéis da bandeja: do SerraOS" in e, e); limpar_(); vol_(45, False); tecla("volumeup"); foto("int-5-indicador", 0.35); recortar("int-5-indicador", CX); guardar("i2"); d = prefs("i1b", "i2"); confere("e nenhuma preferência ficou diferente", d == "", d)
D3 = "/usr/lib/qt6/qml/org/serraos/avisos"
def faltas_():
    """sem uma peça interna, o conteúdo nativo continua inteiro"""
    for n in ("globais", "fundo", "aviso", "historico"):
        vm(f"systemctl --user stop plasma-plasmashell.service; cd ~ && rm -rf variante && mkdir variante && curl -fsS http://10.0.2.2:8099/faltas/{n}.tar | tar -x -C variante && sudo rm -rf {D3} && sudo cp -r variante/avisos {D3}", mostra=False); reabrir(); monitorar(); limpar_(); a, b = dois(); A = avisos(); F(f"fal-{n}"); x = A and A[0]; d = diario3("sem")[-2:]; confere(f"sem {n}: avisos nativos, com um aviso no diário", len(A) == 2 and all(k["vestidos"] == 0 for k in A) and bool(d), f"{[k['vestidos'] for k in A]} {d}"); limpar_(); envia("Agenda", "No histórico", "nativo", t=900); time.sleep(2); p = abrir_h(); F(f"fal-{n}-hist", cx=ALTO); log("histórico:", p["vestidos"], [t[0] for t in p["textos"]][:8]); fechar_h()
    vm(f"systemctl --user stop plasma-plasmashell.service; sudo rm -rf {D3}", mostra=False); reabrir(); dois(); A = avisos(); confere("sem o módulo inteiro: nativo", len(A) == 2 and all(k["vestidos"] == 0 for k in A), diario3("sem")[-1:]); limpar_(); sonda("abrir", "org.kde.plasma.volume"); time.sleep(1.2); confere("e a bandeja e os indicadores seguem do SerraOS", painel()["util"][0] == 432 and not vm("journalctl --user -b --no-pager -o cat | grep -a 'sem os indicadores do SerraOS'", mostra=False)[1].strip()); fechar_h(); vm("systemctl --user stop plasma-plasmashell.service; sudo pacman -U --noconfirm ~/r7/serraos-pure-glass-0.7.10*.zst 2>&1 | tail -n 1"); reabrir(); log("avisos provocados pelas variantes:", erros3()); DESDE[0] = "sim"
def prancha_():
    """o par e o histórico, nos dois temas, no Médio"""
    exec(open(os.path.join(AQ3, "..", "r07-3", "copia.py")).read(), globals())
    for t in ("escuro", "claro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); acento(CORES4["dourado"]); folga(); limpar_(); vm("pkill dolphin", mostra=False) if t == "claro" and 0 else None
        for q in ("depois", "nativo"):
            janela("lento", "w.minimized = true;"); janela("copias", "w.minimized = true;"); prova3("ativar" if q == "depois" else "voltar"); limpar_(); envia("Spectacle", "Janela ativa", "Captura_20261229_181305.png salva em Imagens.", [("1", "Anotar")], URL_("ampla.png"), t=30000, icone="spectacle"); envia("Mensagens", "Mãe", "Mensagem de voz (1:15)", hints={"image-path": ("s", "/home/teste/quadros/rosto.png")}, t=30000, icone="firefox"); F(f"pra-{t}-{q}-par", 1); limpar_()
            for a_, t_, c_, i_ in (("OneDrive", "Sincronização concluída", "Todos os arquivos estão atualizados.", "folder-cloud"), ("Agenda", "Reunião às 15h", "Sala da varanda", "office-calendar"), ("Agenda", "Entrega do relatório", "Hoje, até 18h", "office-calendar")): envia(a_, t_, c_, t=900, icone=i_)
            janela("copias", "w.minimized = false;"); time.sleep(0.8); copiar(); janela("lento", "w.minimized = true;"); janela("copias", "w.minimized = true;"); time.sleep(9); folga(); F(f"pra-{t}-{q}-copia", 0.3); abrir_h(); F(f"pra-{t}-{q}-historico", 0.8, ALTO); fechar_h()
            for _ in range(80):
                if copiado()[0] >= 299: break
                time.sleep(1)
            time.sleep(1); limpar_()
    prova3("ativar"); vm("pkill dolphin; pkill dolphin", mostra=False)
def diario_():
    """erros da prova e quedas"""
    r = "" if DESDE[0] else erros3(); confere("nenhum aviso inesperado da prova no diário", r == "", r); log("ligado e despido:", diario3("ligado")[-3:]); quedas("no fim"); confere("o Plasma não caiu", vm("coredumpctl list --no-pager 2>/dev/null | grep -c -i plasmashell", mostra=False)[1].split()[:1] == ["0"])
TODAS = {k[:-1]: f for k, f in dict(par_=par_, igualdade_=igualdade_, expandir_=expandir_, critico_=critico_, ajudante_=ajudante_, destaque_=destaque_, minimizar_=minimizar_, grafico_=grafico_, faltas2_=faltas2_, custo_=custo_, arraste_=arraste_, teclado_=teclado_, ponteiro_=ponteiro_, captura_=captura_, imagens_=imagens_, texto_=texto_, rolagem_=rolagem_, copia_=copia_, foco_=foco_, leitura_=leitura3_, grande_=grande3_, integra_=integra_, faltas_=faltas_, prancha_=prancha_, diario_=diario_).items()}
for n in os.environ.get("PARTES", "").split() or TODAS: parte(n, TODAS[n])
fim()
