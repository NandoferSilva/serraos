#!/usr/bin/env python3
"""Piloto 04, levantamento: como os quatro painéis são hoje e de que peças são feitos. Não instala prova nenhuma."""
import os
AQ_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ_, "base4.py")).read(), os.path.join(AQ_, "base4.py"), "exec"))
base_pc(); audio4(); wifi4()
novo_login(); som() if False else None; audio4(); time.sleep(2); tocar4()
PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda5"); });'); time.sleep(5); assentar()
def mostra(i, rot):
    n = NOMES4[i] + rot; log("abrir", n, abrir4(i)); P4("rec-" + n); t = S5("return S.arvore(S.painel())", 0.4); open(f"previa/r07-7-arvore-{n}.txt", "w").write(str(t)); log(n, "linhas:", str(t).count("\n"), "·", S5("const p = S.painel(); return p ? [S.todos(p, () => true).length, S.todos(p, S.vista).length] : null"))
def tudo():
    for t in ("escuro", "claro"):
        tema(t); time.sleep(3)
        for i in (VO, BT, NM, BR): mostra(i, "-" + t); fechar4()
    abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); P4("rec-volume-aplicativos"); open("previa/r07-7-arvore-volume-aplicativos.txt", "w").write(str(S5("return S.arvore(S.painel())", 0.4))); fechar4()
    abrir4(BT); toca4('("expanded" in x) && ("subtitle" in x)', 0.2); teclas("down", "spc"); time.sleep(1); P4("rec-bt-aberto"); open("previa/r07-7-arvore-bt-aberto.txt", "w").write(str(S5("return S.arvore(S.painel())", 0.4))); fechar4()
    abrir4(NM); teclas("down", "down", "spc"); time.sleep(1.2); P4("rec-redes-aberto"); open("previa/r07-7-arvore-redes-aberto.txt", "w").write(str(S5("return S.arvore(S.painel())", 0.4))); fechar4()
    abrir4(VO); open("previa/r07-7-arvore-popup.txt", "w").write(str(S5("return S.arvore(S.popup().contentItem, 14)", 0.4)))
parte("levantamento", tudo); fim()
