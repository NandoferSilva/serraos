#!/usr/bin/env python3
"""0.7 r6: indicadores temporários da bandeja e mensagens do painel do OneDrive, na VM descartável.
Base igual à do PC (0.6.0, visual 0.8.0, prova 0.4.2, painel 0.1.7) → pacotes da r6 → volta à base."""
from base import *

NOVOS = ["serraos-pure-glass", "serraos-onedrive-painel"]
PLASMA = "systemctl --user restart plasma-plasmashell.service"
PAINEL = "systemctl --user restart 'app-serraos\\x2donedrive\\x2dpainel@autostart.service'"
FAIXA = (1960, 0, 2560, 40)          # do meio da direita até a borda
CENTRO = (1100, 0, 1460, 40)         # a hora


def topo(nome): return abrir_img(nome).crop((0, 0, L, 40))
def simbolos(desde=0): return vm("journalctl --user -b --no-pager -o cat | grep 'serraos-topo: símbolo'", mostra=False)[1].splitlines()[desde:]
def tem(parte, desde): return [x for x in simbolos(desde) if parte in x]


def posicao(sem, com):
    """o centro do item que entrou: o que está à direita dele não se mexe"""
    d = ImageChops.difference(abrir_img(sem).crop(FAIXA), abrir_img(com).crop(FAIXA)).convert("L").point(lambda v: 255 * (v > 40)).getbbox()
    return (FAIXA[0] + d[2] - 9, 20) if d else None


def mpris(m): return ui(f"busctl --user call org.mpris.MediaPlayer2.haruna /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player {m}", mostra=False)
def tocando(): return ui("busctl --user get-property org.mpris.MediaPlayer2.haruna /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player PlaybackStatus", mostra=False)[1]
def abrir_video():
    abrir("haruna /home/teste/teste.mp4"); time.sleep(12)
    janela("haruna", f"w.frameGeometry = {G('200, 300, 900, 600')};"); log("mídia:", tocando())
def fechar_video():
    janela("haruna", "w.closeWindow();"); time.sleep(3); vm("pkill haruna", mostra=False); time.sleep(11)


def meio(x, y): clicar(x, y, "middle"); time.sleep(1.5)


def midia(pre):
    """sem mídia → tocando → pausa → parado → fechado, nos dois fundos"""
    for t in ("escuro", "claro"):
        tema(t); parado(); foto(f"{pre}-{t}-sem", 0.5)
        abrir_video(); parado(); foto(f"{pre}-{t}-tocando", 0.5)
        mpris("Pause"); time.sleep(2); parado(); foto(f"{pre}-{t}-pausa", 0.5); a = tocando()
        mpris("Stop"); time.sleep(1.2); foto(f"{pre}-{t}-parado", 0); b = tocando()
        log("estados:", a, b); fechar_video(); parado(); foto(f"{pre}-{t}-fechado", 0.5)
        n, x = igual(f"{pre}-{t}-sem", f"{pre}-{t}-pausa", CENTRO); m, y = igual(f"{pre}-{t}-sem", f"{pre}-{t}-fechado", (0, 0, L, 40))
        confere(f"{pre} · {t}: a hora não se move com a mídia e o topo volta ao que era", n == 0 and m == 0, f"{x} · {y}")


preparar(); som(); papel(MANTIQUEIRA); fixar()
vm("which ffmpeg haruna lpadmin; ffmpeg -v error -y -f lavfi -i testsrc2=size=640x360:rate=24 -f lavfi -i sine=440 -t 600 -c:v libx264 -preset ultrafast -c:a aac teste.mp4; ls -l teste.mp4", 200)
vm("pacman -Q serraos-pure-glass serraos-visual serraos-prova-07 serraos-onedrive-painel plasma-workspace")
prova("ativar"); time.sleep(16); parado()
GEO = 'print("GEO: " + workspace.windowList().filter(w => w.dock).map(w => JSON.stringify(w.frameGeometry)).sort().join(" "));'
def geometria():
    script_kwin(GEO); return vm("journalctl --user -b --no-pager -o cat | grep GEO: | tail -n 1", mostra=False)[1]
