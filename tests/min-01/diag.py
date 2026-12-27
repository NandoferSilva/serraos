#!/usr/bin/env python3
"""O ponteiro num ícone que acabou de entrar na Dock: é da prova ou já é da base?"""
import os
s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prova.py")).read()
exec(s[:s.index('log("######## 1. base')])
def ver(rot):
    abrir_j("Vermelha", "Azul"); J = icone("Vermelha"); R = []
    for x in (J[0] - 72, J[0] - 36, J[0] - 28, J[0] - 20, J[0], J[0] + 20): pairar((x, 1400), 1.6); d = dica(); R.append((x, d is not None)); foto(f"d-{rot}-{x}", 0.2); recortar(f"d-{rot}-{x}", (820, 1300, 1700, 1440))
    log(rot, "· 1ª vez", R); pairar((1100, 1400), 2); pairar(J); log(rot, "· depois do Dolphin:", dica())
    mover(1300, 1400); time.sleep(0.5)
    for x in range(1300, J[0], 12): mover(x, 1400); time.sleep(0.03)
    time.sleep(1.6); log(rot, "· chegando pela Dock:", dica())
    longe(); time.sleep(25); pairar(J); log(rot, "· 25 s depois:", dica()); ativar_j("Azul"); pairar(J); log(rot, "· outra janela ativa:", dica())
    longe(); fechar_j(); abrir_j("Vermelha"); J = icone("Vermelha"); pairar(J); log(rot, "· segunda abertura, uma janela:", dica()); longe(); fechar_j()
ver("base-0.7.2")
vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep miniaturas | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 1", 300)
ui("serraos-prova-miniaturas ativar", 60); time.sleep(18); fixar(); ver("prova")
ui("serraos-prova-miniaturas desativar", 60); time.sleep(18)
# o painel do Plasma sem o vidro da SerraOS
ui("serraos-pure-glass central retirar; serraos-pure-glass desativar", 90); time.sleep(20); ver("sem-pure-glass")
fim()
