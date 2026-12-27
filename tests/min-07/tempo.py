#!/usr/bin/env python3
"""Rodada 7: quanto tempo o mouse precisa ficar parado no ícone até o seletor aparecer. Na 0.7.2 e na candidata, medido
pelo próprio KWin: do ponteiro entrar no ícone até a janela do seletor existir. Só dados de teste."""
import os, sys, statistics
AQUI7 = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQUI7, "candidata.py"); FONTE5 = open(C).read()
exec(compile(FONTE5[:FONTE5.index("\npreparar(com_prova=False)")], C, "exec"))
def armar():
    script_kwin('''let dentro = false; let r = [0, 0, 0, 0];
workspace.cursorPosChanged.connect(() => { const p = workspace.cursorPos; const d = p.y > 1366 && p.x > 900 && p.x < 1700; if (d && !dentro) print("TEMPO entrou " + Date.now()); dentro = d; });
workspace.windowAdded.connect((w) => { if (w.tooltip) print("TEMPO abriu " + Date.now()); });''')
def tempos(): return [(x.split()[-2], int(x.split()[-1])) for x in vm("journalctl --user -b --no-pager -o cat | grep -oE 'TEMPO [a-z]+ [0-9]+'", mostra=False)[1].splitlines()]
def uma(p, espera=2.0):
    n = len(tempos()); longe(); time.sleep(0.6); mover(*p); time.sleep(espera); t = tempos()[n:]; e = [v for k, v in t if k == "entrou"]; a = [v for k, v in t if k == "abriu"]; longe(); time.sleep(0.4)
    return a[0] - e[0] if a and e else None
def serie(rot, p, n=10):
    L = [uma(p) for _ in range(n)]; V = [x for x in L if x is not None]; log(rot, L, "· mediana", statistics.median(V) if V else None, "ms"); return statistics.median(V) if len(V) == n else None
def dolphin(): vm("pkill dolphin", mostra=False); time.sleep(2); abrir_grupo(); return icone("Fotos-da-serra")
def avisos(): return [x for x in min_log() if "espera de" in x]

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); novo_login(); som(); vm("pkill dolphin; pkill konsole", mostra=False); time.sleep(3); guardar("antes"); armar()
L = (1016, 1400)      # o lançador: a dica dele não é um aplicativo, e não deve mudar
D = dolphin(); b = serie("0.7.2, Dolphin:", D); bl = serie("0.7.2, lançador:", L, 4); confere("a base espera os 700 ms do Plasma", b and 690 <= b <= 1100, b)
vm("pkill dolphin", mostra=False); r = candidata(); confere("a candidata entrou", "serraos-pure-glass 0.7.3-2" in r, r[-300:]); r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; time.sleep(18); fixar(); log(avisos())
D = dolphin(); c = serie("candidata, Dolphin (aberto depois):", D); cl = serie("candidata, lançador:", L, 4); log(avisos()[-2:])
confere("a candidata abre uns 350 ms antes", b and c and 250 <= b - c <= 450 and c >= 340, f"{b} → {c}"); confere("a dica do lançador fica como era", bl and cl and abs(bl - cl) < 120, f"{bl} → {cl}")
pairar(D); F("tempo-dolphin"); d0 = dica(); time.sleep(1.2); confere("o seletor abre uma vez só e fica", d0 and dica() == d0, f"{d0} {dica()}"); longe()
log("######## atravessar e clicar")
for passo in (0.05, 0.1, 0.2):
    n = len(tempos()); longe()
    for x in range(1016, 1530, 72): mover(x, 1400); time.sleep(passo)
    longe(); time.sleep(0.8); log(f"atravessar a Dock, {passo:.2f} s por ícone: abriu", len([1 for k, _ in tempos()[n:] if k == "abriu"]), "vez(es)")
n = len(tempos()); longe()
for x in range(1016, 1530, 36): mover(x, 1400); time.sleep(0.05)
longe(); time.sleep(0.8); confere("atravessar a Dock não abre nada", not [1 for k, _ in tempos()[n:] if k == "abriu"], tempos()[n:])
vm("pkill dolphin", mostra=False); time.sleep(2); abrir("konsole"); time.sleep(5); K = icone("onsole"); ui("true", mostra=False); minimizar_j("onsole"); time.sleep(1); longe(); n = len(tempos()); mover(*K); time.sleep(0.12); clicar(*K); time.sleep(1.8); a = [1 for k, _ in tempos()[n:] if k == "abriu"]; confere("clicar logo ativa a janela, sem o seletor surgir depois", not a and "onsole" in quem(), f"{tempos()[n:]} {quem()}"); longe(); vm("pkill konsole", mostra=False)
log("######## a preferência do KDE manda")
def kde(v): ui("kwriteconfig6 --file plasmarc --group PlasmaToolTips --key Delay --notify " + (f"-- {v}" if v is not None else "--delete"), mostra=False); time.sleep(1.5)
D = dolphin(); kde(-1); x = uma(D); kde(150); y = serie("KDE em 150:", D, 4); kde(1200); z = serie("KDE em 1200:", D, 4); kde(None); w = serie("KDE de volta ao padrão:", D, 4)
confere("dicas desligadas no KDE: nada abre", x is None, x); confere("um tempo menor escolhido no KDE vale", y and y < c - 100, f"{y} {c}"); confere("um tempo maior, e o padrão: vale o da Dock", z and w and abs(z - c) < 120 and abs(w - c) < 120, f"{z} {w} {c}")
ui(PLASMA, mostra=False); time.sleep(18); fixar(); D = icone("Fotos-da-serra"); v = serie("depois de reiniciar o Plasma:", D, 4); confere("depois de reiniciar o Plasma: igual", v and abs(v - c) < 120, v)
erros("tempo"); vm("pkill dolphin", mostra=False)
r = ui("serraos-pure-glass miniaturas voltar", 60)[1] + antigos("serraos-pure-glass"); ui(PLASMA, mostra=False); time.sleep(18); fixar(); D = dolphin(); g = serie("de volta à 0.7.2:", D, 4); guardar("volta"); d = compara("antes", "volta"); confere("a volta à 0.7.2 devolve o tempo e a configuração", g and abs(g - b) < 120 and d == "", f"{g} {d}")
import glob
for f in glob.glob("previa/r07-7-*.png"):
    if any(k in f for k in ("agora", "qual", "tab-", "cena")): os.remove(f)
fim()
