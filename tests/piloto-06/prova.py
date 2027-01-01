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
def no_disco(t, cod): return S5(f'const i = {ITEM}.find((x) => x.title.indexOf("{t}") >= 0); if (!i) return "sem a unidade"; {cod}')
def discos_():
    """o que muda de estado: montar, abrir, falhar ao remover, remover, desplugar. Tudo pelo painel, e conferido no sistema"""
    espeta("curta"); espeta("longa"); abrir4(DD); u = unidades(); confere("duas unidades, sem espaço antes de montar", len(u) == 2 and all(x[3] == 0 for x in u), u)
    p = no_disco("Fotografias", "return S.ret(S.todos(i, (x) => x instanceof T.ToolButton && S.vista(x))[0])"); clicar(*centro(p)); time.sleep(0.25); P4("dc-montando", 0.05); time.sleep(5); w = vm("findmnt -rno TARGET,FSTYPE | grep /run/media; pgrep -a dolphin; ps -eo args | grep -i [d]olphin | head -3", mostra=False)[1]; log("clique em Montar e abrir:", w); confere("Montar e abrir monta de verdade e abre o gerenciador no lugar certo", "Fotografias" in w and "dolphin" in w, w); foto("dc-dolphin"); vm("pkill dolphin", mostra=False); time.sleep(1); fechar4(); abrir4(DD); longe4(); P4("dc-montada", 0.6); u = unidades(); log(u)
    e = S5("const r = S.todos(S.painel(), (x) => x.objectName === 'serraos-espaco' && S.vista(x))[0]; return r ? [r.width, r.children[0].width] : null"); m = [x for x in u if "Fotografias" in x[0]][0]; df = vm("df -B1 --output=size,avail /run/media/teste/Foto* | tail -n 1", mostra=False)[1].split(); esp = 1 - m[2] / m[3]; confere("a barra segue os números que o Plasma escreve, e eles batem com o sistema", e and abs(e[1] / e[0] - esp) < 0.01 and abs(int(df[0]) - m[3]) < 3e7, (e, round(esp, 3), m[1], df))
    no_disco("Fotografias", "i.expand(); return 1"); time.sleep(1.2); longe4(); P4("dc-aberta", 0.5); no_disco("Fotografias", "i.collapse(); return 1"); time.sleep(0.8)
    vm("systemd-run --user --collect -q --unit=segura tail -f /run/media/teste/Foto*/fotografias-de-teste.bin; export XDG_RUNTIME_DIR=/run/user/$(id -u); systemd-run --user --collect -q --unit=segura bash -c 'exec tail -f /run/media/teste/Foto*/*.bin > /dev/null'", mostra=False); time.sleep(1); REM = "i.defaultActionButtonAction.trigger(); return i.defaultActionButtonAction.text"
    log(no_disco("Fotografias", REM)); time.sleep(5); longe4(); P4("dc-recusa", 0.4); u = unidades(); mt = vm("findmnt -rno TARGET | grep -c /run/media", mostra=False)[1].strip(); confere("remoção recusada: a mensagem é a do Plasma, a unidade continua montada e nada se anuncia como pronto", mt == "1" and len(u) == 2 and "segurança" not in str([x[1] for x in u]), (mt, u))
    vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); systemctl --user stop segura", mostra=False); time.sleep(1); log(no_disco("Fotografias", REM)); time.sleep(0.5); P4("dc-removendo", 0.1); time.sleep(4); longe4(); P4("dc-removida", 0.4); u = unidades(); mt = vm("findmnt -rno TARGET | grep -c /run/media", mostra=False)[1].strip(); confere("removida com o sistema já desmontado; a outra unidade não mudou", mt == "0" and [x[1] for x in u if x[0] == "PENDRIVE"] == [""], (mt, u))
    tira("longa"); u = unidades(); longe4(); P4("dc-resta", 0.4); confere("desplugada a comprida, sobra só a outra", [x[0] for x in u] == ["PENDRIVE"], u)
    fechar4(); abrir4(DD); mover(1200, 1000); teclas("down"); time.sleep(0.4); P4("dc-teclado"); log("foco:", S5("const f = S.popup().activeFocusItem; return f ? [String(f).slice(0, 40), f.title || f.text || ''] : null")); teclas("ret"); time.sleep(5); mt = vm("findmnt -rno TARGET | grep /run/media", mostra=False)[1].strip(); confere("pelo teclado: seta e Enter montam a unidade", "PENDRIVE" in mt, mt); vm("pkill dolphin", mostra=False); fechar4()
    texto_150(True); abrir4(DD); longe4(); P4("dc-150", 0.6); log("150:", unidades()); fechar4(); espeta("longa"); abrir4(DD); longe4(); P4("dc-150-duas", 0.6); fechar4(); texto_150(False); tira("curta"); time.sleep(1); abrir4(DD); tira("longa"); time.sleep(1); longe4(); P4("dc-vazio-depois"); h = janela_(); fechar4(); abrir4(DD); confere("lista vazia: a mesma altura ao esvaziar e ao abrir", h == janela_(), (h, janela_())); fechar4()
