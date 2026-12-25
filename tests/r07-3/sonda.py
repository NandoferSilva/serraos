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

def mem(rotulo):
    log("MEM", rotulo, vm("p=$(pgrep -xo plasmashell); awk '/^(Pss|Pss_Anon|Pss_Shmem|Private_Dirty):/{printf \"%s %d MB  \", $1, $2/1024}' /proc/$p/smaps_rollup", mostra=False)[1])


mem("início")
for r in range(4):
    for _ in range(10):
        clicar(*BOTAO); time.sleep(0.5); clicar(*BOTAO); time.sleep(0.5)
    parado(); time.sleep(3); mem(f"{(r + 1) * 10} aberturas")
time.sleep(60); mem("60 s parado")
tema("claro"); tema("escuro"); mem("duas trocas de tema")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "copia.py")).read())
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel(); parado()
foto("s1-np-antes", 0.5)
copiar(); foto("s1-copia-topo", 6)
mover(*SINO); foto("s1-dica", 2)
clicar(*SINO); time.sleep(2.5); mover(1280, 1000); foto("s1-copia-janela", 1); log(copiando())
teclas("esc"); time.sleep(1); mem("durante a cópia")
esperar_copia(); foto("s1-logo-apos"); time.sleep(8); foto("s1-depois")
mem("depois da cópia")

# saída cancelada pela Central, com o Não perturbe ligado
vm("printf 'linha original\\n' > ~/rascunho.txt")
abrir("kwrite /home/teste/rascunho.txt"); time.sleep(7)
janela("rascunho", "workspace.activeWindow = w;"); digitar("alterado "); time.sleep(1)
energia(); clicar(*ACAO["encerrar"]); time.sleep(4); teclas("esc"); time.sleep(1)
abrir_painel(); clicar(*ENERGIA); time.sleep(1); foto("s2-antes-dos-10s")
time.sleep(9); foto("s2-cancelavel")
clicar(*ACAO["encerrar"]); time.sleep(1.5); foto("s2-cancelada")
vm("echo plasmashell $(pgrep -xc plasmashell) kwrite $(pgrep -xc kwrite); journalctl --user -b --no-pager -o cat | grep -E 'serraos-controle|serraos.controle' | tail -n 8")
time.sleep(130); vm("echo plasmashell $(pgrep -xc plasmashell) kwrite $(pgrep -xc kwrite)"); mem("fim")
fim()
