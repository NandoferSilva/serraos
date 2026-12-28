#!/usr/bin/env python3
"""Rodada 5: a bateria da rodada 3 (mídia por janela, teclado, temas, faltas), agora sobre a candidata integrada."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "min-03", "prova.py"); s = open(p).read()
def t(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
t("serraos.miniaturas.debug=true", "serraos.miniaturas=true")
i = s.index('vm("cd /tmp; f=$(curl'); j = s.index("time.sleep(18); fixar()", i)
s = s[:i] + 'r = candidata(); confere("a candidata entrou", "serraos-pure-glass 0.7.5-1" in r, r[-300:]); r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; confere("ativar", "Pronto" in r, r); ' + s[j:]
QM = "$(find /usr/lib/qt6/qml/org/serraos/miniaturas -name %s)"
i = s.index("    def falta(n):"); j = s.index("    for n in (", i)
s = s[:i] + '''    def falta(n):
        """troca o módulo por uma variante do mesmo código, montada só para isto: o QML vai embutido na biblioteca"""
        vm(f"cd ~ && rm -rf variante && mkdir variante && curl -fsS http://10.0.2.2:8099/faltas/{n or 'inteiro'}.tar | tar -x -C variante && sudo rm -rf /usr/lib/qt6/qml/org/serraos/miniaturas && sudo cp -r variante/miniaturas /usr/lib/qt6/qml/org/serraos/ && ls /usr/lib/qt6/qml/org/serraos/miniaturas"); PL()
''' + s[j:]
i = s.index('r = ui("serraos-prova-miniaturas desativar"'); j = s.index("time.sleep(18); fixar(); abrir_grupo()", i)
s = s[:i] + 'r = ui("serraos-pure-glass miniaturas voltar", 60)[1] + antigos("serraos-pure-glass"); confere("voltar", "voltaram ao que eram" in r and "serraos-pure-glass 0.7.2-1" in r, r[-300:]); ui(PLASMA, mostra=False); ' + s[j:]
t("sudo pacman -R --noconfirm serraos-prova-miniaturas 2>&1 | tail -n 1; ", "")
# 0.7.4: o clique no grupo não abre mais o seletor; o nativo é conferido parando o ponteiro
t("clicar(*D); time.sleep(0.9); a1 = dica()", "pairar(D, 1.6); a1 = dica()"); t("clicar(*D); time.sleep(0.9); confere(f\"sem '{n}'", "longe(); confere(f\"sem '{n}'")
if os.environ.get("SO_ABERTURAS"):      # só a comparação das aberturas do Firefox
    i = s.index("for f in (b1, b2"); j = s.index("RP = aberturas", i); s = s[:i] + s[j:]
exec(compile(s.replace("os.path.abspath(__file__)", repr(p)), p, "exec"))