vm(f"cp {APP} ~/antes-appletsrc; cp ~/.config/plasmashellrc ~/antes-plasmashellrc; cp ~/.config/serraos-topo-livrerc ~/antes-topo; ls -A ~/.config ~/.local/share > ~/antes-ls")

# o OneDrive de mentira: a conta e o serviço do ensaio, com as mensagens no formato do cliente 2.5.12
CONTA, SRV = "~/.config/serraos-onedrive/pessoal", "serraos-onedrive@pessoal.service"
INI, FIM = "Starting a sync with Microsoft OneDrive", "Sync with Microsoft OneDrive is complete"
CAB = "ERROR: Microsoft OneDrive API returned an error with the following message:"
DNS = "Could not resolve hostname on handle 5581C0DE"
CAIU = ["Cannot connect to the Microsoft OneDrive Service - Network Connection Issue: " + DNS, "", CAB, "  Error Message:       " + DNS, "",
        "Unable to reach the Microsoft OneDrive API service at this point in time, re-trying network tests based on applicable intervals"]
VOLTOU = "Internet connectivity to Microsoft OneDrive service has been restored"
def http(c, nome, motivo, cod): return [CAB, f"  Error Message:       HTTP request returned status code {c} ({nome})", f"  Error Reason:        {motivo}", f"  Error Code:          {cod}", "  API Request ID:      11111111-2222"]


def servico(reinicia="no"):
    vm(f"mkdir -p {CONTA} ~/.config/systemd/user/serraos-onedrive@.service.d; cat > ~/.config/systemd/user/serraos-onedrive@.service.d/teste.conf <<'C'\n[Service]\nExecStart=\nExecStart=/bin/bash /home/teste/onedrive-simulado.sh\nSyslogIdentifier=onedrive\nRestart={reinicia}\nNice=0\nIOSchedulingClass=none\nC\nsystemctl --user daemon-reload", mostra=False)


def cliente(linhas, fim="sleep infinity"):
    corpo = "\n".join("echo " + json.dumps(x) for x in linhas)
    vm(f"echo simulado > {CONTA}/refresh_token; sleep 2; cat > ~/onedrive-simulado.sh <<'C'\n{corpo}\n{fim}\nC\nsystemctl --user reset-failed {SRV}; systemctl --user restart {SRV}", mostra=False)


SNI = r'''cat > ~/sni.py <<'P'
import json, subprocess
def b(*a):
    r = subprocess.run(["busctl", "--user", "--json=short", *a], capture_output=True, text=True)
    return json.loads(r.stdout)["data"] if r.stdout.strip() else None
for x in b("get-property", "org.kde.StatusNotifierWatcher", "/StatusNotifierWatcher", "org.kde.StatusNotifierWatcher", "RegisteredStatusNotifierItems") or []:
    d, o = x.split("/", 1); o = "/" + o
    n = str(b("get-property", d, o, "org.kde.StatusNotifierItem", "IconName"))
    if "nedrive" in n: print(n, "|", b("get-property", d, o, "org.kde.StatusNotifierItem", "ToolTip")[2])
P'''
vm(SNI, mostra=False)
def nuvem(nome, icone, texto):
    time.sleep(8); s = vm("python3 ~/sni.py", mostra=False)[1]
    janela("nedrive", f"w.frameGeometry = {G('400, 300, 560, 420')}; workspace.activeWindow = w;"); parado(); foto(f"od-{nome}", 0.6)
    recortar(f"od-{nome}", (380, 280, 980, 740))
    confere(f"OneDrive · {nome}", f"serra-onedrive-{icone}" in s and s.strip().endswith(texto), s)
def janela_od():
    ui("serraos-onedrive-painel & sleep 4", mostra=False)


servico(); cliente([INI, FIM] + CAIU); ui(PAINEL, mostra=False); time.sleep(6); janela_od(); nuvem("antes-sem-rede", "offline", "Sem conexão")
cliente([INI, FIM]); janela("nedrive", "w.closeWindow();"); time.sleep(5)

# ================================================================ 1. antes: 0.6.0
log("######## 1. antes (0.6.0)")
midia("v060")

