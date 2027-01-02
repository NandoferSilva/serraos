#!/usr/bin/env python3
"""Piloto 06, rodada 1: Discos e dispositivos, Gerenciamento de energia e Configurações da tela com o acabamento da 0.7.16-1. Só na VM: as unidades são arquivos
descartáveis, a bateria é a de teste do próprio kernel, e a segunda tela é uma placa virtual. Nada do computador que hospeda entra aqui.
PARTES: cena (cada destino, antes e depois, na mesma VM), bateria, tela2."""
import os, socket, json as js_
AQ_ = os.path.dirname(os.path.abspath(__file__)); D4 = os.path.join(AQ_, "..", "piloto-04"); exec(compile(open(os.path.join(D4, "base4.py")).read(), os.path.join(D4, "base4.py"), "exec"))
F4 = open(os.path.join(D4, "prova.py")).read(); exec(compile(F4[F4.index("def todos4("):F4.index("def abas4(")], "prova.py", "exec")); exec(compile(F4[F4.index("def contraste4("):F4.index("def cena4(")], "prova.py", "exec")); _pp = F4.index("PREFS = "); exec(F4[_pp:F4.index("\n", _pp)], globals())
def modo(q, a): r = ui(f"serraos-pure-glass {q} {a}", 60)[1]; time.sleep(1.5); return r
QUAIS = (os.environ.get("PARTES") or "cena").split(); DD, EN, TE = "org.kde.plasma.devicenotifier", "org.kde.plasma.battery", "org.kde.kscreen"; BASE = "0.7.16-1"; os.environ["ROT"] = ""
def centro(r): return round(r[0] + r[2] / 2), round(r[1] + r[3] / 2)
def qmp6(*m):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM); s.connect("qmp.sock"); s.settimeout(10); f = s.makefile("rw"); f.readline(); r = []
    for x in ({"execute": "qmp_capabilities"},) + m:
        f.write(js_.dumps(x) + "\n"); f.flush()
        while True:
            l = js_.loads(f.readline())
            if "return" in l or "error" in l: break
        r.append(l)
    s.close(); return r[1:]
def espeta(n): r = qmp6({"execute": "blockdev-add", "arguments": {"driver": "raw", "node-name": n, "file": {"driver": "file", "filename": os.path.abspath(n + ".img")}}}, {"execute": "device_add", "arguments": {"driver": "usb-storage", "id": "u" + n, "drive": n, "removable": True}}); time.sleep(5); return r
def tira(n): r = qmp6({"execute": "device_del", "arguments": {"id": "u" + n}}); time.sleep(3); return r + qmp6({"execute": "blockdev-del", "arguments": {"node-name": n}})
def grade_(): S5('S.bandeja.systemTrayState.setActiveApplet(null); S.bandeja.systemTrayState.expanded = true; return 1'); time.sleep(1.2)
def janela_(): return S5("const w = S.popup(); return [w.visible, w.x, w.y, w.width, w.height]")
def trajes_(): return S5('return S.todos(S.painel(), (x) => x.objectName === "serraos-traje").length')
def arvore_(rot): log("ARVORE", rot, S5("return S.arvore(S.popup().contentItem, 40)"))
ITEM = 'S.todos(S.painel(), (x) => ("subtitle" in x) && ("defaultActionButtonAction" in x) && S.vista(x)).sort((a, b) => a.y - b.y)'
def unidades(): return S5(f'return {ITEM}.map((x) => [x.title, x.subtitle, x.deviceFreeSpace, x.deviceSize, x.deviceMounted, x.defaultActionButtonAction ? x.defaultActionButtonAction.text : "", S.ret(x), x.expanded])')
def montar(): return vm("lsblk -o NAME,LABEL,SIZE,MOUNTPOINT,TRAN | head -12", mostra=False)[1]
def udis(a): return vm("export XDG_RUNTIME_DIR=/run/user/$(id -u) DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u)/bus; " + a, 40)[1]
def inibe(l): vm(f"curl -fsS {WEB}/inibe.py -o ~/inibe.py; export XDG_RUNTIME_DIR=/run/user/$(id -u); " + ("systemd-run --user --collect -q --unit=inibe python3 /home/teste/inibe.py 'Cinema de teste' 'Reproduzindo um filme'; sleep 1; systemctl --user is-active inibe" if l else "systemctl --user stop inibe")); time.sleep(8 if l else 1.5)
def perfil(): return vm("powerprofilesctl get; powerprofilesctl list | head -20; systemctl is-active power-profiles-daemon upower", mostra=False)[1]
def cena(rot, arv=True):
    R = {}
    def f(n, a=False): longe4(); P4(f"{rot}-{n}", 0.7); R[n] = (janela_(), trajes_()); (arvore_(f"{rot} {n}") if a and arv else None)
    abrir4(DD); f("discos-vazio", True); fechar4(); abrir4(EN); f("energia", True); fechar4(); abrir4(TE); f("telas", True); fechar4()
    log("espeta:", espeta("curta"), espeta("longa")); log(montar()); abrir4(DD); log("unidades:", unidades()); f("discos-duas")
    d = S5(f'const l = {ITEM}; const i = l[l.length - 1]; i.defaultActionButtonAction.trigger(); return i.title'); time.sleep(4); log("montou:", d, montar(), unidades()); ui("for j in $(qdbus6 org.kde.KWin 2>/dev/null | grep nada); do :; done; pkill dolphin", mostra=False); time.sleep(1); fechar4(); abrir4(DD); f("discos-montada", True)
    u = unidades(); (clicar(round(u[-1][6][0] + 150), round(u[-1][6][1] + 20)) if u else None); time.sleep(1.2); f("discos-aberta", True); fechar4()
    abrir4(EN); toca4('x instanceof T.Switch', 1.2); f("energia-manual"); toca4('x instanceof T.Switch', 1.0); inibe(True); f("energia-aplicativo", True); inibe(False); fechar4()
    abrir4(TE); toca4('x instanceof T.Switch', 1.2); f("telas-apresentacao", True); toca4('x instanceof T.Switch', 1.0); f("telas-de-volta"); fechar4()
    grade_(); longe4(); P4(f"{rot}-grade"); log("tira:", tira("curta"), tira("longa")); fechar4(); log("medidas", rot, R); return R
