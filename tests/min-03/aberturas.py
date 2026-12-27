#!/usr/bin/env python3
"""Rodada 3, complemento: as aberturas do Firefox (anterior e próximo), sem e com a prova, e o Tab que passa do fim."""
import os, sys
FONTE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prova.py")).read()
exec(compile(FONTE[:FONTE.index("\npreparar(com_prova=False)")], os.path.abspath(__file__), "exec"))
from PIL import ImageChops
preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas.debug=true\\n' > ~/.config/QtProject/qtlogging.ini")
som(); papel(MANTIQUEIRA); fixar(); fx_preparar(); novo_login(); som(); vm("pkill dolphin; pkill konsole", mostra=False); time.sleep(3); W = (1204, 1400)
RB = aberturas("base", 15, True)
vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep miniaturas | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 2", 300)
r = ui("serraos-prova-miniaturas ativar", 60)[1]; confere("ativar", "Prova ativa" in r, r); time.sleep(18); fixar()
RP = aberturas("prova", 15, False)
i = FONTE.index("    def dock_ate(p):"); j = FONTE.index("    focos = lambda"); import textwrap; exec(textwrap.dedent(FONTE[i:j]))
focos = lambda: [y.split("foco:")[1].strip() for y in min_log() if "foco:" in y]
fx(pag(*A), 18); fx(pag(*B), 14); ativar_j("Oceano"); n = dock_ate(W); teclas("ret"); time.sleep(1.2); a = dica(); n0 = len(focos()); teclas("tab", "tab"); f = focos()[n0:]; b = dica(); teclas("tab"); time.sleep(0.8); c = dica(); F("4-tab-passando-do-fim"); teclas("esc"); time.sleep(0.8); confere("Tab: as duas janelas; depois o seletor fecha e o foco segue pela Dock", a and f == ["0", "1"] and b and c is None and "Oceano" in quem(), f"{n} {a} {f} {b} {c} {quem()}"); fx_fim()
erros("prova"); r = ui("serraos-prova-miniaturas desativar", 60)[1]; confere("desativar", "Prova desativada" in r, r); fim()
