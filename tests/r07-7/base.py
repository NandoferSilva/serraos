#!/usr/bin/env python3
"""Funções dos ensaios da 0.7 r6 sobre as de comum.py."""
from comum import *
import re
from PIL import Image, ImageChops

BOTAO = (2510, 20)
FORA = "'^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)'"
APP = "~/.config/plasma-org.kde.plasma.desktop-appletsrc"
CARTAO_X = 2560 - 15 - 374


def diario():
    """linhas do painel no diário (as da sessão atual do plasmashell)"""
    return vm("journalctl --user -b --no-pager -o cat | grep 'serraos-controle:'", mostra=False)[1].splitlines()


def conta():
    d = diario()
    return sum("aberta" in x for x in d), sum("fechada" in x for x in d), sum("acionado" in x for x in d)


def aberta():
    a, f, _ = conta()
    return a > f


def ultima():
    d = [x for x in diario() if "aberta" in x or "fechada" in x]
    return d[-1] if d else ""


def abrir_painel():
    if not aberta():
        clicar(*BOTAO)
        time.sleep(1)
    return aberta()


def fechar_painel():
    if aberta():
        teclas("esc", "esc")
        time.sleep(0.8)
    if aberta():
        clicar(*BOTAO)
        time.sleep(0.8)


def segurar(tecla, tempo):
    k = {"type": "qcode", "data": tecla}
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "key", "data": {"down": True, "key": k}}]}})
    time.sleep(tempo)
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "key", "data": {"down": False, "key": k}}]}})
    time.sleep(0.3)


def arrastar(x0, y0, x1, y1):
    mover(x0, y0)
    time.sleep(0.2)
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}})
    for i in range(1, 11):
        mover(x0 + (x1 - x0) * i // 10, y0 + (y1 - y0) * i // 10)
        time.sleep(0.05)
    time.sleep(0.2)
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}})


def G(g):
    x, y, w, h = [v.strip() for v in g.split(",")]
    return f"Object.assign({{}}, w.frameGeometry, {{x: {x}, y: {y}, width: {w}, height: {h}}})"


def brilho(v):
    ui(f"busctl --user call org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display SetBrightness iu {v} 1", mostra=False)
    time.sleep(1)


def script_kwin(corpo):
    ui("f=$(mktemp); cat > $f.js <<'J'\n" + corpo + "\nJ\n"
       "n=$(busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript s $f.js | awk '{print $2}'); "
       "busctl --user call org.kde.KWin /Scripting/Script$n org.kde.kwin.Script run >/dev/null", mostra=False)
    time.sleep(1)


def janela(filtro, acao):
    script_kwin('for (const w of workspace.windowList()) { if (w.normalWindow && (w.caption + w.resourceClass).indexOf("' + filtro + '") >= 0) { ' + acao + " } }")


def leitura():
    """o que o sistema diz, por fora do painel"""
    return ui("busctl --user get-property org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display Brightness; "
              "wpctl get-volume @DEFAULT_AUDIO_SINK@; busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited; "
              "loginctl show-session $XDG_SESSION_ID -p LockedHint -p Active; cut -d. -f1 /proc/uptime | wc -l; cat /proc/sys/kernel/random/boot_id", mostra=False)[1]


def painel_diz():
    d = [x for x in diario() if "sinal de" in x]
    return d[-1] if d else ""


def nao_perturbe():
    """o mesmo que o atalho global do Plasma (controle nativo)"""
    ui("busctl --user call org.kde.kglobalaccel /component/plasmashell org.kde.kglobalaccel.Component invokeShortcut s 'toggle do not disturb'", mostra=False)
    time.sleep(3.5)


def abrir_img(n):
    return Image.open(f"previa/r07-7-{n}.png").convert("RGB")


def igual(a, b, cx, tol=12):
    d = ImageChops.difference(abrir_img(a).crop(cx), abrir_img(b).crop(cx)).convert("L")
    n = sum(d.histogram()[tol + 1:])
    return n, f"maior diferença {d.getextrema()[1]}, pixels acima de {tol}: {n}"


