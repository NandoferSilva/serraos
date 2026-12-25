# cópia local lenta de verdade, pelo Dolphin: a origem é um disco de teste limitado a 6 MB/s
vm("sudo modprobe loop; sudo truncate -s 700M /var/tmp/lento.img; sudo mkfs.ext4 -q /var/tmp/lento.img; d=$(sudo losetup --show -f /var/tmp/lento.img); sudo mkdir -p /mnt/lento; sudo mount $d /mnt/lento; sudo rmdir /mnt/lento/lost+found; "
   "sudo dd if=/dev/urandom of=/mnt/lento/arquivo-de-teste.bin bs=1M count=300 status=none; sudo sync; sudo chmod -R a+rX /mnt/lento; n=$(lsblk -no MAJ:MIN $d | tr -d ' '); "
   "echo +io | sudo tee /sys/fs/cgroup/cgroup.subtree_control; echo \"$n rbps=6000000\" | sudo tee /sys/fs/cgroup/user.slice/io.max; mkdir -p ~/copias", 200)
abrir("dolphin --new-window /mnt/lento"); time.sleep(6)
abrir("dolphin --new-window /home/teste/copias"); time.sleep(6)
janela("lento", f"w.frameGeometry = {G('200, 700, 800, 500')};"); janela("copias", f"w.frameGeometry = {G('1050, 700, 800, 500')};")

janela("lento", "workspace.activeWindow = w;"); clicar(900, 1120); teclas("ctrl+a", "ctrl+c"); time.sleep(1.5)
parado()


def copiar():
    vm("rm -f ~/copias/* ~/copias/.??*; sync; echo 3 | sudo tee /proc/sys/vm/drop_caches", mostra=False)
    time.sleep(1)
    janela("copias", "workspace.activeWindow = w;"); clicar(1750, 1120); teclas("ctrl+v"); time.sleep(0.5)
    parado()


def copiado():
    r = vm("du -m ~/copias | cut -f1; ls -A ~/copias", mostra=False)[1].split()
    return int(r[0]) if r and r[0].isdigit() else 0, r[1:]


def esperar_copia():
    for _ in range(60):
        if copiado()[0] >= 299: return True
        time.sleep(1)
    return False
