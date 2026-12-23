#!/usr/bin/env python3
"""Ensaio da 0.6 r10 na VM: material da Dock, símbolos do topo, nuvem do OneDrive, troca de
tema com indicadores, teclado, janelas agrupadas e volta à base. Comandos por SSH (porta só
do teste), ponteiro e teclas pelo QEMU, fotos da saída de vídeo da VM."""
import json, os, socket, subprocess, sys, time

SENHA, PACOTES = sys.argv[1], sys.argv[2:]
os.makedirs("previa", exist_ok=True)
REG = open("previa/r10-registro.log", "w", buffering=1)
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
    qmp({"execute": "screendump", "arguments": {"filename": f"{os.getcwd()}/previa/r10-{nome}.png", "format": "png"}})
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


def tema(t):
    ui(f"QT_QPA_PLATFORM=wayland timeout 20 serraos-aparencia --tema {t}", mostra=False)
    time.sleep(7)


def nivel(n):
    ui(f"timeout 20 serraos-aparencia --transparencia {n}", mostra=False)
    time.sleep(2)


def prova(*a):
    return ui("serraos-prova-06 " + " ".join(a))


def estilo():
    # dentro da sessão: o KDE junta os padrões do tema global (kdedefaults) só ali
    return ui("kreadconfig6 --file plasmarc --group Theme --key name --default default; kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage", mostra=False)[1].split()


def parado():
    mover(1280, 900)
    time.sleep(1)


W = "/home/teste/papeis"
# ------------------------------------------------------------------ preparação
log("esperando a VM:", espera_vm())
time.sleep(25)
confere("sessão aberta", entrar())
vm("mkdir -p papeis && cd papeis && for f in listras preto branco cinza; do curl -fsSO http://10.0.2.2:8099/$f.png; done; ls -la; ls /usr/share/wallpapers | grep SerraOS")
for p in PACOTES:
    vm(f"sudo pacman -U --noconfirm {p} 2>&1 | tail -n 4", 400)
vm("pacman -Q serraos-pure-glass serraos-prova-06 serraos-onedrive-painel serraos-aparencia serraos-visual plasma-workspace plasma-desktop kwin breeze qt6-base")
vm("md5sum ~/.config/plasma-org.kde.plasma.desktop-appletsrc ~/.config/plasmarc ~/.config/kdedefaults/plasmarc; ls ~/.local/share/plasma 2>&1")
ui("systemctl --user restart 'app-serraos\\x2donedrive\\x2dpainel@autostart.service' || (pkill -f serraos-onedrive-painel; true)")
ui("serraos-pure-glass ativar | tail -n 3")
time.sleep(12)
vm("kwriteconfig6 --file kscreenlockerrc --group Daemon --key Autolock --type bool false")
tema("escuro")
nivel("medium")
estilo_antes = estilo()
vm("grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc > /tmp/arranjo-antes.txt")
# a VM desenha sem GPU e o KWin deixa o desfoque desligado: liga antes de a prova começar, como no PC
DESF = "busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects {} s blur"
ui(DESF.format("loadEffect"))
time.sleep(3)
foto("00-base-pure-glass")
teclas("meta_l")
foto("00-central-com-desfoque", 3)
teclas("esc")
time.sleep(1)
prova("ativar")
time.sleep(14)
prova("tarefas", "indicadores")
time.sleep(5)
vm("busctl --user call org.kde.KWin /KWin org.kde.KWin supportInformation | sed 's/\\\\n/\\n/g' | grep -i -A9 -E '^blur|OpenGL renderer|Compositing Type|Scale:|contrast' | head -60")
vm("kreadconfig6 --file kwinrc --group Effect-blur --key BlurStrength; kreadconfig6 --file kwinrc --group Effect-blur --key NoiseStrength; grep -n -A6 -i blur /etc/xdg/kwinrc ~/.config/kwinrc 2>/dev/null")

# ------------------------------------------------------------------ 1 e 2 · material
parado()
for t in ("escuro", "claro"):
    tema(t)
    for ac in (1, 2):
        prova("acabamento-dock", str(ac))
        for p in ("preto", "branco", "cinza", "listras"):
            papel(f"{W}/{p}.png")
            parado()
            foto(f"material-{t}-a{ac}-{p}")
        papel("/usr/share/wallpapers/SerraOS-mantiqueira")
        foto(f"material-{t}-a{ac}-mantiqueira", 1)
    # a Central com os mesmos fundos (nível médio)
    for p in ("preto", "branco", "listras"):
        papel(f"{W}/{p}.png")
        teclas("meta_l")
        foto(f"central-{t}-{p}", 3)
        teclas("esc")
        time.sleep(1.5)
    papel("/usr/share/wallpapers/SerraOS-mantiqueira")
    teclas("meta_l")
    foto(f"central-{t}-mantiqueira", 3)
    teclas("esc")
    time.sleep(1.5)
vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: dock' | tail -n 12")

tema("escuro")
papel(f"{W}/listras.png")
for n in ("off", "low", "high", "medium"):
    nivel(n)
    foto(f"nivel-escuro-{n}", 1)
ui("busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects unloadEffect s blur")
foto("sem-desfoque-escuro", 3)
vm("kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia")
teclas("meta_l")
foto("sem-desfoque-escuro-central", 3)
teclas("esc")
ui("busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects loadEffect s blur")
foto("desfoque-de-volta-escuro", 3)

# ------------------------------------------------------------------ 3 · topo e nuvem
CONTA = "~/.config/serraos-onedrive/pessoal"
vm(f"mkdir -p {CONTA} ~/.config/systemd/user/serraos-onedrive@.service.d && echo simulado > {CONTA}/refresh_token")
vm("cat > ~/.config/systemd/user/serraos-onedrive@.service.d/teste.conf <<'C'\n[Service]\nExecStart=\nExecStart=/bin/bash /home/teste/onedrive-simulado.sh\nSyslogIdentifier=onedrive\nRestart=no\nNice=0\nIOSchedulingClass=none\nC\nsystemctl --user daemon-reload")


def onedrive(linhas):
    if linhas is None:
        vm("systemctl --user stop serraos-onedrive@pessoal.service", mostra=False)
    else:
        corpo = "".join(f"echo {json.dumps(x)}; " for x in linhas)
        vm(f"cat > ~/onedrive-simulado.sh <<'C'\n{corpo}\nsleep infinity\nC\nsystemctl --user restart serraos-onedrive@pessoal.service", mostra=False)
    time.sleep(8)
    return vm("busctl --user get-property org.kde.StatusNotifierWatcher /StatusNotifierWatcher org.kde.StatusNotifierWatcher RegisteredStatusNotifierItems | grep -o '\"[^\"]*\"' | tr -d '\"' | while read -r x; do b=${x%%/*}; o=/${x#*/}; echo \"$b $(busctl --user get-property $b $o org.kde.StatusNotifierItem Id IconName ToolTip | tr '\\n' ' ' | cut -c1-260)\"; done")[1]


INI, FIM = "Starting a sync with Microsoft OneDrive", "Sync with Microsoft OneDrive is complete"
ESTADOS = [("sincronizado", [INI, FIM], "synced"), ("sincronizando", [INI, FIM, INI], "syncing"), ("pausado", None, "paused"),
           ("sem-conexao", [INI, FIM, "Internet connectivity to Microsoft OneDrive service has been interrupted .. re-trying in the background"], "offline"),
           ("erro", [INI, FIM, "ERROR: simulado"], "error"), ("preparando", ["Configuring Global Azure AD Endpoints"] + ["linha"] * 210, "unknown")]
papel("/usr/share/wallpapers/SerraOS-mantiqueira")
for nome, linhas, icone in ESTADOS:
    s = onedrive(linhas)
    parado()
    foto(f"nuvem-{nome}")
    confere(f"nuvem: {nome}", f"serra-onedrive-{icone}" in s, s)
onedrive([INI, FIM])
vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: símbolo' | sort | uniq -c")
for t in ("escuro", "claro"):
    tema(t)
    for p in (f"{W}/branco.png", f"{W}/preto.png", f"{W}/listras.png", f"{W}/cinza.png"):
        papel(p)
        parado()
        foto(f"topo-{t}-{os.path.basename(p)[:-4]}", 1)
tema("escuro")
papel(f"{W}/preto.png")
prova("simbolos", "nativos")
foto("topo-nativos-preto", 3)
prova("simbolos", "serra")
foto("topo-serra-preto", 3)
ui("pactl load-module module-null-sink sink_name=saida sink_properties=device.description=Saida; pactl set-default-sink saida; pactl list short sinks")
time.sleep(3)
for v, nome in (("20%", "baixo"), ("50%", "medio"), ("90%", "alto")):
    ui(f"pactl set-sink-mute @DEFAULT_SINK@ 0; pactl set-sink-volume @DEFAULT_SINK@ {v}")
    foto(f"volume-{nome}", 4)
