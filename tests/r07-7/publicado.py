#!/usr/bin/env python3
"""0.7 r8: o caminho exato do PC — 0.6.0 com a prova ativa e `sudo pacman -Syu` pelo canal de verdade."""
from base import *

preparar(); som(); papel(MANTIQUEIRA); fixar()
prova("ativar"); time.sleep(18); novo_login(); guardar("pc"); t0 = no_topo()
vm("yes n | sudo LC_ALL=pt_BR.UTF-8 pacman -Syu 2>&1 | tail -n 40", 300)          # só as perguntas, sem aceitar
r = vm("sudo LC_ALL=pt_BR.UTF-8 pacman -Syu --noconfirm 2>&1 | tail -n 60; pacman -Q | grep serraos-; pacman -Q plasma-workspace kwin qt6-base", 900)[1]
confere("pelo canal: 0.7.0 no lugar da prova, painel 0.1.8", "serraos-pure-glass 0.7.0" in r and "serraos-prova-07 0" not in r.split("serraos-acesso")[-1] and "painel 0.1.8" in r, r[-900:])
vm("sudo systemctl reboot", mostra=False); time.sleep(25); log("volta:", espera_vm()); time.sleep(20); entrar(); som(); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(3); parado()
guardar("novo"); confere("mesmos miniaplicativos e configurações", no_topo() == t0 and compara("pc", "novo") == "", compara("pc", "novo")); central_ok("publicado", "pub-central")
c = vm("ldd /usr/lib/qt6/qml/org/serraos/*/*.so /usr/bin/serraos-onedrive-painel | grep 'not found'", mostra=False)[1]; confere("bibliotecas completas", c == "", c)
erros("publicado"); fim()
