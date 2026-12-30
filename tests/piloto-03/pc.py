#!/usr/bin/env python3
"""Piloto 03, rodada 4: ensaio do ajudante que conduz a conferência da 0.7.10-1 publicada no PC, do jeito que Fernando vai usar."""
import os
AQP3 = os.path.dirname(os.path.abspath(__file__)); FQ = open(os.path.join(AQP3, "prova.py")).read()
exec(compile(FQ[:FQ.index("\npreparar(com_prova=False)")], os.path.join(AQP3, "prova.py"), "exec"))
preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm("mkdir -p ~/.local/share/plasma/plasmoids && curl -fsS http://10.0.2.2:8099/sonda3.tar | tar x -C ~/.local/share/plasma/plasmoids; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
novo_login(); som(); PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda3"); });'); time.sleep(5); assentar()
H, M = "~/Downloads/SerraOS-conferencia-0.7.10/conferencia.sh", "~/SerraOS-0.7.10/conferencia.sh"
def roda(a, onde=M, entra="yes s", limite=300): r = ui(f"({entra}) | bash {onde} {a}; echo saiu $?", limite)[1]; time.sleep(2); return r
def solta(a, entra): vm(f"rm -f ~/s-{a}.txt; systemd-run --user --collect -q --unit=aj-{a} bash -c \"({entra}) | bash {M} {a} > ~/s-{a}.txt 2>&1; echo saiu >> ~/s-{a}.txt\"", mostra=False)
def fim_de(a, n=90):
    for _ in range(n):
        t = vm(f"cat ~/s-{a}.txt", mostra=False)[1]
        if t.rstrip().endswith("saiu"): return t
        time.sleep(2)
    return t
def tarefa_(): return next((x for x in avisos() if "opia" in x["titulo"]), None)
def pct(o): return next((int(t[0][:-1]) for t in o["textos"] if re.fullmatch(r"\d+%", t[0])), -1)
def colar():
    time.sleep(9); w = consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("dolphin") >= 0) SAI([w.frameGeometry.x, w.frameGeometry.y, w.frameGeometry.width, w.frameGeometry.height].map(Math.round).join(","));'); x, y, l, h = [int(v) for v in w[-1].split(",")]; janela("dolphin", "workspace.activeWindow = w;"); clicar(x + int(l * .33), y + int(h * .7)); teclas("ctrl+a", "ctrl+c"); time.sleep(1); clicar(x + int(l * .85), y + int(h * .7)); teclas("ctrl+v"); time.sleep(6)
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-conferencia-0.7.10.zip && bsdtar -xf SerraOS-conferencia-0.7.10.zip; ls -lR ~/Downloads")
def antes_():
    r = roda("fim", H); confere("fim sem antes: recusa", "Não achei o registro" in r, r); r = roda("silencio", H); confere("teste sem antes: recusa", "Falta o" in r, r); guardar("antes"); r = roda("antes", H); confere("antes: anota e manda atualizar", "Agora atualize" in r and "saiu 0" in r and "Não perturbe: desligado" in r, r); r = roda("silencio"); confere("teste antes de atualizar: recusa", "Atualize antes" in r, r); log(vm("cat ~/SerraOS-0.7.10/antes/estado.txt")[1])
def atualiza_():
    r = candidata(); confere("0.7.10-1 instalada", "0.7.10-1" in r, r[-300:]); r = roda("silencio"); confere("antes de entrar de novo: percebe", "Encerre a sessão" in r, r); novo_login(); som(); assentar()
def silencio_():
    r = roda("silencio"); confere("com o Não perturbe desligado: pede para ligar", "Ligue o Não perturbe" in r and "Nada foi feito" in r, r); nao_perturbe(); solta("silencio", "sleep 75; yes s"); colar(); s1 = sonda("sinal"); recortar_topo = foto("r4-1-topo", 0.2); r = fim_de("silencio"); s2 = sonda("sinal"); foto("r4-2-topo-depois", 0.2); confere("a cópia ocupa o topo e o Não perturbe volta", "opia" in s1 and "notifications-disabled" in s2, f"{s1} · {s2}"); confere("a cópia termina inteira e o ajudante sai", "terminou inteira" in r and "depois da cópia: ligado" in r and vm("pgrep -af lento.py | grep -v pgrep", mostra=False)[1].strip() == "", r); r = roda("claro"); confere("com o Não perturbe ligado, o teste claro não começa", "Desligue na Central" in r, r); nao_perturbe(); vm("pkill dolphin; pkill dolphin", mostra=False); limpar_()