def fixar():
    for k, v in (("Hora", "20:14"), ("Temperatura", "29")):
        ui(f"kwriteconfig6 --file serraos-topo-livrerc --group Teste --key {k} --notify -- {v}", mostra=False)
    time.sleep(2)


def custo(rotulo):
    vm("p=$(systemctl --user show -p MainPID --value plasma-plasmashell.service); a=$(awk '{print $14+$15}' /proc/$p/stat); sleep 60; b=$(awk '{print $14+$15}' /proc/$p/stat); "
       f"echo \"{rotulo}: $(( (b-a)*10 )) ms de processador em 60 s · $(awk '/^Pss:/{{print int($2/1024)}}' /proc/$p/smaps_rollup) MB (PSS)\"", 100)



TOPO = (120, 0, L, 40)          # sem o clima, que é o de verdade e muda
HORA = (1200, 0, 1360, 40)
X, Y = CARTAO_X, 44
NP, MUDO, BLOQUEAR, ENERGIA = (X + 328, Y + 96), (X + 38, Y + 220), (X + 65, Y + 307), (X + 300, Y + 307)
Y_BRILHO, Y_VOLUME = Y + 187, Y + 244
ACAO = {"encerrar": (X + 187, Y + 86), "suspender": (X + 187, Y + 142), "reiniciar": (X + 187, Y + 198), "desligar": (X + 187, Y + 254)}
SINO = (2275, 20)


def xv(v):
    return X + 38 + round(2.98 * v)


def som(vol="0.40"):
    # a VM não tem placa de som: saídas virtuais do PipeWire
    for _ in range(20):          # logo depois de entrar o PipeWire pode ainda não atender
        if vm("pactl info >/dev/null 2>&1", mostra=False)[0] == 0: break
        time.sleep(2)
    vm("pactl unload-module module-null-sink 2>/dev/null; sleep 1; for n in serra serra2; do pactl list short sinks | grep -qw $n || pactl load-module module-null-sink sink_name=$n sink_properties=device.description=$n; done; sleep 1; "
       f"pactl set-default-sink serra; wpctl set-volume @DEFAULT_AUDIO_SINK@ {vol}; pactl set-sink-volume serra2 55%; LC_ALL=C pactl info | grep Default; pactl list short sinks")
    time.sleep(1)


def vol():
    return vm("wpctl get-volume @DEFAULT_AUDIO_SINK@", mostra=False)[1].replace("Volume: ", "")


def bri():
    r = ui("busctl --user get-property org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display Brightness", mostra=False)[1]
    return int(r.split()[-1]) if r.split() else -1


def np():
    return "true" in ui("busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited", mostra=False)[1]


def ordens():
    return [x.split("ordem · ")[1] for x in diario() if "ordem ·" in x]


def bloqueada():
    return "true" in ui("busctl --user call org.freedesktop.ScreenSaver /ScreenSaver org.freedesktop.ScreenSaver GetActive", mostra=False)[1]


def boot():
    return vm("cat /proc/sys/kernel/random/boot_id", 15, False)[1]


def estado_qemu():
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        s.settimeout(8); s.connect("qmp.sock"); f = s.makefile("rw"); f.readline()
        for m in ("qmp_capabilities", "query-status"):
            f.write(json.dumps({"execute": m}) + "\n"); f.flush()
            while True:
                r = json.loads(f.readline())
                if "return" in r: break
        return r["return"]["status"]
    except Exception as e:
        return f"sem resposta ({type(e).__name__})"
    finally:
        s.close()


def energia():
    fechar_painel(); abrir_painel(); clicar(*ENERGIA); time.sleep(0.9)


def recortar(nome, cx=(1960, 0, 2560, 480)):
    Image.open(f"previa/r07-7-{nome}.png").convert("RGB").crop(cx).save(f"previa/r07-7-{nome}.png")


