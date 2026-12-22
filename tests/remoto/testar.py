#!/usr/bin/env python3
"""Ensaio do acesso remoto: a VM é o PC; este computador faz o papel do Mac.
Rede particular de verdade (Tailscale nos dois lados, com servidor próprio de teste)."""
import os, re, socket, subprocess, sys, time

SENHA, CHAVE, PACOTE, LOGIN = sys.argv[1:5]
os.makedirs("previa", exist_ok=True)
REG = open("previa/remoto-registro.log", "w", buffering=1)
PASSOU = []


def log(*a):
    t = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(t, flush=True)
    REG.write(t + "\n")


def local(cmd, limite=60):
    try:
        r = subprocess.run(cmd, shell=True, text=True, capture_output=True, timeout=limite)
        return r.returncode, (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired as e:
        return 124, "tempo esgotado"


def vm(cmd, limite=120, mostra=True):
    try:
        r = subprocess.run(["ssh", "-p", "2222", "-i", "chave", "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null",
                            "-o", "ConnectTimeout=5", "-o", "ServerAliveInterval=5", "-o", "LogLevel=ERROR", "teste@127.0.0.1", cmd],
                           text=True, capture_output=True, timeout=limite)
    except subprocess.TimeoutExpired:
        if mostra:
            log(f"[vm] {cmd[:150]} → tempo esgotado")
        return 124, ""
    s = (r.stdout + r.stderr).strip()
    if mostra:
        log(f"[vm] {cmd[:150]} → {r.returncode}\n{s}")
    return r.returncode, s


def confere(nome, ok, extra=""):
    PASSOU.append((nome, bool(ok)))
    log(("PASSOU  " if ok else "FALHOU  ") + nome, extra)


def hmp(cmd):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect("monitor.sock")
    s.settimeout(3)
    try:
        s.recv(4096)
        s.sendall((cmd + "\n").encode())
        time.sleep(0.3)
        s.recv(65536)
    except OSError:
        pass
    s.close()


def digitar(t):
    esp = {" ": "spc", "-": "minus", ".": "dot"}
    for c in t:
        hmp("sendkey " + ("shift-" + c.lower() if c.isupper() else esp.get(c, c)))


def foto_pc(nome):
    hmp(f"screendump {os.getcwd()}/previa/remoto-{nome}-pc.png -f png")
    time.sleep(1)


def foto_mac(nome):
    local(f"DISPLAY=:7 import -window root previa/remoto-{nome}-mac.png")


def espera_vm(limite=240):
    t0 = time.time()
    while time.time() - t0 < limite:
        if vm("true", 12, False)[0] == 0:
            return round(time.time() - t0)
        time.sleep(3)
    return None


def espera_sessao(limite=120):
    for _ in range(limite // 4):
        if vm("systemctl --user is-active plasma-workspace.target", 20, False)[1] == "active":
            return True
        time.sleep(4)
    return False


def sessoes():
    return vm("for s in $(loginctl list-sessions --no-legend | awk '{print $1}'); do loginctl show-session $s -p Id -p Name -p Service -p Type -p VTNr -p Active -p State -p LockedHint | tr '\\n' ' '; echo; done")[1]


def travada():
    return vm("busctl --user call org.freedesktop.ScreenSaver /ScreenSaver org.freedesktop.ScreenSaver GetActive", mostra=False)[1] == "b true"


def arranjo(nome):
    """painéis, favoritos e papel de parede: precisa ficar igual depois do acesso remoto"""
    return vm(f"grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc > /tmp/arranjo-{nome}.txt; md5sum < /tmp/arranjo-{nome}.txt; grep -c lastScreen=0 ~/.config/plasma-org.kde.plasma.desktop-appletsrc")[1]


cliente = None


def conectar(ip, nome, senha=SENHA, extra="", espera=25):
    global cliente
    cliente = subprocess.Popen(f"DISPLAY=:7 exec xfreerdp3 /v:{ip} /u:teste '/p:{senha}' /cert:ignore /size:2560x1440 /dynamic-resolution "
                               f"/network:auto /gfx {extra} /log-level:INFO > previa/remoto-{nome}-cliente.log 2>&1", shell=True)
    time.sleep(espera)
    vivo = cliente.poll() is None
    if vivo:
        foto_mac(nome)
    foto_pc(nome)
    return vivo


def desconectar():
    if cliente and cliente.poll() is None:
        cliente.terminate()
        try:
            cliente.wait(8)
        except subprocess.TimeoutExpired:
            cliente.kill()
    time.sleep(4)


def x(cmd):
    local(f"DISPLAY=:7 xdotool {cmd}")


def destravar():
    x("mousemove 1200 700 click 1"); time.sleep(2); x("key shift"); time.sleep(2)
    x(f"type --delay 90 '{SENHA}'"); x("key Return"); time.sleep(8)


def cores(arq):
    """quantas cores diferentes tem a foto (tela preta ou lisa = poucas)"""
    try:
        return int(local(f"identify -format %k previa/{arq}")[1])
    except ValueError:
        return 0


def pelo_mac(cmd, limite=60):
    """terminal de emergência, com a senha, pela rede particular"""
    return local(f"sshpass -p '{SENHA}' ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR -o ConnectTimeout=8 -o PubkeyAuthentication=no teste@{IP} \"{cmd}\"", limite)


def diario(nome):
    vm(f"journalctl --user -b --no-pager -o short-monotonic -u app-org.kde.krdpserver.service | tail -n 60")
    vm("sudo journalctl -b --no-pager -u plasmalogin -u sshd -u serraos-acesso-remoto-rede | tail -n 25")


# ------------------------------------------------------------------
log("esperando a VM ligar:", espera_vm(300))
time.sleep(25)
foto_pc("00-entrada")
hmp("sendkey shift"); time.sleep(3); digitar(SENHA); hmp("sendkey ret")
confere("sessão normal aberta", espera_sessao())
time.sleep(30)
foto_pc("01-area")
vm("uname -r; pacman -Q krdp tailscale openssh plasma-login-manager kwin 2>&1; cat /etc/plasmalogin.conf /etc/plasmalogin.conf.d/* 2>&1; ls /usr/share/wayland-sessions")
vm("find ~/.config -type f -newermt '2000-01-01' | sort | xargs md5sum > /tmp/antes.txt; systemctl list-unit-files --state=enabled --no-legend | awk '{print $1}' > /tmp/unidades-antes.txt; cp /tmp/antes.txt /tmp/unidades-antes.txt ~/", mostra=False)

vm("systemd-run --user --wait --pipe --collect serraos-pure-glass ativar 2>&1 | tail -n 8", 120)
time.sleep(20)
foto_pc("01b-pure-glass")
antes_arranjo = arranjo("antes")
vm(f"curl -fsSLO {PACOTE} ; sudo pacman -U --noconfirm {PACOTE} 2>&1 | tail -n 25", 600)
rc, s = vm("pacman -Q serraos-acesso-remoto krdp tailscale openssh; systemctl is-enabled sshd tailscaled; systemctl --user is-enabled app-org.kde.krdpserver.service; sudo ss -Hltn")
confere("instalar não liga nada", "enabled" not in s.replace("disabled", "") and ":3389" not in s and ":22 " not in s)
vm(f"sudo systemctl start tailscaled; sudo tailscale up --login-server http://10.0.2.2:8085 --auth-key {LOGIN} --accept-dns=false --hostname=serra; sudo systemctl stop tailscaled", 120)
rc, s = vm("sudo systemctl start tailscaled; sleep 5; serraos-acesso-remoto ativar", 180)
confere("ativar", "tudo pronto" in s)
IP = vm("tailscale ip -4")[1].splitlines()[0]
log("endereço da VM na rede particular:", IP, local(f"sudo tailscale ping -c 3 {IP}"))

# fora da rede particular
rc, s = local("timeout 8 ssh-keyscan -p 22022 127.0.0.1")
confere("terminal fechado fora da rede particular", "ssh-" not in s, s[:80])
rc, s = local("timeout 10 bash -c 'exec 3<>/dev/tcp/127.0.0.1/3389; printf \"\\x03\\x00\\x00\\x13\\x0e\\xe0\\x00\\x00\\x00\\x00\\x00\\x01\\x00\\x08\\x00\\x03\\x00\\x00\\x00\" >&3; timeout 6 head -c 8 <&3 | xxd'")
confere("tela fechada fora da rede particular", s.strip() in ("", "tempo esgotado") or "0300" not in s, s[:80])
vm("sudo nft list table inet serraos_remoto; sudo iptables -S 2>&1 | head; sudo nft list ruleset | head -60")
rc, s = pelo_mac("hostname; id -un")
confere("terminal com senha pela rede particular", "teste" in s, s)

# senha errada
v = conectar(IP, "02-senha-errada", senha="errada", espera=15)
confere("senha errada não entra", not v)
desconectar()

for modo in ("virtual", "monitor"):
    log(f"===== tela {modo}")
    vm(f"serraos-acesso-remoto tela {modo}")
    time.sleep(6)
    v = conectar(IP, f"03-{modo}")
    confere(f"{modo}: conectou com imagem", v and cores(f"remoto-03-{modo}-mac.png") > 2000, cores(f"remoto-03-{modo}-mac.png"))
    sessoes()
    vm("kscreen-doctor -o 2>&1 | sed 's/\\x1b\\[[0-9;]*m//g' | head -40")
    if modo == "monitor":
        confere("monitor: pede a senha da tela", travada())
        destravar()
    x("mousemove 1200 700 click 1"); time.sleep(1)
    x("key alt+space"); time.sleep(3); x("type --delay 90 konsole"); time.sleep(2); x("key Return"); time.sleep(8)
    x("type --delay 90 'touch veio-do-mac'"); x("key Return"); time.sleep(4)
    foto_mac(f"04-{modo}-digitando"); foto_pc(f"04-{modo}-digitando")
    confere(f"{modo}: teclado e mouse funcionam", vm("ls veio-do-mac; rm -f veio-do-mac; pkill -x konsole")[1].startswith("veio"))
    desconectar()
    time.sleep(3)
    foto_pc(f"05-{modo}-desconectado")
    log(f"{modo}: depois de desconectar, tela travada =", travada())
    v = conectar(IP, f"06-{modo}-de-novo")
    confere(f"{modo}: conecta de novo", v and cores(f"remoto-06-{modo}-de-novo-mac.png") > 2000)
    desconectar()
    diario(modo)
    if modo == "virtual":
        log("===== prova de design de longe (terminal do Mac manda, tela mostra)")
        vm("sudo pacman -U --noconfirm https://github.com/NandoferSilva/serraos/releases/download/repo/serraos-prova-06-0.3.2-1-x86_64.pkg.tar.zst 2>&1 | tail -n 3", 300)
        conectar(IP, "20-antes-da-prova")
        log(pelo_mac("systemd-run --user --wait --pipe --collect serraos-prova-06 ativar 2>&1 | tail -n 12", 120))
        time.sleep(20); foto_mac("21-prova-ligada")
        log(pelo_mac("systemd-run --user --wait --pipe --collect serraos-prova-06 desativar 2>&1 | tail -n 12", 120))
        time.sleep(20); foto_mac("22-prova-desligada")
        confere("prova liga e desliga de longe", vm("pgrep -x plasmashell")[0] == 0)
        desconectar()
        log("===== volta para casa: senha na tela do PC")
        foto_pc("23-voltando")
        hmp("sendkey shift"); time.sleep(4); digitar(SENHA); foto_pc("24-senha"); hmp("sendkey ret"); time.sleep(15)
        foto_pc("25-em-casa")
        s = [l for l in sessoes().splitlines() if "Name=teste" in l and "Type=wayland" in l]
        confere("em casa: a mesma sessão volta para o monitor", len(s) == 1 and "Active=yes" in s[0], s)
        d = arranjo("depois")
        confere("painéis iguais depois do acesso remoto", d == antes_arranjo, f"{antes_arranjo} / {d}")
        vm("diff /tmp/arranjo-antes.txt /tmp/arranjo-depois.txt | head -60")

for modo in ("virtual", "monitor"):
    log(f"===== reinício com a tela {modo}")
    vm(f"serraos-acesso-remoto tela {modo}")
    time.sleep(3)
    antes = vm("cat /proc/sys/kernel/random/boot_id")[1]
    log("reiniciar pelo terminal do Mac:", pelo_mac("sudo systemctl reboot"))
    time.sleep(15)
    t = espera_vm(300)
    depois = vm("cat /proc/sys/kernel/random/boot_id")[1]
    confere(f"reinício ({modo}): voltou sozinho", t is not None and antes != depois, f"{t} s")
    confere(f"reinício ({modo}): área de trabalho abriu sozinha", espera_sessao())
    time.sleep(6)
    confere(f"reinício ({modo}): já travada", travada())
    foto_pc(f"07-{modo}-reiniciado")
    time.sleep(25)
    rc, s = pelo_mac("serraos-acesso-remoto estado")
    confere(f"reinício ({modo}): estado pelo terminal", "tudo pronto" in s, s)
    v = conectar(IP, f"08-{modo}-apos-reinicio", espera=30)
    confere(f"reinício ({modo}): conectou com imagem", v and cores(f"remoto-08-{modo}-apos-reinicio-mac.png") > 2000)
    log("tela travada ao conectar =", travada())
    if travada():
        destravar()
    foto_mac(f"09-{modo}-destravada"); foto_pc(f"09-{modo}-destravada")
    confere(f"reinício ({modo}): entrou na área de trabalho", not travada())
    desconectar()
    diario(modo)

log("===== imprevistos")
vm("pkill -9 -x krdpserver; sleep 9; pgrep -ax krdpserver")
confere("se a tela remota cair, volta sozinha", vm("pgrep -x krdpserver")[0] == 0)
log("encerrar a sessão:", vm("dbus-send --session --dest=org.kde.Shutdown --type=method_call /Shutdown org.kde.Shutdown.logout"))
time.sleep(25)
confere("se a sessão fechar, volta sozinha", espera_sessao(60))
time.sleep(6)
confere("e volta travada", travada())
confere("não dorme", vm("busctl call org.freedesktop.login1 /org/freedesktop/login1 org.freedesktop.login1.Manager CanSuspend")[1] in ('s "no"', 's "na"'))
rc, s = pelo_mac("serraos-acesso-remoto religar")
log("religar:", s)

log("===== desligar o recurso")
confere("desativar de longe é recusado", "de longe" in pelo_mac("serraos-acesso-remoto desativar")[1])
rc, s = vm("SERRAOS_FORCAR=1 serraos-acesso-remoto desativar", 90)
confere("desativar", "voltou ao que era" in s)
vm("systemctl list-unit-files --state=enabled --no-legend | awk '{print $1}' | diff ~/unidades-antes.txt - ; ls /etc/plasmalogin.conf.d /etc/ssh/sshd_config.d /etc/systemd/sleep.conf.d 2>&1; sudo ss -Hltn; sudo nft list tables; cat ~/.config/kscreenlockerrc; ls ~/.config/krdpserverrc ~/.config/systemd/user 2>&1")
vm("sudo systemctl reboot")
time.sleep(15)
espera_vm(300)
time.sleep(35)
foto_pc("10-desativado")
s = sessoes()
confere("depois de desativar: volta a pedir a senha na entrada", "Name=teste Service=plasmalogin" not in re.sub(r"\s+", " ", s) and "plasmalogin-greeter" in s)

log("==================== RESUMO")
for n, ok in PASSOU:
    log("PASSOU " if ok else "FALHOU ", n)
vm("sudo systemctl poweroff")
time.sleep(20)
hmp("quit")