def cena_():
    log(perfil()); log(vm("cat /sys/class/power_supply/*/type 2>/dev/null; upower -e; udisksctl status", mostra=False)[1]); A = cena("antes"); r = candidata4(); confere(f"{BASE} → {CAND4}", f"serraos-pure-glass {CAND4}" in r, r); sessao4()
    B = cena("depois"); confere("os três estão vestidos", all(v[1] > 2 for v in B.values()), {k: v[1] for k, v in B.items()}); confere("na publicada, nenhum estava", all(v[1] == 0 for v in A.values()), {k: v[1] for k, v in A.items()})
    log(ui("serraos-pure-glass aparelhos voltar", 60)[1]); time.sleep(2); abrir4(DD); confere("aparelhos voltar, na hora", trajes_() == 0, trajes_()); fechar4(); log(ui("serraos-pure-glass aparelhos ativar", 60)[1]); time.sleep(2)
    # ida e volta pela grade
    for n, t in (("discos", DD), ("energia", EN), ("telas", TE)):
        grade_(); g = janela_(); p = S5(f'const m = S.achar("{t}"); const c = S.todos(S.bandeja.hiddenLayout, (x) => ("iconContainer" in x) && S.vista(x) && x.text === m.plasmoid.title)[0]; return c ? [c.text, S.ret(c)] : m.plasmoid.title')
        if not isinstance(p, list): log("não está na grade:", n, p); fechar4(); continue
        clicar(round(p[1][0] + p[1][2] / 2), round(p[1][1] + p[1][3] / 2)); time.sleep(1.2); a = janela_(); q = S5("return S.bandeja.systemTrayState.activeApplet ? S.bandeja.systemTrayState.activeApplet.plasmoid.pluginName : null"); teclas("esc"); time.sleep(0.3); b = None
        if not janela_()[0]: grade_()
        b = janela_(); confere(f"{n}: pela grade e de volta", q == t and b[4] == g[4], (p[0], q, g, a, b)); fechar4()
    abrir4(DD); log("VAZIO", S5('const v = S.todos(S.painel(), (x) => ("helpfulAction" in x) && S.vista(x))[0]; return [v.implicitHeight, v.height, S.painel().header ? [S.painel().header.visible, S.painel().header.height] : null, S.painel().topPadding, S.painel().bottomPadding, S.ret(S.painel())]')); fechar4()
    tema("claro"); time.sleep(3)
    for n, t in (("energia", EN), ("telas", TE)): abrir4(t); longe4(); P4(f"claro-{n}", 0.7); fechar4()
    texto_150(True)
    for n, t in (("discos-vazio", DD), ("energia", EN), ("telas", TE)): abrir4(t); longe4(); P4(f"150-{n}", 0.7); log("150", n, janela_()); fechar4()
def nossos6(nome):
    """os textos e os desenhos que são nossos, contra o fundo em volta: contraste4 só vê os do Plasma"""
    r = S5("""const l = []; for (const t of S.todos(S.painel(), (x) => x.objectName === "serraos-traje" && S.vista(x))) for (const x of S.todos(t, (x) => S.vista(x) && (("sourceSize" in x) || (("lineCount" in x) && x.text)))) l.push([("text" in x) ? x.text.slice(0, 22) : "desenho", S.ret(x)]); return l""") or []; im = Image.open(PRE4 + nome + "-inteira.png").convert("RGB"); R = []
    for t, (x, y, w, h) in r: px = list(im.crop((round(x), round(y), round(x + w), round(y + h))).getdata()); f = meio(px); R.append(("desenho" if t == "desenho" else "texto", round(razao(extremo(px, f), f), 2), t))
    return R
def leit6(T, n, *q): longe4(); foto(n + "-inteira", 0.6); T += [(v, x, c, *q) for c, v, x in contraste4(n) + nossos6(n)]; Image.open(PRE4 + n + "-inteira.png").crop(PAINEL).save(PRE4 + n + ".png")
def juiz6(T, rot):
    for k in sorted(T)[:20]: log("  ", k)
    ruim = [k for k in sorted(T) if k[0] < (4.48 if k[2] in ("texto", "desenho") else 2.98)]; confere(f"{rot}, {len(T)} leituras: textos e símbolos 4,5 ou mais, barras e chaves 3 ou mais", len(T) > 20 and not ruim, ruim)
