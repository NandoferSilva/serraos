#!/usr/bin/env python3
"""Sonda da r3: o que o Plasma faz quando se cancela uma saída no aplicativo, e onde ficam os botões nativos."""
from base import *

preparar()
som()
papel(MANTIQUEIRA)
vm("sudo pacman -Sy --noconfirm --needed kwrite 2>&1 | tail -n 1; cat /usr/share/knotifications6/kwin.notifyrc | grep '^.Event'; grep -rl cancellogout /usr/share/knotifications6")
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 1", 300)
prova("ativar"); time.sleep(15)
abrir("dolphin /home/teste"); time.sleep(6)
# cópia longa e a janela nativa dela
vm("sudo modprobe loop; sudo truncate -s 700M /var/tmp/lento.img; sudo mkfs.ext4 -q /var/tmp/lento.img; d=$(sudo losetup --show -f /var/tmp/lento.img); sudo mkdir -p /mnt/lento; sudo mount $d /mnt/lento; "
   "sudo dd if=/dev/urandom of=/mnt/lento/arquivo-de-teste.bin bs=1M count=300 status=none; sudo sync; n=$(lsblk -no MAJ:MIN $d | tr -d ' '); "
   "echo +io | sudo tee /sys/fs/cgroup/cgroup.subtree_control; echo \"$n rbps=6000000\" | sudo tee /sys/fs/cgroup/user.slice/io.max; echo 3 | sudo tee /proc/sys/vm/drop_caches; mkdir -p ~/copias", 200)
abrir("--unit=copia kioclient copy /mnt/lento/arquivo-de-teste.bin /home/teste/copias/a.bin"); time.sleep(6)
foto("s1-copia-topo"); clicar(*SINO); time.sleep(2.5); foto("s1-copia-janela")
teclas("esc"); vm("systemctl --user stop copia", mostra=False); time.sleep(4); parado()


def saida(rotulo, espera):
    vm("printf 'linha original\\n' > ~/rascunho.txt; journalctl --user -n 0 --no-pager; date +%T")
    abrir("kwrite /home/teste/rascunho.txt"); time.sleep(7)
    janela("rascunho", "workspace.activeWindow = w;"); digitar("alterado "); time.sleep(1)
    energia(); clicar(*ACAO["encerrar"]); t0 = time.time()
    time.sleep(4); foto(f"{rotulo}-04s"); teclas("esc")
    for t in espera:
        while time.time() - t0 < t: time.sleep(0.3)
        foto(f"{rotulo}-{t:03d}s")
        log(rotulo, t, vm("echo plasmashell $(pgrep -xc plasmashell) kwrite $(pgrep -xc kwrite) saida $(pgrep -fc plasma-shutdown); cat ~/rascunho.txt; tail -n 400 ~/avisos.log 2>/dev/null | grep -A12 'member=Notify' | grep -E 'member|string|uint' | tail -n 14", mostra=False)[1])


vm("systemd-run --user --collect -q --unit=escuta bash -c \"dbus-monitor --session \\\"interface='org.freedesktop.Notifications'\\\" > ~/avisos.log\"")
saida("s2-sem-np", (9, 14, 60, 110, 130, 150))
vm("journalctl --user -b --no-pager -o short | grep -iE 'kwin|shutdown|notif|ksmserver' | tail -n 25")
if vm("pgrep -xc plasmashell", mostra=False)[1] == "0":
    time.sleep(5); foto("s2-fora"); entrar(); som()
else:
    vm("pkill kwrite", mostra=False)
vm("systemctl --user is-active escuta || systemd-run --user --collect -q --unit=escuta bash -c \"dbus-monitor --session \\\"interface='org.freedesktop.Notifications'\\\" > ~/avisos.log\"")
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel(); log("não perturbe:", np())
saida("s3-com-np", (9, 14, 20))
vm("cat ~/avisos.log | grep -vE 'NameAcquired|NameOwner' | tail -n 90")
clicar(*SINO); time.sleep(2); foto("s3-historico"); teclas("esc")
# fechar o aviso do KWin pelo D-Bus: o caminho nativo de cancelar?
r = vm("grep -A3 'method return' ~/avisos.log | grep uint32 | tail -n 1; awk '/member=Notify/{n=1} n && /method return/{r=1} r && /uint32/{print $2; r=0; n=0}' ~/avisos.log | tail -n 3", mostra=False)[1]
log("ids vistos:", r)
for i in range(1, 12):
    ui(f"busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u {i}", mostra=False)
time.sleep(3)
vm("echo plasmashell $(pgrep -xc plasmashell) kwrite $(pgrep -xc kwrite) saida $(pgrep -fc plasma-shutdown); journalctl --user -b --no-pager -o cat | grep 'serraos-controle' | tail -n 5")
foto("s3-depois-de-fechar-avisos")
time.sleep(110)
vm("echo plasmashell $(pgrep -xc plasmashell) kwrite $(pgrep -xc kwrite) saida $(pgrep -fc plasma-shutdown)")
foto("s3-dois-minutos-depois")
fim()
