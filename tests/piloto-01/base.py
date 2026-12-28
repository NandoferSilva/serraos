#!/usr/bin/env python3
"""Piloto 01: o que os ensaios da bandeja têm em comum. Só na VM, com dados fictícios."""
import os, sys, traceback, json, re
AQP = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQP, "..", "min-08", "candidata.py"); FP = open(C).read()
exec(compile(FP[:FP.index("\npreparar(com_prova=False)")], C, "exec"))
from PIL import ImageStat
N = [0]; LIDAS = 0
MI, BT, AT, VO = "org.kde.plasma.mediacontroller", "org.kde.plasma.bluetooth", "org.kde.plasma.clipboard", "org.kde.plasma.volume"
DIR = (1980, 0, 2560, 700); ALTA = (1700, 0, 2560, 1040)
PRE = "previa/r07-7-"
PAP = "/home/teste/papeis"
def script(js): return vm("cat > /tmp/s.js <<'J'\n" + js + "\nJ\nexport XDG_RUNTIME_DIR=/run/user/$(id -u); dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript \"string:$(cat /tmp/s.js)\"", mostra=False)[1]
NAS = 'panels().forEach(function (p) { p.widgets().forEach(function (w) { if (w.type === "org.serraos.sonda") { w.currentConfigGroup = ["General"]; %s } }); });'
def cmd(v, a="", b="", espera=0.5, mostra=False):
    N[0] += 1; n = N[0]; script(NAS % f'w.writeConfig("comando", "{n};{v};{a};{b}");'); r = ""
    for _ in range(12):
        time.sleep(espera); r = vm(f"journalctl --user -b --no-pager -o cat | sed -n '/SONDA #{n} /,/^[^ ]*SONDA #{n+1} /p' | head -60", mostra=False)[1]
        if "→" in r: break
    r = r.split("→", 1)[-1].strip().split("\nConnection ")[0].split("Received disconnect")[0].strip()
    if mostra: log(f"[sonda {v} {a} {b}]", r)
    return r
def medida():
    for _ in range(3):
        try: return json.loads(cmd("medida").split("\n")[0])
        except ValueError: time.sleep(1)
    return dict(x=0, y=0, w=0, h=0, uw=0, uh=0, vis=False, qual="?", pads=[])
def lugar(m): return m["y"], 2560 - m["x"] - m["w"], m["w"], m["h"]
def pt4(r): x, y, w, h = [int(v) for v in r.split()[0].split(",")]; return x, y, w, h
def toca(v, nome, e=0.9): r = cmd(v, nome); x, y, _, _ = pt4(r); clicar(x, y); time.sleep(e); return x, y
def abre_(i, e=1.4): r = cmd("abrir", i); time.sleep(e); return "true" in r
def fecha_(): cmd("fechar"); longe()
def parte(nome, f):
    log("########", nome)
    try: f()
    except Exception: log("QUEBROU", traceback.format_exc()[-1500:]); confere(f"trecho: {nome}", False)
    try: fecha_()
    except Exception: log("QUEBROU ao fechar")
    global LIDAS; r = registro_b(); log("diário da prova:", "\n".join(r[LIDAS:][-45:])); LIDAS = len(r)
def reabrir(e=20): ui(PLASMA, mostra=False); time.sleep(e); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5); longe()
def registro_b(): return vm("journalctl --user -b --no-pager -o cat | grep 'serraos-bandeja:'", mostra=False)[1].splitlines()
def avisos_qml(): return vm("journalctl --user -b --no-pager -o cat | grep -E 'org.serraos.bandeja|serraos-bandeja: (sem|painel|o mini)' | grep -v 'moldura ligada' | sort | uniq -c | sort -rn | head -20", mostra=False)[1]
# ---- tocadores de faz de conta
def tocadores(*quais):
    vm("systemctl --user stop tocadores 2>/dev/null; true", mostra=False); time.sleep(1.5)
    if quais: vm("systemd-run --user --collect -q --unit=tocadores python3 /home/teste/tocadores.py " + " ".join(f"'{q}'" for q in quais), mostra=False); time.sleep(2.5)