def letra(t): return no_disco(t, "const e = S.todos(i, (x) => x.objectName === 'serraos-traje' && ('empilha' in x))[0], l = e.escrito; return [l.opacity, String(l.color), l.visible, e.caixa, [...l.children].map((x) => [x.objectName, 'cheia' in x ? [x.cheia, x.minima, x.ligado] : S.classe(x)])]")
def lugar(t): return no_disco(t, "const e = S.todos(i, (x) => x.objectName === 'serraos-traje' && ('empilha' in x))[0]; return [S.ret(i), S.ret(e.acao), e.empilha, e.titulo.lineCount, e.titulo.truncated, e.escrito.visible ? [e.escrito.lineCount, S.ret(e.escrito)] : null, S.ret(e.seta)]")
def no_disco(t, cod): return S5(f'const i = {ITEM}.find((x) => x.title.indexOf("{t}") >= 0); if (!i) return "sem a unidade"; {cod}')
def discos_():
    """o que muda de estado: montar, abrir, falhar ao remover, remover, desplugar. Tudo pelo painel, e conferido no sistema"""
    espeta("curta"); espeta("longa"); abrir4(DD); u = unidades(); confere("duas unidades, sem espaço antes de montar", len(u) == 2 and all(x[3] == 0 for x in u), u); longe4(); P4("dc-duas", 0.5); a, b = lugar("PENDRIVE"), lugar("Fotografias"); confere("nome curto: ação ao lado; comprido: inteiro, com a ação embaixo", not a[2] and a[1][1] - a[0][1] < 10 and b[2] and not b[4] and b[1][1] > b[0][1] + 30 and b[1][1] + b[1][3] <= b[0][1] + b[0][3], (a, b))
    p = no_disco("Fotografias", "return S.ret(S.todos(i, (x) => x instanceof T.ToolButton && S.vista(x))[0])"); mover(*centro(p)); time.sleep(0.4); q0 = lugar("Fotografias"); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}}); time.sleep(0.5); q1 = lugar("Fotografias"); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}}); confere("com o botão apertado, nada se move", q0 == q1, (q0, q1)); time.sleep(0.15); P4("dc-montando", 0.05); time.sleep(5); w = vm("findmnt -rno TARGET,FSTYPE | grep /run/media; pgrep -a dolphin; ps -eo args | grep -i [d]olphin | head -3", mostra=False)[1]; log("clique em Montar e abrir:", w); confere("Montar e abrir monta de verdade e abre o gerenciador no lugar certo", "Fotografias" in w and "dolphin" in w, w); foto("dc-dolphin"); vm("pkill dolphin", mostra=False); time.sleep(1); fechar4(); abrir4(DD); longe4(); P4("dc-montada", 0.6); u = unidades(); log(u)
    e = S5("const r = S.todos(S.painel(), (x) => x.objectName === 'serraos-espaco' && S.vista(x))[0]; return r ? [r.width, r.children[0].width] : null"); m = [x for x in u if "Fotografias" in x[0]][0]; df = vm("df -B1 --output=size,avail /run/media/teste/Foto* | tail -n 1", mostra=False)[1].split(); esp = 1 - m[2] / m[3]; confere("a barra segue os números que o Plasma escreve, e eles batem com o sistema", e and abs(e[1] / e[0] - esp) < 0.01 and abs(int(df[0]) - m[3]) < 3e7, (e, round(esp, 3), m[1], df))
    no_disco("Fotografias", "i.expand(); return 1"); time.sleep(1.2); longe4(); P4("dc-aberta", 0.5); no_disco("Fotografias", "i.collapse(); return 1"); time.sleep(0.8)
    vm("systemd-run --user --collect -q --unit=segura tail -f /run/media/teste/Foto*/fotografias-de-teste.bin; export XDG_RUNTIME_DIR=/run/user/$(id -u); systemd-run --user --collect -q --unit=segura bash -c 'exec tail -f /run/media/teste/Foto*/*.bin > /dev/null'", mostra=False); time.sleep(1); REM = "i.defaultActionButtonAction.trigger(); return i.defaultActionButtonAction.text"
    log("letra antes:", letra("Fotografias")); log(no_disco("Fotografias", REM)); [(time.sleep(0.5), log("letra:", letra("Fotografias"))) for _ in range(8)]; longe4(); P4("dc-recusa", 0.4); l = letra("Fotografias"); confere("a recusa fica com a cor inteira", l[0] == 1, l); a, b = lugar("PENDRIVE"), lugar("Fotografias"); confere("recusa: a mensagem ocupa a largura, e a ação fica embaixo dela", b[2] and b[5][1][2] > 320 and b[5][0] <= 2 and b[1][1] >= b[5][1][1] + b[5][1][3] and not a[2], (a, b)); u = unidades(); mt = vm("findmnt -rno TARGET | grep -c /run/media", mostra=False)[1].strip(); confere("remoção recusada: a mensagem é a do Plasma, a unidade continua montada e nada se anuncia como pronto", mt == "1" and len(u) == 2 and "segurança" not in str([x[1] for x in u]), (mt, u))
    vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); systemctl --user stop segura", mostra=False); time.sleep(1); log(no_disco("Fotografias", REM)); time.sleep(0.5); P4("dc-removendo", 0.1); time.sleep(4); longe4(); P4("dc-removida", 0.4); u = unidades(); mt = vm("findmnt -rno TARGET | grep -c /run/media", mostra=False)[1].strip(); confere("removida com o sistema já desmontado; a outra unidade não mudou", mt == "0" and [x[1] for x in u if x[0] == "PENDRIVE"] == [""], (mt, u))
    tira("longa"); u = unidades(); longe4(); P4("dc-resta", 0.4); confere("desplugada a comprida, sobra só a outra", [x[0] for x in u] == ["PENDRIVE"], u)
    fechar4(); abrir4(DD); mover(1200, 1000); teclas("down"); time.sleep(0.4); P4("dc-teclado"); log("foco:", S5("const f = S.popup().activeFocusItem; return f ? [String(f).slice(0, 40), f.title || f.text || ''] : null")); teclas("ret"); time.sleep(5); mt = vm("findmnt -rno TARGET | grep /run/media", mostra=False)[1].strip(); confere("pelo teclado: seta e Enter montam a unidade", "PENDRIVE" in mt, mt); vm("pkill dolphin", mostra=False); fechar4()
    texto_150(True); abrir4(DD); longe4(); P4("dc-150", 0.6); log("150:", unidades()); fechar4(); espeta("longa"); abrir4(DD); longe4(); P4("dc-150-duas", 0.6); fechar4(); texto_150(False); tira("curta"); time.sleep(1); abrir4(DD); tira("longa"); time.sleep(1); longe4(); P4("dc-vazio-depois"); h = janela_(); fechar4(); abrir4(DD); confere("lista vazia: a mesma altura ao esvaziar e ao abrir", h == janela_(), (h, janela_())); fechar4()
