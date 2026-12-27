#!/usr/bin/env python3
"""Rodada 5: a bateria da rodada 3 (mídia por janela, teclado, temas, faltas), agora sobre a candidata integrada."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "min-03", "prova.py"); s = open(p).read()
def t(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
t("serraos.miniaturas.debug=true", "serraos.miniaturas=true")
i = s.index('vm("cd /tmp; f=$(curl'); j = s.index("time.sleep(18); fixar()", i)
s = s[:i] + 'r = candidata(); confere("a candidata entrou", "serraos-pure-glass 0.7.3-1" in r, r[-300:]); r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; confere("ativar", "Pronto" in r, r); ' + s[j:]
QM = "$(find /usr/lib/qt6/qml/org/serraos/miniaturas -name %s)"
i = s.index("    def falta(n):"); j = s.index("    for n in (", i)
s = s[:i] + '''    vm("rm -rf ~/mini; cp -r /usr/lib/qt6/qml/org/serraos/miniaturas ~/mini")
    def falta(n):
        vm("sudo cp -r ~/mini/. /usr/lib/qt6/qml/org/serraos/miniaturas/", mostra=False); f = "/usr/lib/qt6/qml/org/serraos/miniaturas"
        if n == "midia": vm(f"sudo find {f} -name Midia.qml -delete")
        elif n: vm(f"""sudo sed -i 's/"{n}", "isGroup"/"{n}X", "isGroup"/' $(find {f} -name Miniaturas.qml); grep -rc '{n}X' {f} --include=Miniaturas.qml""")
        PL()
''' + s[j:]
t('for n in ("windows", "janela"):', 'for n in ("windows",):')
i = s.index('r = ui("serraos-prova-miniaturas desativar"'); j = s.index("time.sleep(18); fixar(); abrir_grupo()", i)
s = s[:i] + 'r = ui("serraos-pure-glass miniaturas voltar", 60)[1] + antigos("serraos-pure-glass"); confere("voltar", "voltaram ao que eram" in r and "serraos-pure-glass 0.7.2-1" in r, r[-300:]); ui(PLASMA, mostra=False); ' + s[j:]
t("sudo pacman -R --noconfirm serraos-prova-miniaturas 2>&1 | tail -n 1; ", "")
exec(compile(s.replace("os.path.abspath(__file__)", repr(p)), p, "exec"))
