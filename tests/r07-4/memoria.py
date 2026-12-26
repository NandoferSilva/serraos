#!/usr/bin/env python3
"""Memória do plasmashell: a mesma série com o Plasma do SerraOS sem o Pure Glass, com o Pure Glass 0.6 e com a prova.
Cada série começa com o plasmashell reiniciado: 3 min parado, dois avisos, 6 min parado."""
from base import *


def mem(rotulo):
    r = vm("p=$(pgrep -xo plasmashell); awk '/^(Pss|Pss_Anon|Pss_File|Pss_Shmem):/{printf \"%s %d  \", $1, $2/1024}' /proc/$p/smaps_rollup; awk '{print \"cpu\", $14+$15}' /proc/$p/stat", mostra=False)[1]
    log("MEM", rotulo, r)


def serie(rotulo):
    ui("systemctl --user restart plasma-plasmashell.service", mostra=False); time.sleep(30); parado()
    mem(f"{rotulo} · início")
    for k in range(3):
        time.sleep(60); mem(f"{rotulo} · parado {k + 1} min, sem avisos")
    for k in range(2):
        ui("notify-send -a Teste Aviso 'Aviso de teste'", mostra=False); time.sleep(8)
    mem(f"{rotulo} · dois avisos")
    for k in range(6):
        time.sleep(60); mem(f"{rotulo} · parado {k + 1} min, com avisos não lidos")
    foto(f"mem-{rotulo.replace(' ', '-')}")


log("esperando a VM:", espera_vm()); time.sleep(25); confere("sessão aberta", entrar())
vm("kwriteconfig6 --file kscreenlockerrc --group Daemon --key Autolock --type bool false", mostra=False)
vm(f"sudo pacman -U --noconfirm {' '.join(PACOTES[:3])} 2>&1 | tail -n 2", 400)
tema("escuro")
serie("sem Pure Glass")
ui("serraos-pure-glass ativar | tail -n 1"); time.sleep(14)
serie("Pure Glass 0.6")
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 1", 300); prova("ativar"); time.sleep(15)
serie("com a prova")
fim()