def leitura_():
    """o pior fundo: escuro sobre branco puro e claro sobre preto"""
    T = []; espeta("curta"); espeta("longa"); abrir4(DD); no_disco("PENDRIVE", "i.defaultActionButtonAction.trigger(); return 1"); time.sleep(5); vm("pkill dolphin", mostra=False); fechar4(); inibe(True)
    vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); systemd-run --user --collect -q --unit=segura bash -c 'exec tail -f /dev/null 3< <(:) < /run/media/teste/PENDRIVE'", mostra=False)
    for cor, pp in (("escuro", "branco"), ("claro", "preto")):
        tema(cor); papel(f"/home/teste/papeis/{pp}.png"); time.sleep(2)
        for nv in ("high", "medium", "low", "off"):
            nivel(nv)
            for q_, t in (("discos", DD), ("energia", EN), ("telas", TE)): abrir4(t); (no_disco("PENDRIVE", "i.expand(); return 1") if t == DD else None); time.sleep(1); leit6(T, f"lt-{cor}-{nv}-{q_}", q_, cor, nv); fechar4()
        nivel("medium"); abrir4(DD); no_disco("PENDRIVE", "i.defaultActionButtonAction.trigger(); return 1"); time.sleep(5); leit6(T, f"lt-{cor}-recusa", "recusa", cor, "medium"); log("recusa:", unidades()); fechar4()
    juiz6(T, "três painéis"); nivel("medium"); tema("escuro"); papel(MANTIQUEIRA); inibe(False); vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); systemctl --user stop segura", mostra=False); tira("curta"); tira("longa")
def repouso_():
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); espeta("curta"); med = "p=$(pgrep -xo plasmashell); a=$(awk '{print $14+$15}' /proc/$p/stat); sleep 10; echo $(( $(awk '{print $14+$15}' /proc/$p/stat) - a ))"; R = {}
    for ordem in (("voltar", "ativar"), ("ativar", "voltar"), ("voltar", "ativar")):
        for m in ordem:
            modo("aparelhos", m); time.sleep(4)
            for q, t in (("discos", DD), ("energia", EN), ("telas", TE)): abrir4(t, 3); longe4(); n = len(diario4("passada")); R.setdefault((q, m), []).append(int(vm(med, 40, False)[1].split()[-1])); R.setdefault(("passadas", m), []).append(len(diario4("passada")) - n); fechar4()
            time.sleep(3); R.setdefault(("fechado", m), []).append(int(vm(med, 40, False)[1].split()[-1]))
    log("REPOUSO, centésimos de segundo em 10 s:", R); md = lambda q, m: sorted(R[q, m])[1]; confere("parado, nada a mais que o Plasma", all(md(q, "ativar") <= md(q, "voltar") + 5 for q in ("discos", "energia", "telas", "fechado")), R); confere("nenhuma passada com o painel parado", sum(R["passadas", "ativar"]) == 0, R["passadas", "ativar"]); tira("curta")