def leitura_():
    """o pior fundo: escuro sobre branco puro e claro sobre preto"""
    T = []; espeta("curta"); espeta("longa"); abrir4(DD); no_disco("PENDRIVE", "i.defaultActionButtonAction.trigger(); return 1"); time.sleep(5); vm("pkill dolphin", mostra=False); fechar4(); inibe(True)
    for cor, pp in (("escuro", "branco"), ("claro", "preto")):
        tema(cor); papel(f"/home/teste/papeis/{pp}.png"); time.sleep(2)
        for nv in ("high", "medium", "off"):
            nivel(nv)
            for q_, t in (("discos", DD), ("energia", EN), ("telas", TE)):
                abrir4(t); (no_disco("PENDRIVE", "i.expand(); return 1") if t == DD else None); time.sleep(1); longe4(); n = f"lt-{cor}-{nv}-{q_}"; foto(n + "-inteira", 0.6); T += [(v, x, q, q_, cor, nv) for q, v, x in contraste4(n)]; Image.open(PRE4 + n + "-inteira.png").crop(PAINEL).save(PRE4 + n + ".png"); fechar4()
    for k in sorted(T)[:24]: log("  ", k)
    confere(f"{len(T)} leituras: textos 4,5 ou mais, barras e chaves 3 ou mais", not [k for k in T if k[0] < (4.48 if k[2] == "texto" else 2.98)], [k for k in sorted(T) if k[0] < (4.48 if k[2] == "texto" else 2.98)]); nivel("medium"); tema("escuro"); papel(MANTIQUEIRA); inibe(False); tira("curta"); tira("longa")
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
    calar = lambda: vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); prefs = lambda: vm(PREFS + "; [ -f serraos-pure-glassrc ] && { echo '## pg'; cat serraos-pure-glassrc; }", mostra=False)[1].splitlines(); dif = lambda p, q: sorted((set(p) - set(q)) | set("+" + x for x in set(q) - set(p))); AT = "org.kde.plasma.clipboard"; NO = ("discos", "energia", "telas"); OU = ("grade", "transf", "volume", "bluetooth", "redes", "brilho", "central")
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
def tela2_():
    """uma segunda saída da placa virtual: o painel oferece as disposições do Plasma. Só troca e volta, na VM"""
    log(vm("ls /sys/class/drm; echo on | sudo tee /sys/class/drm/card*-Virtual-2/status; sudo udevadm trigger -c change -s drm; sleep 6; cat /sys/class/drm/card*-Virtual-2/modes | head -3; lspci | grep -i -E 'vga|display'")); EST = lambda: ui("kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | grep -E 'Output|enabled|disabled|Geometry|priority|eplica'", 30)[1]
    log(EST()); abrir4(TE); longe4(); P4("tela2", 0.8); arvore_("tela2"); B = lambda: S5('return S.todos(S.painel(), (x) => x instanceof T.Button && S.vista(x)).map((x) => [x.text || x.Accessible.name, x.enabled, S.ret(x)])'); bs = B(); log(bs)
    if not (bs and bs[0][1]): log("a segunda saída não apareceu"); return
    REPL = lambda e: [x != "0" for x in re.findall(r"replication source: ?(\d+)", e)]; LARG = lambda e: max(int(x) + int(w) for (x, w), r in zip(re.findall(r"Geometry: (\d+),\d+ (\d+)x\d+", e), REPL(e)) if not r)      # espelhada, a segunda ocupa o lugar da primeira; E_ = {}
    for k in (2, 4):                          # o ponteiro da VM cobre as duas telas juntas: espelhar, estender à direita
        x, y = centro(bs[k][2]); x = round(x * 2560 / LARG(EST())); mover(x, y); time.sleep(0.9); P4(f"tela2-sobre-{k}"); clicar(x, y); time.sleep(5); E_[k] = EST(); log("depois de", bs[k][0], E_[k]); P4(f"tela2-depois-{k}"); log("painel aberto:", janela_()); fechar4(); abrir4(TE)
    confere("espelhar e estender, pelo painel, chegam ao sistema", any(REPL(E_[2])) and not any(REPL(E_[4])) and LARG(E_[4]) == 3584, (E_[2], E_[4]))
    fechar4(); log(vm("echo detect | sudo tee /sys/class/drm/card*-Virtual-2/status; sudo udevadm trigger -c change -s drm; sleep 5", mostra=False)); log(EST()); abrir4(TE); longe4(); P4("tela2-sem"); log(B()); fechar4()
def diario_(): log("ALTURAS", vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-bandeja: altura' | tail -n 60", mostra=False)[1]); e = erros4c(); confere("nenhum erro dos controles no diário", e == "", e); quedas("no fim")
vm("mkdir -p ~/.config/QtProject; printf '[Rules]\nserraos.bandeja=true\n' >> ~/.config/QtProject/qtlogging.ini")
cenario4(QUAIS[0] not in ("cena", "integra"))
for n, f in (("cena", cena_), ("bateria", bateria_), ("perfis", perfis_), ("discos", discos_), ("leitura", leitura_), ("repouso", repouso_), ("integra", integra_), ("tela2", tela2_)):
    if n in QUAIS: parte(n, f)
(parte("diario", diario_) if "integra" not in QUAIS else None)
fim()
