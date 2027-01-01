#!/usr/bin/env python3
"""Piloto 06, rodada 1: Discos e dispositivos, Gerenciamento de energia e Configurações da tela com o acabamento da 0.7.16-1. Só na VM: as unidades são arquivos
descartáveis, a bateria é a de teste do próprio kernel, e a segunda tela é uma placa virtual. Nada do computador que hospeda entra aqui.
PARTES: cena (cada destino, antes e depois, na mesma VM), bateria, tela2."""
import os, socket, json as js_
AQ_ = os.path.dirname(os.path.abspath(__file__)); D4 = os.path.join(AQ_, "..", "piloto-04"); exec(compile(open(os.path.join(D4, "base4.py")).read(), os.path.join(D4, "base4.py"), "exec"))
QUAIS = (os.environ.get("PARTES") or "cena").split(); DD, EN, TE = "org.kde.plasma.devicenotifier", "org.kde.plasma.battery", "org.kde.kscreen"; BASE = "0.7.16-1"; os.environ["ROT"] = ""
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
def bateria_():
    """a bateria de teste do kernel: os painéis com bateria existem de verdade, com números inventados"""
    log(vm(f"curl -fsS {WEB}/test_power.ko -o ~/tp.ko && sudo insmod ~/tp.ko ac_online=on battery_status=charging battery_present=true battery_capacity=68 || sudo dmesg | tail -n 4; sleep 3; upower -d | grep -E 'Device|percentage|state|native|model' | head -40")); abrir4(EN); longe4(); P4("bat-carregando", 0.8); arvore_("bateria"); fechar4()
    vm("echo off | sudo tee /sys/module/test_power/parameters/ac_online; echo discharging | sudo tee /sys/module/test_power/parameters/battery_status; echo 22 | sudo tee /sys/module/test_power/parameters/battery_capacity; sleep 3"); abrir4(EN); longe4(); P4("bat-usando", 0.8); confere("com bateria: vestido", trajes_() > 4, trajes_()); fechar4()
def perfis_():
    """três perfis, por um serviço de faz de conta: o painel e o powerdevil são os de verdade"""
    log(vm(f"sudo systemctl mask --now power-profiles-daemon; curl -fsS {WEB}/ppd_falso.py -o ~/ppd_falso.py; sudo systemd-run --collect -q --unit=ppdfalso python3 /home/teste/ppd_falso.py; sleep 2; systemctl is-active ppdfalso; systemctl --user restart plasma-powerdevil; sleep 5; journalctl -u ppdfalso -b --no-pager -o cat | tail -n 5"))
    ui(PLASMA, mostra=False); time.sleep(18); assentar(); L = lambda: S5('const s = S.todos(S.painel(), (x) => x instanceof T.Slider && S.vista(x))[0]; const r = S.todos(S.painel(), (x) => ("activeProfile" in x) && S.vista(x))[0]; return s ? [s.value, r ? r.activeProfile : null, S.ret(s)] : null'); ped = lambda: vm("journalctl -u ppdfalso -b --no-pager -o cat | grep PEDIDO", mostra=False)[1].strip().splitlines()
    abrir4(EN); longe4(); P4("perfil-equilibrado", 0.8); arvore_("perfis"); a = L(); log(a); (clicar(round(a[2][0] + a[2][2] - 8), round(a[2][1] + a[2][3] / 2)) if a else None); time.sleep(1.5); longe4(); P4("perfil-desempenho"); b = L(); confere("clicar no fim da barra pede desempenho", b and b[1] == "performance" and ped()[-1:] == ["PEDIDO ActiveProfile performance"], (a, b, ped()))
    teclas("left"); time.sleep(1.5); P4("perfil-teclado"); c = L(); confere("a seta volta ao equilibrado", c and c[1] == "balanced", (c, ped())); SEG = lambda *x: vm("sudo busctl call org.freedesktop.UPower.PowerProfiles /org/freedesktop/UPower/PowerProfiles org.serra.Teste segurar ss " + " ".join(shlex.quote(y) for y in x))
    SEG("Jogo de teste", "partida em andamento"); time.sleep(1.5); longe4(); P4("perfil-aplicativo"); SEG("", ""); time.sleep(1); d = L(); confere("o pedido de um aplicativo sai e o perfil volta", d and d[1] == "balanced", d); fechar4()
def tela2_():
    """uma segunda saída da placa virtual: o painel oferece as disposições do Plasma. Só troca e volta, na VM"""
    log(vm("ls /sys/class/drm; echo on | sudo tee /sys/class/drm/card*-Virtual-2/status; sudo udevadm trigger -c change -s drm; sleep 6; cat /sys/class/drm/card*-Virtual-2/modes | head -3; lspci | grep -i -E 'vga|display'")); EST = lambda: ui("kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | grep -E 'Output|enabled|disabled|Geometry|priority|eplica'", 30)[1]
    log(EST()); abrir4(TE); longe4(); P4("tela2", 0.8); arvore_("tela2"); B = lambda: S5('return S.todos(S.painel(), (x) => x instanceof T.Button && S.vista(x)).map((x) => [x.text || x.Accessible.name, x.enabled, S.ret(x)])'); bs = B(); log(bs)
    if not (bs and bs[0][1]): log("a segunda saída não apareceu"); return
    for k in (2, 4):                          # espelhar, estender à direita
        mover(*centro(bs[k][2])); time.sleep(0.9); P4(f"tela2-sobre-{k}"); clicar(*centro(bs[k][2])); time.sleep(5); log("depois de", bs[k][0], EST()); P4(f"tela2-depois-{k}"); log("painel aberto:", janela_()); fechar4(); abrir4(TE)
    fechar4(); log(vm("echo detect | sudo tee /sys/class/drm/card*-Virtual-2/status; sudo udevadm trigger -c change -s drm; sleep 5", mostra=False)); log(EST()); abrir4(TE); longe4(); P4("tela2-sem"); log(B()); fechar4()
def diario_(): log("ALTURAS", vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-bandeja: altura' | tail -n 60", mostra=False)[1]); e = erros4c(); confere("nenhum erro dos controles no diário", e == "", e); quedas("no fim")
vm("mkdir -p ~/.config/QtProject; printf '[Rules]\nserraos.bandeja=true\n' >> ~/.config/QtProject/qtlogging.ini")
cenario4(QUAIS != ["cena"])
for n, f in (("cena", cena_), ("bateria", bateria_), ("perfis", perfis_), ("tela2", tela2_)):
    if n in QUAIS: parte(n, f)
parte("diario", diario_)
fim()