def integra_():
    """atualizar, sair de cada modo, e voltar à publicada: nada mais muda"""
    calar = lambda: vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); prefs = lambda: vm(PREFS + "; [ -f serraos-pure-glassrc ] && { echo '## pg'; cat serraos-pure-glassrc; }", mostra=False)[1].splitlines(); dif = lambda p, q: [x for x in sorted((set(p) - set(q)) | set("+" + x for x in set(q) - set(p))) if not any(k in x for k in ("hiddenItems=org.kde.plasma.weather", "previsaoForaDaBarra", "WeatherStation", "placeInfo", "placeDisplayName", "provider="))]; AT = "org.kde.plasma.clipboard"; NO = ("discos", "energia", "telas"); OU = ("transf", "volume", "bluetooth", "redes", "brilho", "central")
    def cena(rot):
        longe4(); abrir_painel(); time.sleep(1); longe4(); foto(f"env-{rot}-central", 0.8); recortar(f"env-{rot}-central", PAINEL); fechar_painel(); time.sleep(0.6)
        for n, i in (("transf", AT), ("discos", DD), ("energia", EN), ("telas", TE)): abrir4(i); fechar4(); abrir4(i); longe4(); P4(f"env-{rot}-{n}", 0.6); fechar4()
        grade_(); longe4(); P4(f"env-{rot}-grade"); fechar4(); return todos4(f"env-{rot}")
    def ig(a, b, L, rot): C = {n: igual(f"env-{a}-{n}", f"env-{b}-{n}", PAINEL, 14) for n in L}; confere(rot, all(v[0] < 150 for v in C.values()), C)
    def outro(a, b, L, rot): C = {n: igual(f"env-{a}-{n}", f"env-{b}-{n}", PAINEL, 14)[0] for n in L}; confere(rot, all(v > 5000 for v in C.values()), C)
    espeta("curta"); transf4(); calar(); prova4("voltar"); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar(); calar(); cena("cru"); prova4("ativar"); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar(); calar(); cena("antes"); a = prefs(); r = candidata4(); confere(f"{BASE} → {CAND4}", f"serraos-pure-glass {CAND4}" in r, r); sessao4(); calar(); cena("depois"); confere("a atualização não mexe nas preferências", dif(a, prefs()) == [], dif(a, prefs()))
    ig("antes", "depois", OU, f"com a candidata, os outros painéis são iguais aos da {BASE}"); outro("antes", "depois", NO, "e os três novos mudaram (o caso de mudança conhecida da conta)")
    modo("aparelhos", "voltar"); cena("nativo"); ig("antes", "nativo", OU + NO, f"aparelhos voltar, na hora: tudo como na {BASE}"); log(ui("serraos-pure-glass estado", 60)[1]); modo("aparelhos", "ativar"); cena("religado"); ig("depois", "religado", NO, "aparelhos ativar: vestidos outra vez"); confere("ligar e desligar não deixa rastro", dif(a, prefs()) == [], dif(a, prefs()))
    prova4("voltar"); cena("cru2"); prova4("ativar"); ig("cru", "cru2", tuple(x for x in OU if x != "central") + NO, "controles voltar, na hora: tudo como numa sessão que já começou assim")
    r = vm(f"sudo pacman -U --noconfirm {WEB}/serraos-pure-glass-{BASE}-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass; pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", 120)[1]; confere(f"de volta à {BASE} pelo pacman", f"serraos-pure-glass {BASE}" in r and ("0 altered" in r or "0 arquivos alterados" in r or "0 arquivo alterado" in r), r); sessao4(); calar(); cena("volta"); confere("depois da volta: preferências iguais", dif(a, prefs()) == [], dif(a, prefs())); ig("antes", "volta", OU + NO, "depois da volta: tudo igual ao de antes")
LEP = 'if (!S.guarda.p) S.guarda.p = Qt.createQmlObject("import QtQml; import org.serraos.controles; QtObject { property bool v: Preferencia.aparelhosDoPlasma }", S); return S.guarda.p.v'
def trocas_(n=60):
    """a escolha do Plasma ou do SerraOS chega sempre ao Plasma? Idas e voltas com o painel aberto. Quando uma não chega, diz se o aviso saiu e se chega depois"""
    vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); systemd-run --user --collect -q --unit=escuta bash -c \"dbus-monitor --session \\\"type='signal',interface='org.kde.kconfig.notify'\\\" > /tmp/avisos.txt 2>&1\"", mostra=False); abrir4(TE); R = []
    AV = lambda: vm("grep -c 'path=/serraos-pure-glassrc' /tmp/avisos.txt", mostra=False)[1].strip()
    for k in range(n):
        m = ("voltar", "ativar")[k % 2]; a0 = AV(); ui(f"serraos-pure-glass aparelhos {m}", 60, mostra=False); time.sleep(0.9); p, t = S5(LEP), trajes_(); ok = p == (m == "voltar") and (t > 0) == (m == "ativar"); R.append(ok)
        if not ok: L = [(time.sleep(2), S5(LEP), trajes_())[1:] for _ in range(4)]; log("não chegou:", k, m, "preferência", p, "trajes", t, "| avisos antes e depois", a0, AV(), "| 2, 4, 6 e 8 s depois", L, vm("cat ~/.config/serraos-pure-glassrc; tail -n 12 /tmp/avisos.txt", mostra=False)[1])
    fechar4(); confere(f"{n} trocas de preferência, todas recebidas", all(R), R.count(False))
