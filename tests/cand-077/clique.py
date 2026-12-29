#!/usr/bin/env python3
"""0.7.4: clicar num aplicativo com várias janelas traz a última usada; as miniaturas ficam para o ponteiro parado e para
o Enter. A partir da 0.7.3-2, que é a que está no PC. Só dados de teste."""
import os
AQUI8 = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQUI8, "candidata.py"); FONTE5 = open(C).read()
exec(compile(FONTE5[:FONTE5.index("\npreparar(com_prova=False)")], C, "exec"))
ANOT = "~/.local/share/serraos-pure-glass/dock-antes-0.7.3"
def anot(): return vm(f"cat {ANOT} 2>/dev/null", mostra=False)[1].split()
def clica(p, e=1.0): clicar(*p); time.sleep(e)
def usar_j(*nomes):
    for n in nomes: ativar_j(n); time.sleep(0.7)

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml; mkdir -p ~/oceano; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o ~/oceano/1-Oceano.webm")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); haruna_fim(); fx_preparar(); novo_login(); som(); vm("pkill dolphin; pkill konsole; pkill haruna", mostra=False); time.sleep(3); guardar("antes"); k0 = chaves(); t0 = no_topo(); log("0.7.2:", k0)
r = vm("cd ~ && curl -fsSO http://10.0.2.2:8099/serraos-pure-glass-0.7.3-2-x86_64.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-pure-glass-0.7.3-2-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass", 200)[1]; ui("serraos-pure-glass miniaturas ativar", 60); time.sleep(16); fixar(); k3 = chaves(); log("0.7.3-2:", r[-40:], k3, anot())
log("######## 1. a atualização"); r = candidata(); confere("da 0.7.3-2 para a 0.7.7, como atualização", "serraos-pure-glass 0.7.7-1" in r and chaves() == k3, r[-300:]); ui(PLASMA, mostra=False); time.sleep(18); fixar()
cena(); usar_j("Dois", "onsole"); longe(); clica(J); a = dica(); confere("sem aplicar a preferência, o clique continua como na 0.7.3", a is not None and "onsole" in quem(), f"{a} {quem()}"); clica(J); longe()
r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; time.sleep(18); fixar(); k4 = chaves(); confere("aplicar: só o clique muda, e a anotação ganha o valor de antes", "Pronto" in r and k4 == k3.replace("groupedTaskVisualization=1", "groupedTaskVisualization=0") and anot()[-1] == "valor:1" and len(anot()) == 5, f"{r} {k4} {anot()}"); log(vm("serraos-pure-glass estado | grep Dock", mostra=False)[1] or ui("serraos-pure-glass estado | grep Dock")[1])
r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; confere("aplicar de novo não faz nada", "já foram aplicadas" in r and chaves() == k4, r)

def mouse():
    """o clique"""
    cena(); usar_j("Um", "Tres", "Dois", "onsole"); longe(); mover(*J); time.sleep(0.1); clica(J); a = quem(); b = frente(); confere("de outro programa: um clique traz a última janela usada", a == b == "Dois" and dica() is None, f"{a} {b} {dica()}")
    V = [a]
    for _ in range(3): clica(J); V.append(quem())
    confere("já nele: cada clique passa à seguinte, até dar a volta", sorted(V[:3]) == ["Dois", "Tres", "Um"] and V[3] == V[0], V)
    for n in ("Tres", "Um"):
        usar_j(n, "onsole"); longe(); clica(J); confere(f"outra última usada ({n}): vem ela, não a da esquerda", quem() == n, quem())
    usar_j("Um", "Dois", "onsole"); longe(); mover(*J); time.sleep(1.5); a = dica(); clica(J); b = quem(); c = frente(); confere("com as miniaturas já à vista: o clique ativa, e elas fecham", a and b == c == "Dois" and dica() is None and marca() == "0", f"{a} {b} {c} {dica()}")
    S = []
    for n in ("Tres", "Um", "Dois", "Tres"):
        usar_j(n, "onsole"); longe(); mover(*J); time.sleep(1.5); a = dica(); clica(J, 0.5); b = dica(); time.sleep(1.5); S.append((a is not None, b is None, dica() is None, quem() == n))
    confere("quatro vezes seguidas: abertas, o clique as fecha e elas não voltam com o mouse parado", all(all(x) for x in S), S)
    time.sleep(1.2); d = dica(); longe(); mover(*J); time.sleep(1.5); e = dica(); confere("com o mouse parado depois do clique elas não voltam; saindo e voltando, sim", d is None and e is not None, f"{d} {e}"); longe()
    usar_j("Um", "Tres"); minimizar_j("Tres"); usar_j("onsole"); longe(); clica(J, 1.5); a = quem(); log("a última usada estava minimizada: veio", a, pilha()); confere("última usada minimizada: vem uma janela do aplicativo, restaurada", a in CORES and f"{a} (min)" not in " ".join(pilha()), f"{a} {pilha()}"); arrumar()
    p0 = pilha(); c = abre(); anda_ate(mini(c, 0, 3)); a = frente(); longe(); confere("a espiada e a volta continuam iguais", a in CORES and frente() == "outra" and pilha() == p0, f"{a} {pilha()}")
    c = abre(); p = mini(c, 2, 3); anda_ate(p); a = frente(); clica(p); confere("clicar na miniatura continua escolhendo a janela", a == quem(), f"{a} {quem()}"); arrumar()
