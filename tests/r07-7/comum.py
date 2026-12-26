#!/usr/bin/env python3
"""Funções comuns dos ensaios da r07-7: comandos por SSH (porta só do teste), ponteiro e teclas
pelo QEMU, fotos da saída de vídeo da VM."""
import json, os, socket, subprocess, sys, time

SENHA, PACOTES = sys.argv[1], sys.argv[2:]
os.makedirs("previa", exist_ok=True)
REG = open("previa/r07-7-registro.log", "w", buffering=1)
PASSOU = []
L, A = 2560, 1440


def log(*a):
    t = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(t, flush=True)
    REG.write(t + "\n")


def vm(cmd, limite=120, mostra=True):
    try:
        r = subprocess.run(["ssh", "-p", "2222", "-i", "chave", "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null",
                            "-o", "ConnectTimeout=5", "-o", "ServerAliveInterval=5", "-o", "LogLevel=ERROR", "teste@127.0.0.1", cmd],
                           text=True, capture_output=True, timeout=limite)
    except subprocess.TimeoutExpired:
        log(f"[vm] {cmd[:150]} → tempo esgotado")
        return 124, ""
    s = (r.stdout + r.stderr).strip()
    if mostra:
        log(f"[vm] {cmd[:170]} → {r.returncode}\n{s}")
    return r.returncode, s


def ui(cmd, limite=120, mostra=True):
    """dentro da sessão gráfica (herda WAYLAND_DISPLAY do systemd do usuário)"""
    c = cmd.replace("'", "'\\''")
    return vm(f"systemd-run --user --wait --pipe --collect -q bash -c '{c}'", limite, mostra)


def abrir(cmd):
    vm(f"systemd-run --user --collect -q {cmd}", 30, False)


def confere(nome, ok, extra=""):
    PASSOU.append((nome, bool(ok)))
    log(("PASSOU  " if ok else "FALHOU  ") + nome, extra)


def qmp(*msgs):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect("qmp.sock")
    s.settimeout(10)
    f = s.makefile("rw")
    f.readline()
    for m in ({"execute": "qmp_capabilities"},) + msgs:
        f.write(json.dumps(m) + "\n")
        f.flush()
        while True:
            r = json.loads(f.readline())
            if "return" in r or "error" in r:
                if "error" in r:
                    log("[qmp]", r)
                break
    s.close()


def teclas(*combos, pausa=0.25):
    for c in combos:
        ks = [{"type": "qcode", "data": k} for k in c.split("+")]
        qmp({"execute": "send-key", "arguments": {"keys": ks}})
        time.sleep(pausa)


def digitar(t):
    esp = {" ": "spc", "-": "minus", ".": "dot"}
    for c in t:
        teclas(("shift+" + c.lower()) if c.isupper() else esp.get(c, c), pausa=0.12)


def mover(x, y):
    qmp({"execute": "input-send-event", "arguments": {"events": [
        {"type": "abs", "data": {"axis": "x", "value": int(x * 32767 / (L - 1))}},
        {"type": "abs", "data": {"axis": "y", "value": int(y * 32767 / (A - 1))}}]}})


def clicar(x, y, botao="left"):
    mover(x, y)
    time.sleep(0.3)
    for d in (True, False):
        qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": botao}}]}})
        time.sleep(0.08)


def foto(nome, espera=0.0):
    time.sleep(espera)
    qmp({"execute": "screendump", "arguments": {"filename": f"{os.getcwd()}/previa/r07-7-{nome}.png", "format": "png"}})
    time.sleep(0.4)


def espera_vm(limite=300):
    t0 = time.time()
    while time.time() - t0 < limite:
        if vm("true", 12, False)[0] == 0:
            return round(time.time() - t0)
        time.sleep(3)