# ================================================================ 2. pacotes da r6
log("######## 2. r6")
r = vm("mkdir -p r6 && cd r6 && curl -fsSO http://10.0.2.2:8099/r6/lista && for f in $(cat lista); do curl -fsSO http://10.0.2.2:8099/r6/$f; done; rm lista; sudo pacman -U --noconfirm ./*.pkg.tar.zst 2>&1 | tail -n 3; pacman -Q serraos-pure-glass serraos-onedrive-painel", 200)[1]
confere("pacotes da r6 instalados", "pure-glass 0.6.1" in r and "painel 0.1.8" in r, r)
ui(PLASMA, mostra=False); time.sleep(20); ui(PAINEL, mostra=False); time.sleep(6)
n = len(simbolos()); midia("r6")
confere("mídia: os três estados com o desenho novo", tem("playing-symbolic → serra-media-play", n) and tem("paused-symbolic → serra-media-pause", n) and tem("stopped-symbolic → serra-media-stop", n), "\n".join(sorted(set(tem("media-playback", n)))))
for t in ("escuro", "claro"):
    a, b = posicao(f"v060-{t}-sem", f"v060-{t}-pausa"), posicao(f"r6-{t}-sem", f"r6-{t}-pausa")
    confere(f"mídia · {t}: mesma posição de antes", a and b and abs(a[0] - b[0]) <= 1, f"{a} {b}")

# ações nativas: dica, clique do meio (alterna), clique (abre), roda do mouse fica com o Plasma
tema("escuro"); abrir_video(); parado(); p = posicao("r6-escuro-sem", "r6-escuro-tocando"); log("ícone de mídia em", p)
a = tocando(); meio(*p); b = tocando(); foto("acao-pausa", 0.3); meio(*p); c = tocando()
confere("clique do meio pausa e retoma, como antes", "Playing" in a and "Paused" in b and "Playing" in c, f"{a} → {b} → {c}")
mover(1280, 700); time.sleep(1); mover(p[0] - 3, 18); time.sleep(0.3); mover(*p); time.sleep(2); foto("acao-dica", 0); s = ativa("dica da mídia"); confere("dica nativa aparece", "dicas: 0" not in s, s)
clicar(*p); time.sleep(2); foto("acao-aberto", 0.2); clicar(*p); time.sleep(1.5)
# volta ao topo pelo teclado: o anel do item continua
teclas("meta_l+alt+p"); time.sleep(0.8)
for _ in range(4): teclas("tab")
foto("acao-teclado", 0.3); teclas("esc"); time.sleep(0.5)
fechar_video()

# ================================================================ 3. os outros indicadores que a VM consegue mostrar
log("######## 3. outros indicadores")
def par(nome, liga, desliga, espera_=4):
    for t in ("escuro", "claro"):
        tema(t); parado(); foto(f"{nome}-{t}-sem", 0.5); liga(); time.sleep(espera_); parado(); foto(f"{nome}-{t}", 0.5); desliga(); time.sleep(espera_)
    parado(); foto(f"{nome}-fim", 0.5); log(nome, "posição", posicao(f"{nome}-claro-sem", f"{nome}-claro"), "volta igual:", igual(f"{nome}-claro-sem", f"{nome}-fim", FAIXA))
n = len(simbolos()); par("caps", lambda: teclas("caps_lock"), lambda: teclas("caps_lock"))
confere("Caps Lock: desenho novo", tem("→ serra-caps-lock", n), "\n".join(sorted(set(tem("keyboardindicator", n)))))
n = len(simbolos()); teclas("num_lock"); time.sleep(3); parado(); foto("num", 0.4); teclas("caps_lock"); time.sleep(3); parado(); foto("num-e-caps", 0.4); teclas("caps_lock"); teclas("num_lock"); time.sleep(3)
confere("Num Lock e os dois juntos ficam nativos", not tem("num-on-symbolic → serra", n) and not tem("combo-on-symbolic → serra", n), "\n".join(sorted(set(tem("keyboardindicator", n)))))

def pendrive(): 
    qmp({"execute": "blockdev-add", "arguments": {"driver": "raw", "node-name": "pen", "file": {"driver": "file", "filename": os.path.abspath("pendrive.img")}}},
        {"execute": "device_add", "arguments": {"driver": "usb-storage", "id": "pen0", "drive": "pen", "removable": True}})
