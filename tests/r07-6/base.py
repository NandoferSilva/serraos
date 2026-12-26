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
    return Image.open(f"previa/r07-6-{n}.png").convert("RGB")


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



TOPO = (0, 0, L, 40)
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
    vm("for n in serra serra2; do pactl list short sinks | grep -qw $n || pactl load-module module-null-sink sink_name=$n sink_properties=device.description=$n; done; sleep 1; "
       f"pactl set-default-sink serra; wpctl set-volume @DEFAULT_AUDIO_SINK@ {vol}; pactl set-sink-volume serra2 55%; pactl list short sinks", mostra=False)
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
    Image.open(f"previa/r07-6-{nome}.png").convert("RGB").crop(cx).save(f"previa/r07-6-{nome}.png")