ui("pactl set-sink-mute @DEFAULT_SINK@ 1")
foto("volume-mudo", 4)
ui("pactl set-sink-mute @DEFAULT_SINK@ 0")
clicar(2510, 20)
foto("bandeja-aberta", 2)
teclas("esc")
vm("grep -rho 'network-bluetooth[a-z-]*' /usr/share/plasma/plasmoids/org.kde.plasma.bluetooth /usr/lib/qt6/plugins/plasma/applets/*bluetooth* 2>/dev/null | sort | uniq -c")
vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: símbolo' | sort | uniq -c")

# ------------------------------------------------------------------ 4 · indicadores e temas
papel("/usr/share/wallpapers/SerraOS-mantiqueira")
vm("mkdir -p ~/Fotos-da-serra ~/Projetos")
abrir("dolphin --new-window /home/teste/Fotos-da-serra")
time.sleep(5)
abrir("dolphin --new-window /home/teste/Projetos")
time.sleep(6)
teclas("meta_l+pgdn")   # a segunda janela do grupo fica minimizada
time.sleep(1)
abrir("konsole")
time.sleep(5)
teclas("meta_l+pgdn")
time.sleep(1)
abrir("haruna")
time.sleep(7)
for t in ("escuro", "claro", "escuro"):
    tema(t)
    parado()
    foto(f"indicadores-{t}", 1)
    e = estilo()
    confere(f"troca manual para {t}: indicadores ficam", e == [f"serraos-dock-{t}", f"org.serraos.{t}"], e)
# troca automática de verdade, pelo relógio do KDE: a manhã começa daqui a pouco
vm("m=$(date -d '+2 min' +%H:%M:00); n=$(date -d '+8 hours' +%H:%M:00); kwriteconfig6 --file knighttimerc --group General --key Source --notify Times; kwriteconfig6 --file knighttimerc --group Times --key TransitionDuration --notify 60; kwriteconfig6 --file knighttimerc --group Times --key SunsetStart --notify $n; kwriteconfig6 --file knighttimerc --group Times --key SunriseStart --notify $m; date; cat ~/.config/knighttimerc")
time.sleep(4)
tema("auto")
e0 = estilo()
log("automático ligado, antes do amanhecer simulado:", e0)
for _ in range(20):
    time.sleep(12)
    e = estilo()
    if e != e0:
        break
time.sleep(5)
foto("indicadores-automatico-claro")
confere("troca automática: indicadores ficam", e0 == ["serraos-dock-escuro", "org.serraos.escuro"] and e == ["serraos-dock-claro", "org.serraos.claro"], f"{e0} → {e}")
vm("rm -f ~/.config/knighttimerc")
tema("escuro")

# ponteiro sobre cada estado, e teclado
DOCK_Y = 1400


def dock_x():
    """centros das tarefas, pela geometria publicada (lançador + tarefas de passo igual)"""
    s = vm("journalctl --user -b --no-pager -o cat | grep 'serraos-prova-06: dock' | tail -n 1", mostra=False)[1]
    w = float(s.split("região")[1].split()[2])
    return 1280 - w / 2, w


x0, larg = dock_x()
log("Dock: esquerda", x0, "largura", larg)
passo = (larg - 8 - 60 - 8) / 6
xs = [x0 + 8 + 60 + passo * (i + 0.5) for i in range(6)]
for t in ("escuro", "claro"):
    tema(t)
    for i, nome in ((0, "dolphin"), (2, "konsole"), (3, "haruna")):
        mover(xs[i], DOCK_Y)
        foto(f"ponteiro-{t}-{nome}", 0.45)
        parado()
        time.sleep(0.6)
tema("escuro")
# teclado: Meta+Alt+P leva o foco aos painéis
def foco_dock():
    teclas("meta_l+alt+p")
    time.sleep(0.8)
    teclas("meta_l+alt+p")
    time.sleep(0.8)


foco_dock()
foto("teclado-0")
for i in range(1, 7):
    teclas("tab")
    foto(f"teclado-{i}", 0.5)