def muda(t, **k): ui(f"cat > /tmp/m.json <<'J'\n{json.dumps(k)}\nJ\npython3 -c \"import dbus; dbus.SessionBus().get_object('org.mpris.MediaPlayer2.{t}', '/org/mpris/MediaPlayer2').Muda(open('/tmp/m.json').read(), dbus_interface='org.serra.Teste')\"", mostra=False); time.sleep(0.9)
def ordens_t(): r = vm("cat /tmp/ordens.txt 2>/dev/null; rm -f /tmp/ordens.txt", mostra=False)[1].splitlines(); return [x for x in r if x.strip()]
SIMPLES = "serraA=Tocador A=firefox=simples"
SERRA, MUSICA = "serraA=Tocador A=firefox", "serraB=Música=org.kde.elisa"
CAPAS = "file:///home/teste/capas/"
IPE = dict(n=1, titulo="Caminho dos ipês", autor="Serra Filmes", capa=CAPAS + "larga.jpg", dur=1501)
CENAS = dict(video=(IPE, {}), longo=(dict(n=2, titulo="Luz da manhã nas montanhas da Mantiqueira • A travessia completa", autor="Serra Filmes", capa=CAPAS + "larga2.jpg", dur=382), {}),
             longuissimo=(dict(n=3, titulo="Um título muito comprido, com muitas palavras, para ver o que acontece quando ele não cabe nas três linhas que o painel oferece e precisa continuar acessível de outro jeito, sem empurrar o resto do painel para fora da tela", autor="Serra Filmes", capa=CAPAS + "larga2.jpg", dur=382), {}),
             semcapa=(dict(n=4, titulo="Entre picos", autor="Serra Filmes", dur=256), {}), quadrada=(dict(n=5, titulo="Maré alta", autor="Costa Sul", album="Marés", capa=CAPAS + "quadrada.png", dur=212), {}),
             pequena=(dict(n=6, titulo="Capa pequena", autor="Costa Sul", capa=CAPAS + "pequena.png", dur=212), {}), minuscula=(dict(n=7, titulo="Capa minúscula", autor="Costa Sul", capa=CAPAS + "minuscula.png", dur=212), {}),
             falta=(dict(n=8, titulo="Capa que não existe", autor="Costa Sul", capa=CAPAS + "nao-existe.png", dur=212), {}),
             semtempo=(dict(n=9, titulo="Rádio Serra"), dict(CanGoNext=False, CanGoPrevious=False, CanSeek=False, MinimumRate=1.0, MaximumRate=1.0)),
             semacoes=(dict(n=10, titulo="Sem ações", autor="Costa Sul", dur=212), dict(CanGoNext=False, CanGoPrevious=True, CanSeek=False, CanQuit=False, CanRaise=False, MinimumRate=1.0, MaximumRate=1.0)))
PADRAO = dict(CanGoNext=True, CanGoPrevious=True, CanSeek=True, MinimumRate=0.25, MaximumRate=2.0, CanQuit=True, CanRaise=True, PlaybackStatus="Paused", Rate=1.0)
def cena_t(nome, t="serraA", pos=60, **mais): f, k = CENAS[nome]; muda(t, **{**PADRAO, **k, **mais, "faixa": f, "pos": pos}); time.sleep(0.8)
# ---- Bluetooth de faz de conta
def bt(m, *a): return vm(f"sudo busctl call org.bluez /teste org.serra.Teste {m} " + " ".join(str(x) for x in a), mostra=False)
def bluez(n=3): return vm(f"sudo systemctl stop bluezfalso 2>/dev/null; sudo systemd-run --collect -q --unit=bluezfalso python3 /home/teste/bluez_falso.py {n}; sleep 4; systemctl is-active bluezfalso || sudo journalctl -u bluezfalso -b --no-pager -o cat | tail -n 6", 60, True)[1]
def vidro_em(im, cx):
    """quanto das listras do papel ainda se lê através do painel: com desfoque, quase nada"""
    r = im.crop(cx).convert("L"); w, h = r.size; px = r.load(); linha = [sum(px[x, y] for y in range(h)) / h for x in range(w)]
    return round(sum(abs(linha[i] - linha[i - 1]) for i in range(1, w)) / (w - 1), 2)