def tirar_pendrive():
    qmp({"execute": "device_del", "arguments": {"id": "pen0"}}); time.sleep(3); qmp({"execute": "blockdev-del", "arguments": {"node-name": "pen"}})
n = len(simbolos()); par("usb", pendrive, tirar_pendrive, 8)
confere("pendrive: desenho de USB", tem("→ serra-drive-usb", n), "\n".join(sorted(set(tem("devicenotifier", n)))))

vm("sudo systemctl start cups; sudo lpadmin -p Teste -E -v file:/dev/null -m raw 2>&1; sudo cupsdisable Teste; lpstat -p")
time.sleep(5); n = len(simbolos())
par("impressora", lambda: vm("lp -d Teste rascunho.txt || (echo x > rascunho.txt; lp -d Teste rascunho.txt); lp -d Teste rascunho.txt"), lambda: vm("cancel -a Teste"), 8)
confere("impressora: desenho novo", tem("→ serra-printer", n), "\n".join(sorted(set(tem("printmanager", n)))))

n = len(simbolos())
def permanencia(v): ui(f"kwriteconfig6 --file kwinrc --group Plugins --key dwellclickerEnabled {v}; busctl --user call org.kde.KWin /KWin org.kde.KWin reconfigure", mostra=False)
par("permanencia", lambda: permanencia("true"), lambda: permanencia("false"), 6); ui("kwriteconfig6 --file kwinrc --group Plugins --key dwellclickerEnabled --delete", mostra=False)
log("clique por permanência:", "\n".join(sorted(set(tem("dwellclicker", n)))) or "não apareceu na VM")
vm("journalctl --user -b --no-pager -o cat | grep 'serraos-topo: símbolo' | sed 's/.*símbolo //' | sort | uniq -c | sort -rn")

# ---- texto a 150%, com a pausa à vista
tema("claro"); abrir_video(); mpris("Pause"); time.sleep(1)
fonte = vm("kreadconfig6 --file kdeglobals --group General --key font", mostra=False)[1]
ui('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; ' + PLASMA, mostra=False); time.sleep(18); fixar(); parado(); foto("texto150-pausa", 0.5)
fechar_video(); parado(); foto("texto150-sem", 0.5); confere("texto a 150%: a hora não se move", igual("texto150-sem", "texto150-pausa", (1000, 0, 1560, 40))[0] == 0, "")
ui((f'kwriteconfig6 --file kdeglobals --group General --key font --notify "{fonte}"' if fonte else "kwriteconfig6 --file kdeglobals --group General --key font --notify --delete") + "; " + PLASMA, mostra=False); time.sleep(18); fixar()

