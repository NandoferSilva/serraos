#!/usr/bin/env python3
"""Piloto 04, rodada 1: os controles da bandeja com o desenho da Central de Controle, só na VM. PARTES escolhe os trechos."""
import os
AQ_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ_, "base4.py")).read(), os.path.join(AQ_, "base4.py"), "exec"))
cenario4()
def todos4(rot, ordem=(VO, BT, NM, BR)):
    M = {}
    for i in ordem:
        abrir4(i); longe4(); P4(f"{rot}-{NOMES4[i]}", 0.6); M[NOMES4[i]] = S5("const w = S.popup(), p = S.painel(); return [w.x, w.y, w.width, w.height, S.todos(p, (x) => x.objectName === 'serraos-traje').length]"); fechar4()
    log(rot, M); return M
def abas4(rot): abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); longe4(); P4(f"{rot}-volume-aplicativos", 0.4); toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 0.8); fechar4()
def visual_():
    """os quatro painéis antes e depois, nos dois temas"""
    A = {}
    for t in ("escuro", "claro"): tema(t); time.sleep(3); A[t] = todos4(f"vis-antes-{t}"); abas4(f"vis-antes-{t}")
    r = prova4("ativar"); confere("a prova liga", "Prova ligada" in r, r)
    for t in ("claro", "escuro"):
        tema(t); time.sleep(3); d = todos4(f"vis-depois-{t}"); abas4(f"vis-depois-{t}"); confere(f"{t}: os quatro painéis vestidos, no mesmo lugar e na mesma largura", all(v[4] > 3 and v[1:3] == A[t][k][1:3] and v[0] == A[t][k][0] for k, v in d.items()), d)
    abrir4(BT); toca4('("subtitle" in x) && x.title === "Mouse de teste"', 0.2); teclas("down", "spc"); time.sleep(1); P4("vis-bt-detalhes"); fechar4(); abrir4(NM); teclas("down", "down", "spc"); time.sleep(1.2); P4("vis-redes-detalhes"); fechar4()
    log("\n".join(diario4()[-12:]))
def diario_():
    e = erros4c(); confere("nenhum erro da prova no diário", e == "", e); quedas("no fim")
def volta_():
    """desligar: tudo como antes"""
    tema("escuro"); time.sleep(2); r = prova4("voltar"); confere("a prova desliga", "Prova desligada" in r, r); d = todos4("volta-escuro"); confere("nenhum traje fica", all(v[4] == 0 for v in d.values()), d)
    for n in ("volume", "bluetooth", "redes", "brilho"): k, x = igual(f"vis-antes-escuro-{n}", f"volta-escuro-{n}", (2097, 44, 2545, 700), 14); confere(f"{n}: a imagem de antes", k < 150, x)
TD = dict(visual=visual_, volta=volta_, diario=diario_)
P_ = os.environ.get("PARTES", "").split() or list(TD)
if "visual" not in P_: log(prova4("ativar"))
for n in P_: parte(n, TD[n])
fim()