def teclas_():
    """Enter e Espaço na Dock"""
    q0 = quem()
    for n, tecla_ in (("Enter", "ret"), ("Espaço", "spc")):
        k = dock_ate(J); f0 = len(focos()); teclas(tecla_); time.sleep(1.2); a = dica(); q = quem(); teclas("tab"); time.sleep(0.4); teclas("tab"); time.sleep(0.4); f = focos()[f0:]; F(f"2-{tecla_}"); teclas("esc"); time.sleep(0.9); b = dica(); teclas("esc"); time.sleep(0.6); confere(f"{n} num grupo abre as miniaturas; Tab navega; Esc fecha e devolve", k and a and f == ["0", "1"] and b is None and quem() == q0, f"{k} {a} {q} {f} {b} {quem()}")
    k = dock_ate(J); teclas("ret"); time.sleep(1.2); teclas("tab"); time.sleep(0.4); teclas("ret"); time.sleep(1.2); confere("Enter na miniatura ativa a escolhida", quem() in CORES and dica() is None, quem()); arrumar()
def uma_so():
    """aplicativo com uma janela, e o Firefox com duas"""
    K = icone("onsole"); usar_j("Um", "onsole"); longe(); clica(K); a = [x for x in pilha() if "onsole" in x]; clica(K); confere("uma janela só: o clique continua minimizando e trazendo de volta", "(min)" in a[0] and "onsole" in quem(), f"{a} {quem()}")
    fx(pag(*A), 18); fx(pag("P", "Roteiros da serra")); usar_j("Roteiros", "Oceano", "onsole"); longe(); X = icone("Oceano"); clica(X); a = quem(); x = anda("A"); clica(X); b = quem(); y = anda("A"); confere("Firefox com duas janelas: a última usada, depois a outra, sem mexer no vídeo", "Oceano" in a and "Roteiros" in b and x[0] and y[0], f"{a} {b} {x} {y}"); fx_fim()
for f in (mouse, teclas_, uma_so): bloco(f)
erros("clique")

log("######## 2. quem experimentou antes de atualizar")
vm(f"head -4 {ANOT} > /tmp/a4 && cp /tmp/a4 {ANOT}", mostra=False); r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; time.sleep(16); confere("com o clique já trocado à mão: a anotação guarda o valor original", anot()[-1] == "valor:1" and len(anot()) == 5 and chaves() == k4, f"{anot()} {chaves()}")
log("######## 3. volta"); fechar_j(); vm("pkill konsole", mostra=False)
r = ui("serraos-pure-glass miniaturas voltar", 60)[1]; time.sleep(16); confere("voltar devolve as três chaves", chaves() == k0 and not anot(), f"{k0} → {chaves()}"); r = antigos("serraos-pure-glass"); novo_login(); guardar("volta"); d = compara("antes", "volta"); confere("de volta à 0.7.2: tudo como no começo", d == "" and no_topo() == t0 and "0.7.2-1" in r, d)
import glob
for f in glob.glob("previa/r07-7-*.png"):
    if any(k in f for k in ("agora", "qual", "tab-", "cena")): os.remove(f)
fim()
