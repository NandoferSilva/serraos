#!/usr/bin/env python3
"""0.7.4: clicar com as miniaturas já abertas: elas somem? Na 0.7.2 (nativo), e na candidata, com uma e com três janelas."""
import os
AQUI8 = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQUI8, "clique.py"); F8 = open(C).read()
exec(compile(F8[:F8.index("\npreparar(com_prova=False)")], C, "exec"))
def armar():
    script_kwin('''workspace.windowAdded.connect((w) => { if (w.tooltip) print("DICA abriu " + Date.now()); });
workspace.windowRemoved.connect((w) => { if (w.tooltip) print("DICA fechou " + Date.now()); });
workspace.windowActivated.connect((w) => { print("DICA ativa " + Date.now() + " " + (w ? w.caption : "nenhuma")); });''')
def linha(): return vm("journalctl --user -b --no-pager -o cat | grep -oE 'DICA (abriu|fechou|ativa) [0-9]+.*'", mostra=False)[1].splitlines()
def bruto(b="left"):
    for x in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": x, "button": b}}]}}); time.sleep(0.06)
def caso(rot, p, antes="onsole", vezes=3):
    for v in range(vezes):
        usar_j(antes); longe(); n = len(linha()); mover(*p); time.sleep(1.5); t = time.time(); bruto(); time.sleep(3); L = linha()[n:]; b = int(L[0].split()[2]) if L else 0; log(rot, v, "·", [f"{int(x.split()[2]) - b} {x.split()[1]} {' '.join(x.split()[3:])[:12]}" for x in L], "· no fim:", "aberta" if dica() else "fechada", "·", quem())
    longe()
def valor(v): opcao_ = f"for (const p of panels()) for (const w of p.widgets()) if (w.type === \\\"org.kde.plasma.icontasks\\\") {{ w.currentConfigGroup = [\\\"General\\\"]; w.writeConfig(\\\"groupedTaskVisualization\\\", {v}); }}"; ui(f'busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s "{opcao_}"', mostra=False); time.sleep(1); log(chaves())
preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
som(); papel(MANTIQUEIRA); fixar(); novo_login(); som(); armar()
cena(); valor(0); caso("0.7.2, três janelas:", J); fechar_j(); abrir_j("Um"); arrumar(); PL(); U = icone("Um"); caso("0.7.2, uma janela:", U); fechar_j()
candidata(); ui("serraos-pure-glass miniaturas ativar", 60); time.sleep(16); fixar()
cena(); caso("candidata, três janelas:", J); fechar_j(); abrir_j("Um"); arrumar(); PL(); U = icone("Um"); caso("candidata, uma janela:", U)
fim()