def volta_():
    """os três painéis: voltar ao Plasma e reativar, na mesma sessão, com o que se vê em cada um. Uma preferência perdida é anotada e repetida"""
    espeta("curta"); P = (("discos", DD), ("energia", EN), ("telas", TE)); R = []
    def estado(): r = {}; [(abrir4(t), longe4(), r.__setitem__(n, (trajes_(), janela_()[4])), fechar4()) for n, t in P]; return r
    ini = estado(); log("no começo:", ini); pref0 = vm("cat ~/.config/serraos-pure-glassrc", mostra=False)[1]
    for k in range(3):
        for m in ("voltar", "ativar"):
            for vez in (1, 2):
                ui(f"serraos-pure-glass aparelhos {m}", 60); time.sleep(1.5); e = estado(); ok = all((v[0] > 0) == (m == "ativar") for v in e.values()); R.append((m, vez, ok)); log(k, m, "vez", vez, "esperado", "vestidos" if m == "ativar" else "nativos", "observado", e); (log("PREFERÊNCIA PERDIDA", k, m) if not ok else None)
                if ok: break
            if k == 0: [(abrir4(t), longe4(), P4(f"volta-{m}-{n}", 0.5), fechar4()) for n, t in P]
    confere("os três voltam ao Plasma e são reativados, três vezes na mesma sessão", all(r[2] for r in R), R); f = estado(); confere("no fim, como no começo", f == ini, (ini, f)); confere("a preferência fica como estava", pref0 == vm("cat ~/.config/serraos-pure-glassrc", mostra=False)[1], pref0); tira("curta")
def muitas_(): trocas_(400)
def bateria_():
    """a bateria de teste do kernel: os painéis com bateria existem de verdade, com números inventados"""
    log(vm(f"curl -fsS {WEB}/test_power.ko -o ~/tp.ko && sudo insmod ~/tp.ko ac_online=on battery_status=charging battery_present=true battery_capacity=68 || sudo dmesg | tail -n 4; sleep 3; upower -d | grep -E 'Device|percentage|state|native|model' | head -40")); abrir4(EN); longe4(); P4("bat-carregando", 0.8); arvore_("bateria"); fechar4()
    vm("echo off | sudo tee /sys/module/test_power/parameters/ac_online; echo discharging | sudo tee /sys/module/test_power/parameters/battery_status; echo 22 | sudo tee /sys/module/test_power/parameters/battery_capacity; sleep 3"); abrir4(EN); longe4(); P4("bat-usando", 0.8); confere("com bateria: vestido", trajes_() > 4, trajes_()); fechar4()
def perfis_():
    """três perfis, por um serviço de faz de conta: o painel e o powerdevil são os de verdade"""
    log(vm(f"sudo systemctl mask --now power-profiles-daemon; curl -fsS {WEB}/ppd_falso.py -o ~/ppd_falso.py; sudo systemd-run --collect -q --unit=ppdfalso python3 /home/teste/ppd_falso.py; sleep 2; systemctl is-active ppdfalso; systemctl --user restart plasma-powerdevil; sleep 5; journalctl -u ppdfalso -b --no-pager -o cat | tail -n 5"))
    ui(PLASMA, mostra=False); time.sleep(18); assentar(); L = lambda: S5('const s = S.todos(S.painel(), (x) => x instanceof T.Slider && S.vista(x))[0]; const r = S.todos(S.painel(), (x) => ("activeProfile" in x) && S.vista(x))[0]; return s ? [s.value, r ? r.activeProfile : null, S.ret(s)] : null'); ped = lambda: vm("journalctl -u ppdfalso -b --no-pager -o cat | grep PEDIDO", mostra=False)[1].strip().splitlines()
    abrir4(EN); longe4(); P4("perfil-equilibrado", 0.8); arvore_("perfis"); a = L(); log(a); (clicar(round(a[2][0] + a[2][2] - 8), round(a[2][1] + a[2][3] / 2)) if a else None); time.sleep(1.5); longe4(); P4("perfil-desempenho"); b = L(); confere("clicar no fim da barra pede desempenho", b and b[1] == "performance" and ped()[-1:] == ["PEDIDO ActiveProfile performance"], (a, b, ped()))
    teclas("left"); time.sleep(1.5); P4("perfil-teclado"); c = L(); confere("a seta volta ao equilibrado", c and c[1] == "balanced", (c, ped())); SEG = lambda: (vm("sudo systemctl kill -s USR1 ppdfalso", mostra=False), time.sleep(2))
    HI = lambda: S5('return S.todos(S.painel(), (x) => ("iconSource" in x) && S.vista(x) && x.text).map((x) => x.text)'); SEG(); longe4(); P4("perfil-aplicativo"); d, h = L(), HI(); confere("o desempenho pedido por um aplicativo aparece com o nome dele, diferente da escolha manual", d and d[1] == "performance" and "Jogo de teste" in str(h), (d, h)); SEG(); d, h = L(), HI(); confere("solto o pedido, o perfil volta e a explicação sai", d and d[1] == "balanced" and not h, (d, h)); fechar4()