def espera_sessao(limite=120):
    for _ in range(limite // 3):
        if vm("systemctl --user is-active plasma-workspace.target", 20, False)[1] == "active":
            return True
        time.sleep(3)
    return False


def entrar():
    teclas("shift")
    time.sleep(3)
    digitar(SENHA)
    teclas("ret")
    ok = espera_sessao()
    time.sleep(22)
    return ok


def papel(nome):
    ui(f"plasma-apply-wallpaperimage {nome}", mostra=False)
    time.sleep(4)


def tema(t, espera=7, cortado=False):
    """a Central de Aparência deixa o plasma-apply-lookandfeel rodando ao sair; sem ExitType=cgroup
    o systemd o mataria no meio (cortado=True reproduz isso, que é só do ensaio)"""
    tipo = "" if cortado else "-p ExitType=cgroup "
    vm(f"systemd-run --user --wait --pipe --collect -q {tipo}bash -c 'QT_QPA_PLATFORM=wayland timeout 20 serraos-aparencia --tema {t}'", mostra=False)
    time.sleep(espera)


def nivel(n):
    ui(f"timeout 20 serraos-aparencia --transparencia {n}", mostra=False)
    time.sleep(2)


def pg(*a, limite=120):
    return ui("serraos-pure-glass " + " ".join(a), limite)


def prova(*a):
    return ui("serraos-prova-07 " + " ".join(a))


def estilo():
    # dentro da sessão: o KDE junta os padrões do tema global (kdedefaults) só ali
    return ui("kreadconfig6 --file plasmarc --group Theme --key name --default default; kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage", mostra=False)[1].split()


def parado():
    mover(1280, 700)
    time.sleep(1)


W = "/home/teste/papeis"
MANTIQUEIRA = "/usr/share/wallpapers/SerraOS-mantiqueira"
DESF = "busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects {} s blur"
# janela ativa e quantas janelas comuns existem (o foco num painel aparece como plasmashell ou nenhuma)
ATIVA = ("f=$(mktemp); echo 'const j=workspace.windowList().filter(w=>w.normalWindow); print(\"ATIVA: \" + (workspace.activeWindow ? workspace.activeWindow.resourceClass + \" · \" + workspace.activeWindow.caption"
         " + (workspace.activeWindow.dock ? \" (painel)\" : \"\") : \"nenhuma\") + \" | janelas: \" + j.length + \" | dicas: \" + workspace.windowList().filter(w=>w.tooltip||w.popupWindow).length);' > $f.js; "
         "n=$(busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript s $f.js | awk '{print $2}'); busctl --user call org.kde.KWin /Scripting/Script$n org.kde.kwin.Script run >/dev/null; "
         "sleep 1; journalctl --user -b --no-pager -o cat | grep ATIVA: | tail -n 1")


def ativa(rotulo=""):
    s = ui(ATIVA, mostra=False)[1]
    log("foco", rotulo, "→", s)
    return s


def foco_dock(ate=1):
    """Meta+Alt+P duas vezes leva o foco à Dock; depois, Tab até a posição pedida"""
    for _ in range(2):
        teclas("meta_l+alt+p")
        time.sleep(0.8)
    for _ in range(ate):
        teclas("tab")
    time.sleep(0.4)


def abrir_grupo():
    vm("mkdir -p ~/Fotos-da-serra ~/Projetos", mostra=False)
    abrir("dolphin --new-window /home/teste/Fotos-da-serra")
    time.sleep(6)
    abrir("dolphin --new-window /home/teste/Projetos")
    time.sleep(7)


def preparar(com_prova=True):
    log("esperando a VM:", espera_vm())
    time.sleep(25)
    confere("sessão aberta", entrar())
    vm("mkdir -p papeis && cd papeis && for f in listras preto branco cinza; do curl -fsSO http://10.0.2.2:8099/$f.png; done; ls")
    vm(f"sudo pacman -U --noconfirm {chr(32).join(p for p in PACOTES if com_prova or 'prova' not in p)} 2>&1 | tail -n 6", 400)
    vm("pacman -Q serraos-pure-glass serraos-visual serraos-onedrive-painel plasma-workspace plasma-desktop kwin qt6-base")
    ui("serraos-pure-glass ativar | tail -n 3")
    time.sleep(14)
    # o diário da Central é desligado por padrão na 0.7: ligado só no perfil do ensaio
    vm("mkdir -p ~/.config/QtProject; printf '[Rules]\\nserraos.controle.debug=true\\n' > ~/.config/QtProject/qtlogging.ini")
    vm("kwriteconfig6 --file kscreenlockerrc --group Daemon --key Autolock --type bool false", mostra=False)
    tema("escuro")
    nivel("medium")
    ui(DESF.format("loadEffect"))
    time.sleep(2)


def fim():
    log("==================== RESUMO")
    for n, ok in PASSOU:
        log("PASSOU " if ok else "FALHOU ", n)
    vm("sudo systemctl poweroff", 20)