def jogo_():
    solta("jogo", "sleep 60; yes s"); time.sleep(5); abrir_j("Jogo"); time.sleep(2); janela("Jogo", "w.fullScreen = true; workspace.activeWindow = w;"); time.sleep(24); foto("r4-3-jogo", 0.2); A = avisos(); teclas("g", "h"); time.sleep(22); janela("Jogo", "w.fullScreen = false;"); r = fim_de("jogo"); vm("pkill -f janelas.qml", mostra=False); log(r); confere("jogo: enviado, nada na tela e o teclado no mesmo lugar", "avisos na tela: 0 e 0" in r and "teclado: sim" in r and A == [], f"{r} {A}"); confere("e o aviso de teste sai", vm("pgrep -af avisa.py | grep -v pgrep", mostra=False)[1].strip() == "")
    # o ajudante precisa enxergar um aviso quando ele existe, senão o zero acima não prova nada
    solta("controle", "true"); vm("systemd-run --user --collect -q --unit=ctl bash -c \"cd ~/SerraOS-0.7.10; python3 -I avisa.py 8000 T 'Controle' x - 0 a=A\"", mostra=False); time.sleep(1.5); fn = vm("sed -n '/^kwin() {/,/^}/p;/^avisos_na_tela/p' ~/SerraOS-0.7.10/conferencia.sh > ~/f.sh; export XDG_RUNTIME_DIR=/run/user/$(id -u); . ~/f.sh; avisos_na_tela", mostra=False)[1]; confere("controle: com um aviso à vista, ele conta 1", fn.strip().endswith("1"), fn); time.sleep(9); limpar_()
def claro_():
    r = roda("claro"); confere("no tema escuro: espera o claro, sem mexer em nada", "está escuro" in r, r); tema("claro"); time.sleep(4); solta("claro", "sleep 185; yes s"); colar(); folga(); a = tarefa_(); F("r4-4-claro"); confere("a cópia aparece", a is not None and pct(a) >= 0, a)
    if a:
        clicar(*botao(a, "Mostrar detalhes")); time.sleep(8); folga(); a = tarefa_(); F("r4-5-claro-detalhes"); confere("detalhes com o gráfico", a["graficos"] == 1, a["graficos"]); clicar(*botao(a, "Ocultar detalhes")); time.sleep(1); clicar(*botao(tarefa_(), "Minimizar")); time.sleep(1.5); confere("minimizar", tarefa_() is None); p = abrir_h(); p1 = pct(p); time.sleep(6); p2 = pct(painel()); clicar(*botao(painel(), "Restaurar")); time.sleep(1.5); a = tarefa_(); confere("segue no histórico e volta, com tempo de sobra", 0 <= p1 < p2 < 70 and a is not None, f"{p1} {p2} {a and pct(a)}"); fechar_h()
    r = fim_de("claro", 150); confere("a cópia lenta termina inteira", "terminou inteira" in r, r); vm("pkill dolphin; pkill dolphin", mostra=False); limpar_()
def fim_():
    tema("escuro"); time.sleep(4); r = roda("fim"); t = vm("cat ~/SerraOS-0.7.10/estado.txt", mostra=False)[1]; log(t); d = t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip(); confere("fim: versão, testes e arquivo", "0.7.10-1 instalado" in r and "Falta o teste" not in r and "Avisos novos no Plasma em uso: sim" in t and "nenhuma" in t.split("== Quedas")[1][:20], r); confere("sem diferença nas configurações", "\n".join(x for x in d.splitlines() if "comando=" not in x and not re.search(r"\[Applets\]\[\d+\]", x)) == "", d); confere("sem o nome do usuário", "/home/teste" not in t); vm("gio trash ~/SerraOS-0.7.10 ~/Downloads/SerraOS-conferencia-0.7.10 ~/Downloads/SerraOS-conferencia-0.7.10.zip; ls ~ ~/Downloads"); confere("a limpeza apaga as pastas", "0.7.10" not in vm("ls ~ ~/Downloads", mostra=False)[1])
def limpar_(): vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); for i in $(seq 1 60); do busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $i >/dev/null 2>&1; done", mostra=False)
for n, f in (("antes", antes_), ("atualiza", atualiza_), ("silencio", silencio_), ("jogo", jogo_), ("claro", claro_), ("fim", fim_)): parte(n, f)
fim()
