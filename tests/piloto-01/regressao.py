#!/usr/bin/env python3
"""Piloto 01: o que não pode mudar, com a prova ligada: calendário, Central, clique e miniaturas da Dock, espera de 350 ms e
o vidro da Dock ao desmaximizar. As medidas são as dos ensaios de cada peça."""
import os
AQ0 = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ0, "base.py")).read(), os.path.join(AQ0, "base.py"), "exec"))
def trecho(arq, de, ate): s = open(os.path.join(AQ0, "..", arq)).read(); i = s.index(de); return s[i:s.index(ate, i)]
exec(trecho("min-09/vidro.py", "from PIL import ImageStat", "def rastro(")); exec(trecho("min-09/clique.py", "def clica(", "\npreparar(")); exec(trecho("min-09/clique.py", "def mouse():", "def teclas_():")); exec(trecho("min-07/tempo.py", "import os, sys, statistics", "AQUI7")); exec(trecho("min-07/tempo.py", "def armar():", "def avisos():"))
instalar_tudo(); tocadores(SERRA)
def cal_bandeja(rot):
    """com o calendário aberto, clicar no volume: o que a bandeja faz"""
    R = []
    for k in range(3): clicar(1280, 20); time.sleep(1.2); x, y, _, _ = pt4(cmd("icone", VO)); clicar(x, y); time.sleep(1.2); R.append((medida()["vis"], cmd("quem", VO)[:4])); fecha_(); teclas("esc"); time.sleep(0.5)
    log(rot, "calendário aberto e clique no volume → bandeja à vista:", R); return [a for a, _ in R]
base_cal = cal_bandeja("sem a prova:")
r = prova_pacote(); log(vm("cd ~ && curl -fsSO http://10.0.2.2:8099/serraos-pure-glass-cor.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-pure-glass-cor.pkg.tar.zst 2>&1 | tail -n 1; pacman -Q serraos-pure-glass")[1]); r = prova_b("ativar"); confere("prova ligada", "Prova ligada" in r and any("moldura ligada" in x for x in registro_b()), r); novo_login(); som(); tocadores(SERRA); cena_t("video"); t0 = no_topo()
CAL = lambda: [x for x in vm("journalctl --user -b --no-pager -o cat | grep 'serraos-calendario:'", mostra=False)[1].splitlines() if "aberta" in x or "fechada" in x]
def topo():
    """calendário, Central e a troca entre eles e a bandeja"""
    clicar(1280, 20); time.sleep(1.2); a = CAL()[-1:]; F("r-calendario", (1060, 0, 1500, 460)); teclas("esc"); time.sleep(0.8); b = CAL()[-1:]; confere("calendário abre e fecha com Esc", a and "aberta" in a[0] and "fechada" in b[0], f"{a} {b}")
    n_ = no_topo; central_ok.__globals__["no_topo"] = lambda: re.sub(r" \d+=org.serraos.(sonda|prova.bandeja)", "", n_()); central_ok("com a prova", "r-central"); central_ok.__globals__["no_topo"] = n_; recortar("r-central", (2120, 0, 2560, 480))
    abre_(MI); clicar(1280, 20); time.sleep(1.2); m = medida(); c = CAL()[-1:]; confere("abrir o calendário fecha a bandeja", not m["vis"] and "aberta" in c[0], f"{m} {c}"); x, y, _, _ = pt4(cmd("icone", VO)); clicar(x, y); time.sleep(1.2); m = medida(); c = CAL()[-1:]; confere("clicar na bandeja fecha o calendário", "fechada" in c[0], f"{m} {c}"); fecha_(); r = cal_bandeja("com a prova:"); log("calendário aberto e clique na bandeja, sem e com a prova:", base_cal, r)
def espera_():
    """a espera das miniaturas"""
    armar(); D = dolphin(); c = serie_t("Dolphin:", D); confere("as miniaturas continuam abrindo em cerca de 350 ms", c and 340 <= c <= 700, c); pairar(D); F("r-miniaturas"); longe(); vm("pkill dolphin", mostra=False)
serie_t = serie                 # a do tempo; a das fotos da Dock volta a valer abaixo
bloco(topo); bloco(espera_); bloco(mouse)
exec(trecho("min-09/vidro.py", "def serie(", "REF = ")); 
def vidro_():
    """o vidro da Dock ao desmaximizar"""
    fechar_j(); cenario(1); R = ida_e_volta("com a prova", 3); confere("a Dock volta com o vidro, sem trecho transparente", not any(R), R); vm("pkill konsole", mostra=False)
bloco(vidro_); log("topo:", no_topo(), "antes:", t0); erros("regressão"); e = avisos_qml(); log("avisos do QML:", e)
prova_b("voltar"); fim()