# ---------------------------------------------------------------- 0.7 r7
PLASMA = "systemctl --user restart plasma-plasmashell.service"
FAIXA, CENTRO = (1960, 0, 2560, 40), (1100, 0, 1460, 40)
CANCELAR, RECOLHER = (X + 187, Y + 165), (X + 342, Y + 34)
CFG = ("plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc kdeglobals kglobalshortcutsrc plasmanotifyrc")


def simbolos(desde=0): return vm("journalctl --user -b --no-pager -o cat | grep 'serraos-topo: símbolo'", mostra=False)[1].splitlines()[desde:]
def tem(parte, desde): return [x for x in simbolos(desde) if parte in x]
def mpris(m): return ui(f"busctl --user call org.mpris.MediaPlayer2.haruna /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player {m}", mostra=False)
def tocando(): return ui("busctl --user get-property org.mpris.MediaPlayer2.haruna /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player PlaybackStatus", mostra=False)[1]


def video():
    vm("ffmpeg -v error -y -f lavfi -i testsrc2=size=640x360:rate=24 -f lavfi -i sine=440 -t 600 -c:v libx264 -preset ultrafast -c:a aac teste.mp4; ls -l teste.mp4", 200)


def abrir_video():
    abrir("haruna /home/teste/teste.mp4"); time.sleep(12)
    janela("haruna", f"w.frameGeometry = {G('200, 300, 900, 600')};"); log("mídia:", tocando())


def fechar_video():
    janela("haruna", "w.closeWindow();"); time.sleep(3); vm("pkill haruna", mostra=False); time.sleep(11)


def candidata():
    """atualização como a do PC: por um repositório (só deste ensaio), com a troca da prova pelo pacote novo"""
    return vm("mkdir -p ~/r7 && cd ~/r7 && curl -fsSO http://10.0.2.2:8099/r7/lista && for f in $(cat lista); do curl -fsSO http://10.0.2.2:8099/r7/$f; done; rm lista; "
              "rm -f r7.*; repo-add -q r7.db.tar.gz *.pkg.tar.zst; printf '[options]\\nArchitecture = auto\\nSigLevel = Never\\n[r7]\\nServer = file:///home/teste/r7\\n' > ~/r7.conf; "
              "sudo pacman --config ~/r7.conf -Syu --noconfirm 2>&1 | tail -n 25; pacman -Q | grep serraos-", 300)[1]


def antigos(*nomes):
    """volta aos pacotes publicados, pelo mesmo comando que valeria no PC"""
    u = " ".join(p for p in PACOTES if any(n in p for n in nomes))
    return vm(f"sudo pacman -U --noconfirm {u} 2>&1 | tail -n 8; pacman -Q | grep serraos-", 300)[1]


def novo_login():
    fechar_painel()
    ui("busctl --user call org.kde.Shutdown /Shutdown org.kde.Shutdown logout", mostra=False)
    t0 = time.time()
    while time.time() - t0 < 240:       # a sessão gráfica tem de acabar de verdade antes de digitar a senha
        time.sleep(2)
        if vm("loginctl list-sessions --no-legend | grep teste | grep -c seat0; systemctl --user is-active plasma-workspace.target", mostra=False)[1].split() == ["0", "inactive"]: break
    log("sessão encerrada em", round(time.time() - t0), "s"); time.sleep(12)
    ok = entrar(); som(); fixar()
    # a VM não tem placa de vídeo e o KWin deixa o desfoque desligado a cada login: sem isto, o vidro dos
    # recortes sai sólido em qualquer nível (foi o que aconteceu na primeira entrega da r7)
    ui(DESF.format("loadEffect"), mostra=False); time.sleep(3); parado()
    return ok and vm("loginctl list-sessions --no-legend | grep teste | grep -c seat0", mostra=False)[1] == "1"