def tiro(nome): qmp({"execute": "screendump", "arguments": {"filename": f"{os.getcwd()}/{nome}.ppm", "format": "ppm"}})
def instalar_tudo():
    """o que o PC tem hoje: 0.7.5, com as miniaturas e a Central; mais a sonda, que não faz parte da prova"""
    preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
    vm("cd ~ && curl -fsSO http://10.0.2.2:8099/serraos-pure-glass-0.7.5-1-x86_64.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-pure-glass-0.7.5-1-x86_64.pkg.tar.zst 2>&1 | tail -n 1")
    ui("serraos-pure-glass central ativar", 60); time.sleep(16); ui("serraos-pure-glass miniaturas ativar", 60); time.sleep(16); fx_preparar()
    vm("printf '[Rules]\\nserraos.bandeja.debug=true\\nserraos.controle.debug=true\\nserraos.calendario.debug=true\\nserraos.miniaturas=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml; mkdir -p ~/oceano; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o ~/oceano/1-Oceano.webm; "
       "for f in tocadores.py bluez_falso.py rfkfalso.py; do curl -fsS http://10.0.2.2:8099/$f -o ~/$f; done; mkdir -p ~/capas; cd ~/capas && for f in larga.jpg larga2.jpg quadrada.png pequena.png minuscula.png; do curl -fsSO http://10.0.2.2:8099/$f; done; "
       "cd /tmp && curl -fsS http://10.0.2.2:8099/ferramentas.tar | tar x && sudo cp -r /tmp/ferr/qml/* /usr/lib/qt6/qml/ && mkdir -p ~/.local/share/plasma/plasmoids && cp -r /tmp/ferr/sonda ~/.local/share/plasma/plasmoids/org.serraos.sonda; sudo pacman -S --noconfirm --needed python-dbus python-gobject krunner 2>&1 | tail -n 1", 300)
    vm("sudo cp /tmp/ferr/rfk.so /usr/lib/rfk.so; sudo systemctl mask --now bluetooth; sudo systemd-run --collect -q --unit=rfkfalso python3 /home/teste/rfkfalso.py; mkdir -p ~/.config/systemd/user/plasma-plasmashell.service.d; printf '[Service]\\nEnvironment=LD_PRELOAD=/usr/lib/rfk.so\\n' > ~/.config/systemd/user/plasma-plasmashell.service.d/rfk.conf; systemctl --user daemon-reload; systemctl is-active rfkfalso; cat ~/.config/systemd/user/plasma-plasmashell.service.d/rfk.conf"); bluez()
    novo_login(); som(); script('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda"); });'); time.sleep(6)
def prova_pacote(): r = vm("cd ~ && curl -fsSO http://10.0.2.2:8099/serraos-pure-glass-candidata.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-pure-glass-candidata.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass")[1]; return r
def prova_b(a): r = ui("serraos-pure-glass " + ("" if a == "estado" else "bandeja ") + a, 120)[1]; time.sleep(18 if a != "estado" else 0); (fixar(), ui(DESF.format("loadEffect"), mostra=False), time.sleep(1.5), longe()) if a != "estado" else None; return r
def gravado(): return vm("awk '/^\\[/{g=$0} /^popup(Width|Height)=/{print g, $0}' " + APP, mostra=False)[1].splitlines()
def texto_150(liga):
    ui(('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; ' if liga else "kwriteconfig6 --file kdeglobals --group General --key font --notify --delete; ") + PLASMA, mostra=False); time.sleep(20); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5); longe()