teclas("esc")
time.sleep(1)
# qual item o Enter aciona, em três posições
ATIVA = "f=$(mktemp); echo 'print(\"ATIVA: \" + (workspace.activeWindow ? workspace.activeWindow.resourceClass + \" · \" + workspace.activeWindow.caption : \"nenhuma\"));' > $f.js; n=$(busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript s $f.js | awk '{print $2}'); busctl --user call org.kde.KWin /Scripting/Script$n org.kde.kwin.Script run >/dev/null; sleep 1; journalctl --user -b --no-pager -o cat | grep ATIVA | tail -n 1"
ui(ATIVA)
for n in (1, 3, 4):
    foco_dock()
    for _ in range(n):
        teclas("tab")
    foto(f"enter-{n}-antes", 0.5)
    teclas("ret")
    foto(f"enter-{n}-depois", 2)
    log("Enter na posição", n, "→", ui(ATIVA, mostra=False)[1])
    teclas("esc")
    time.sleep(1)

# ------------------------------------------------------------------ janelas agrupadas
# a segunda janela do Dolphin fica minimizada
mover(xs[0], 1250)
time.sleep(0.5)
t0 = time.time()
mover(xs[0], DOCK_Y)
for k, dt in enumerate((0.3, 0.7, 1.2, 2.5)):
    time.sleep(max(0, dt - (time.time() - t0)))
    foto(f"grupo-ponteiro-{k}-{int(dt*1000)}ms")
json.dump({"xs": xs, "x0": x0, "larg": larg}, open("previa/r10-dock.log", "w"))
# caminho até a segunda miniatura, em passos, como a mão faz
for k in range(12):
    mover(xs[0] + 26 * k, DOCK_Y - 14 * k)
    time.sleep(0.04)
foto("grupo-sobre-miniatura", 1)
clicar(xs[0] + 300, DOCK_Y - 160)
foto("grupo-depois-do-clique", 2)
log("clique na segunda miniatura →", ui(ATIVA, mostra=False)[1])
parado()
time.sleep(2)
# clique no grupo abre o seletor sem espera
teclas("meta_l+d")
time.sleep(1.5)
clicar(xs[0], DOCK_Y)
foto("grupo-clique", 0.6)
teclas("esc")
parado()
time.sleep(2)
clicar(xs[2], DOCK_Y)
foto("uma-janela-clique", 1.5)
# foco do teclado no tema claro
tema("claro")
foco_dock()
teclas("tab", "tab")
foto("teclado-claro-2", 0.6)
teclas("esc")
tema("escuro")
parado()
# janela maximizada
teclas("meta_l+pgup")
foto("maximizada", 2.5)
teclas("meta_l+pgup")
time.sleep(1)

# ------------------------------------------------------------------ novo login e volta à base
vm("sudo systemctl restart plasmalogin.service")
time.sleep(25)
entrar()
ui(DESF.format("loadEffect"))
e = estilo()
foto("apos-novo-login", 4)
tema("claro")
foto("apos-novo-login-claro", 2)
tema("escuro")
foto("apos-novo-login-escuro", 2)
confere("novo login: indicadores ficam", e == ["serraos-dock-escuro", "org.serraos.escuro"], e)
tema("claro")
prova("desativar")
time.sleep(12)
e = estilo()
foto("base-de-volta-claro")
confere("desativar no outro tema: estilo certo", e == ["default", "org.serraos.claro"], e)
tema("escuro")
e = estilo()
foto("base-de-volta-escuro")
confere("depois de desativar, a troca de tema é a do sistema", e == ["breeze-dark", "org.serraos.escuro"] == estilo_antes, f"{e} / antes {estilo_antes}")
s = vm("ls -A ~/.local/share/plasma/look-and-feel ~/.local/share/plasma/desktoptheme 2>&1; cat ~/.config/serraos-topo-livrerc 2>&1; cat ~/.config/plasmarc ~/.config/kdedefaults/plasmarc")[1]
confere("nenhum resto da prova", "serraos-dock" not in s and "org.serraos" not in s)
vm("grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc | diff /tmp/arranjo-antes.txt - | head -40")
s = onedrive([INI, FIM])
confere("nuvem de antes volta", "serra-onedrive" not in s, s)
vm("journalctl --user -b --no-pager -o cat | grep -i -E 'org.serraos|serraos/topo|prova-06.*(error|erro)|TypeError|ReferenceError' | sort | uniq -c | sort -rn | head -40")

log("==================== RESUMO")
for n, ok in PASSOU:
    log("PASSOU " if ok else "FALHOU ", n)
vm("sudo systemctl poweroff", 20)