EST = lambda: ui("kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | grep -E 'Output|enabled|disabled|Geometry|priority|eplica'", 30)[1]
def saidas6(e=None):
    """nome → (ligada, prioridade, origem do espelho, x, largura)"""
    R = {}
    for b in re.split(r"(?m)^(?=Output:)", e or EST()):
        m = re.search(r"Output: (\d+) (\S+)", b)
        if m: g = re.search(r"Geometry: (-?\d+),-?\d+ (\d+)x", b); R[m[2]] = dict(id=int(m[1]), ligada="\tenabled" in b, prio=int((re.search(r"priority (\d+)", b) or [0, 0])[1]), espelho=int((re.search(r"replication source: ?(\d+)", b) or [0, 0])[1]), x=int(g[1]) if g else None, l=int(g[2]) if g else None)
    return R
def larg6(s=None): s = s or saidas6(); return max([v["x"] + v["l"] for v in s.values() if v["ligada"] and not v["espelho"]] or [2560])
def em6(x, y): mover(round(x * 2560 / larg6()), y)          # o ponteiro da VM cobre as telas todas juntas
def toque6(x, y): clicar(round(x * 2560 / larg6()), y)
def segunda(liga): vm(f"echo {'on' if liga else 'detect'} | sudo tee /sys/class/drm/card*-Virtual-2/status; sudo udevadm trigger -c change -s drm", mostra=False); time.sleep(6)
BOT = 'S.todos(S.painel(), (x) => x instanceof T.Button && x.modelData && S.vista(x))'
def botoes6(): return S5(f'return {BOT}.map((x) => {{ const d = S.todos(x, (y) => y.objectName === "serraos-traje" && ("este" in y))[0]; return [x.modelData.action, x.text, d && d.este ? d.este[0] : null, x.enabled, S.ret(x), d ? S.todos(d, (y) => ("lineCount" in y) && y.truncated).length : 0, x.Accessible.name] }})') or []
def foco6(): return S5('const f = S.popup().activeFocusItem; return f ? [f.text || String(f).slice(0, 30), f.visualFocus === true] : null')
LEG = {1: "Só externa", 2: "Só integrada", 3: "Espelhar", 4: "À esquerda", 5: "À direita"}
def tela2_():
    """uma saída → duas → uma, com o painel aberto o tempo todo; os cinco comandos conferidos no sistema, um por um"""
    log(vm("ls /sys/class/drm; lspci | grep -i -E 'vga|display'")[1]); abrir4(TE); longe4(); P4("t2-uma", 0.6); arvore_("uma tela"); h1 = janela_(); q = S5('const t = S.todos(S.painel(), (x) => x.objectName === "serraos-traje" && ("unica" in x))[0]; return [t.unica, t.contagem, t.fila.visible]'); confere("uma tela: a orientação, com a conta do KScreen", q == [True, 1, False], q)
    segunda(True); h2 = janela_(); q = S5("return S.bandeja.systemTrayState.activeApplet ? S.bandeja.systemTrayState.activeApplet.plasmoid.pluginName : null"); bs = botoes6(); longe4(); P4("t2-duas", 0.6); arvore_("duas telas"); confere("ligada a segunda, os cinco comandos aparecem sem fechar o painel", h2[0] and q == TE and len(bs) == 5 and all(b[3] for b in bs), (h1, h2, bs)); confere("ordem, nome e legenda seguem o comando real", [(b[0], b[2]) for b in bs] == list(LEG.items()) and all(b[1] and b[1] == b[6] for b in bs), bs)
    s0 = saidas6(); ref = min(s0, key=lambda k: s0[k]["id"]); log("a 'integrada' do KScreen aqui, por ser a de menor registro:", ref, "| a número 1 das Configurações, por ser a principal:", min(s0, key=lambda k: s0[k]["prio"] or 99), s0)
    for k, b in enumerate(bs): em6(*centro(b[4])); time.sleep(1.0); P4(f"t2-sobre-{k + 1}")
    R = {}
    def manda(a, tecla=False):
        b = next(x for x in botoes6() if x[0] == a); (S5(f'{BOT}.find((x) => x.modelData.action === {a}).forceActiveFocus(Qt.TabFocusReason); return 1'), time.sleep(0.3), P4(f"t2-tecla-{a}"), teclas("spc")) if tecla else toque6(*centro(b[4])); time.sleep(5); R[a] = saidas6(); log("depois de", LEG[a], R[a]); return R[a]
    def reabre(): fechar4(); abrir4(TE); time.sleep(0.5)
    manda(3); reabre(); manda(4); reabre(); manda(5, True); reabre(); V = "Virtual-1", "Virtual-2"
    confere("espelhar", any(v["espelho"] for v in R[3].values()), R[3]); e, d = R[4], R[5]; confere("esquerda e direita põem a outra tela em lados opostos", not any(v["espelho"] for v in list(e.values()) + list(d.values())) and (e[V[0]]["x"] < e[V[1]]["x"]) != (d[V[0]]["x"] < d[V[1]]["x"]), (e, d))
    R[0] = saidas6(); manda(1); so1 = [k for k, v in R[1].items() if v["ligada"]]; ui("kscreen-doctor output.Virtual-1.enable output.Virtual-2.enable output.Virtual-1.position.0,0 output.Virtual-2.position.2560,0 output.Virtual-1.priority.1 output.Virtual-2.priority.2", 30); time.sleep(6)
    reabre(); bs = botoes6(); manda(2); so2 = [k for k, v in R[2].items() if v["ligada"]]; confere("só externa e só integrada deixam ligadas telas diferentes, uma de cada vez", len(so1) == len(so2) == 1 and so1 != so2, (so1, so2, R[1], R[2])); log("QUEM FICA: só externa →", so1, "| só integrada →", so2, "| principal antes:", [k for k, v in R[0].items() if v["prio"] == 1])
    ui("kscreen-doctor output.Virtual-1.enable output.Virtual-2.enable output.Virtual-1.position.0,0 output.Virtual-2.position.2560,0 output.Virtual-1.priority.1 output.Virtual-2.priority.2", 30); time.sleep(6)
    # o mesmo comando, depois de o Plasma recomeçar com as duas telas ligadas: a "integrada" é a mesma?
    antes_ = list(so2); ui(PLASMA, mostra=False); time.sleep(20); assentar(); reabre(); manda(2); so3 = [k for k, v in R[2].items() if v["ligada"]]; log("A MESMA INTEGRADA? só integrada, antes de o Plasma recomeçar →", antes_, "| depois →", so3)
    ui("kscreen-doctor output.Virtual-1.enable output.Virtual-2.enable output.Virtual-1.position.0,0 output.Virtual-2.position.2560,0 output.Virtual-1.priority.1 output.Virtual-2.priority.2", 30); time.sleep(6); ui(PLASMA, mostra=False); time.sleep(20); assentar()
    reabre(); S5(f'{BOT}[3].forceActiveFocus(Qt.TabFocusReason); return 1'); time.sleep(0.4); f0 = foco6(); segunda(False); f1 = foco6(); h3 = janela_(); longe4(); P4("t2-volta", 0.5); confere("retirada a segunda com o teclado num comando: o painel segue aberto, o foco vai para a chave e a altura volta", h3[0] and h3[4] == h1[4] and f0[0] != f1[0] and "apresenta" in f1[0] and f1[1], (f0, f1, h1, h3)); teclas("spc"); time.sleep(1.2); P4("t2-apresenta"); q = S5('return S.todos(S.painel(), (x) => x instanceof T.Switch)[0].checked'); teclas("spc"); time.sleep(0.8); confere("e o Espaço liga o modo de apresentação", q is True, q); fechar4(); log(saidas6())