# ================================================================ 4. OneDrive
log("######## 4. OneDrive (cliente simulado)")
tema("claro"); janela_od()
cliente([INI, FIM] + CAIU); nuvem("sem-rede", "offline", "Sem conexão")
cliente([INI, FIM] + CAIU + [VOLTOU, INI]); nuvem("rede-voltou", "syncing", "Sincronizando…")
cliente([INI, FIM] + CAIU + [VOLTOU, INI, FIM]); nuvem("em-dia", "synced", "Tudo em dia")
cliente([INI, FIM] + CAIU + [CAB]); nuvem("sem-rede-e-erro-incerto", "offline", "Sem conexão")
cliente([INI, FIM, INI, FIM] + http(403, "Forbidden", "Access denied", "accessDenied")); nuvem("permissao", "error", "Precisa de atenção")
cliente([INI, FIM] + http(401, "Unauthorized", "Access token has expired", "InvalidAuthenticationToken")); nuvem("sessao", "error", "Precisa de atenção")
cliente([INI, FIM] + http(507, "Insufficient Storage", "Quota limit reached", "quotaLimitReached") + CAIU); nuvem("cota-e-sem-rede", "offline", "Sem conexão")
cliente([INI, FIM] + CAIU + ["ERROR: Was unable to reconnect to the Microsoft OneDrive service after 100 attempts!"]); nuvem("desistiu", "offline", "Sem conexão")
cliente([INI, FIM] + CAIU, "sleep 2; exit 1"); nuvem("servico-caiu", "error", "Precisa de atenção")
# pausa manual durante a queda: a pausa prevalece sobre a promessa de retomada
cliente([INI, FIM] + CAIU); time.sleep(6)
SNIP = "python3 - <<'P'\nimport json,subprocess\ndef b(*a):\n r=subprocess.run(['busctl','--user','--json=short',*a],capture_output=True,text=True); return json.loads(r.stdout)['data'] if r.stdout.strip() else None\nfor x in b('get-property','org.kde.StatusNotifierWatcher','/StatusNotifierWatcher','org.kde.StatusNotifierWatcher','RegisteredStatusNotifierItems'):\n d,o=x.split('/',1); o='/'+o\n if 'nedrive' not in str(b('get-property',d,o,'org.kde.StatusNotifierItem','IconName')): continue\n m=b('get-property',d,o,'org.kde.StatusNotifierItem','Menu')\n def acha(n):\n  i,p,f=n\n  if p.get('label',{}).get('data','').replace('_','')=='Pausar tudo': return i\n  for c in f:\n   r=acha(c['data'])\n   if r is not None: return r\n n=acha(b('call',d,m,'com.canonical.dbusmenu','GetLayout','iias','0','--','-1','0')[1]); subprocess.run(['busctl','--user','call',d,m,'com.canonical.dbusmenu','Event','isvu',str(n),'clicked','i','0','0'])\nP"
vm(SNIP, mostra=False); nuvem("pausa-manual", "paused", "Pausado")
vm(f"journalctl --user -u {SRV} -o cat --no-pager | tail -n 9")
confere("o registro do cliente continua com a causa", "resolve hostname" in vm(f"journalctl --user -u {SRV} -o cat --no-pager | tail -n 40", mostra=False)[1])
s = vm("journalctl --user -b --no-pager -o cat | grep -i -E 'serraos|SimboloTopo|simbolos.js|Main.qml' | grep -i -E 'error|TypeError|ReferenceError|Binding loop|Cannot|Unable|unavailable|not a type' | grep -v -E 'símbolo |Microsoft OneDrive|Error Message' | sort | uniq -c | sort -rn | head -20")[1]
confere("sem erros no diário", s == "", s)
janela("nedrive", "w.closeWindow();"); vm(f"systemctl --user disable --now {SRV}; rm -rf ~/.config/systemd/user/serraos-onedrive@.service.d ~/.config/serraos-onedrive ~/.config/serraos-onedrive-painelrc onedrive-simulado.sh; systemctl --user daemon-reload", mostra=False)

# ================================================================ 5. volta à base do PC
log("######## 5. volta")
r = vm(f"cd papeis; for f in {' '.join(x for x in PACOTES if 'pure-glass' in x or 'onedrive' in x)}; do curl -fsSO $f; done; sudo pacman -U --noconfirm serraos-pure-glass-0.6.0*.zst serraos-onedrive-painel-0.1.7*.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass serraos-onedrive-painel serraos-prova-07", 200)[1]
confere("volta à 0.6.0, ao painel 0.1.7, com a prova 0.4.2", "pure-glass 0.6.0" in r and "painel 0.1.7" in r and "prova-07 0.4.2" in r, r)
ui(PLASMA, mostra=False); time.sleep(20); ui(PAINEL, mostra=False); time.sleep(8); tema("claro"); fixar(); parado(); foto("volta-sem", 0.5)
abrir_video(); mpris("Pause"); time.sleep(2); parado(); foto("volta-pausa", 0.5)
d = igual("v060-claro-pausa", "volta-pausa", (2000, 0, 2560, 40)); log("topo com pausa, antes × depois da volta:", d)
fechar_video(); abrir_painel(); confere("a Central continua funcionando", aberta(), ultima()); fechar_painel()
r = vm(f"grep -v -E {FORA} ~/antes-appletsrc > /tmp/a; grep -v -E {FORA} {APP} | diff /tmp/a -; diff ~/antes-plasmashellrc ~/.config/plasmashellrc; diff ~/antes-topo ~/.config/serraos-topo-livrerc")[1]
confere("volta: painéis e preferências iguais", r == "", r)
fim()