def guardar(nome):
    vm(f"rm -rf ~/{nome}; mkdir ~/{nome}; for f in {CFG}; do cp ~/.config/$f ~/{nome}/ 2>/dev/null; done; ls -A ~/.config/autostart > ~/{nome}/autostart 2>/dev/null; "
       f"systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > ~/{nome}/servicos", mostra=False)


def compara(a, b, arquivos=CFG + " autostart servicos"):
    """o que mudou entre duas cópias, sem as medidas que o Plasma regrava sozinho"""
    # fora também: os pares de atalhos que o KWin regrava em outra ordem a cada entrada, e as cores que a
    # Central de Aparência e o KDE recalculam do papel de parede
    return vm(f"for f in {arquivos}; do for d in {a} {b}; do grep -v -E {FORA} ~/$d/$f 2>/dev/null | "
              f"if [ $f = kglobalshortcutsrc ]; then grep ',' | grep -v _k_friendly_name; elif [ $f = kdeglobals ]; then grep -v -E '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)'; elif [ $f = plasma-org.kde.plasma.desktop-appletsrc ]; then grep -v '^$'; else cat; fi > /tmp/$d.txt; done; "
              f"diff /tmp/{a}.txt /tmp/{b}.txt | grep '^[<>]' | sed \"s/^/$f: /\"; done", mostra=False)[1]


def no_topo():
    """identificadores e ordem dos miniaplicativos do topo"""
    s = ui("""dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:panels().forEach(function (p) { if (p.location !== "top") return; p.currentConfigGroup = ["General"]; var o = String(p.readConfig("AppletOrder", "")).split(";"); print("TOPO " + o.map(function (i) { var w = p.widgetById(Number(i)); return i + "=" + (w ? w.type : "?"); }).join(" ") + " | total " + p.widgetIds.length); });' | grep -o 'TOPO [^"]*'""", mostra=False)[1]
    log(s); return s


def central_ok(rotulo, foto_=None):
    """um botão só; abre e fecha com o mouse e com o teclado, e abrir não muda nada"""
    t = no_topo(); a = (vol(), bri(), np()); n = len(ordens())
    confere(f"{rotulo}: um botão só da Central, antes do traço", t.count("org.serraos.controle") == 1 and "org.serraos.controle" in t.split(" | ")[0].split()[-2], t)
    clicar(*BOTAO); time.sleep(1); m1 = aberta()
    if foto_: parado_painel(); foto(foto_, 0.3)
    clicar(*BOTAO); time.sleep(1); m2 = aberta()
    # teclado: Super+Alt+P leva ao topo; Tab até o anel de foco chegar ao botão; Espaço
    parado(); foto("tab-base"); teclas("meta_l+alt+p"); time.sleep(0.8); m3 = False
    ali = (BOTAO[0] - 15, 4, BOTAO[0] + 15, 36)
    for i in range(30):
        teclas("tab", pausa=0.25); foto("tab-agora")
        if igual("tab-base", "tab-agora", ali, 30)[0] > 20:
            foto("tab-foco"); teclas("spc"); time.sleep(1); m3 = aberta(); break
    teclas("esc"); time.sleep(0.8); m4 = aberta(); fechar_painel()
    d = (vol(), bri(), np())
    confere(f"{rotulo}: abre e fecha com o mouse e com o teclado", m1 and not m2 and m3 and not m4, f"{m1} {m2} {m3} (Tab {i + 1}) {m4}")
    confere(f"{rotulo}: abrir não muda nada", a == d and len(ordens()) == n, f"{a} → {d} · ordens {ordens()[n:]}")


def parado_painel(): mover(X + 187, Y + 20); time.sleep(0.6)


def erros(rotulo):
    s = vm("journalctl --user -b --no-pager -o cat | grep -i -E 'serraos' | grep -i -E 'error|Binding loop|Cannot|Unable|unavailable|not a type' | grep -v -E 'símbolo |Microsoft OneDrive|Error Message' | sort | uniq -c | sort -rn | head -20")[1]
    confere(f"{rotulo}: sem erros no diário", s == "", s)