def tleit_():
    """leitura e texto grande com as duas telas"""
    segunda(True); T = []
    for cor, pp in (("escuro", "branco"), ("claro", "preto")):
        tema(cor); papel(f"/home/teste/papeis/{pp}.png"); time.sleep(2)
        for nv in ("high", "medium", "low", "off"): nivel(nv); abrir4(TE); leit6(T, f"tl-{cor}-{nv}", "duas telas", cor, nv); (em6(*centro(botoes6()[2][4])), time.sleep(0.8), foto(f"tl-{cor}-{nv}-sobre-inteira", 0.3)); T += [(v, x, c, "sob o ponteiro", cor, nv) for c, v, x in nossos6(f"tl-{cor}-{nv}-sobre")]; recortar(f"tl-{cor}-{nv}-sobre-inteira", PAINEL); fechar4()
        nivel("medium"); papel(MANTIQUEIRA); abrir4(TE); longe4(); P4(f"tl-{cor}-serra", 0.5); fechar4()
    juiz6(T, "duas telas"); texto_150(True); abrir4(TE); longe4(); P4("tl-150", 0.6); bs = botoes6(); w = janela_(); confere("150%: as cinco legendas inteiras, da mesma altura, e tudo dentro da janela", len(bs) == 5 and not any(b[5] for b in bs) and len({b[4][3] for b in bs}) == 1 and w[4] < 700, (bs, w)); segunda(False); longe4(); P4("tl-150-uma", 0.5); fechar4(); tema("escuro")
def diario_(): log("ALTURAS", vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-bandeja: altura' | tail -n 60", mostra=False)[1]); e = erros4c(); confere("nenhum erro dos controles no diário", e == "", e); quedas("no fim")
vm("mkdir -p ~/.config/QtProject; printf '[Rules]\nserraos.bandeja=true\n' >> ~/.config/QtProject/qtlogging.ini")
cenario4(QUAIS[0] not in ("cena", "integra"))
for n, f in (("cena", cena_), ("bateria", bateria_), ("perfis", perfis_), ("discos", discos_), ("leitura", leitura_), ("repouso", repouso_), ("integra", integra_), ("tela2", tela2_), ("tleit", tleit_), ("trocas", trocas_), ("muitas", muitas_), ("volta", volta_)):
    if n in QUAIS: parte(n, f)
(parte("diario", diario_) if "integra" not in QUAIS else None)
fim()
