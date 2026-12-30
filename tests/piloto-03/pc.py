#!/usr/bin/env python3
"""Piloto 03, rodada 2: ensaio do ajudante que leva a prova ao PC, do jeito que Fernando vai usar. O pacote é o mesmo artefato da bateria final da rodada 1."""
import os
AQP3 = os.path.dirname(os.path.abspath(__file__)); FQ = open(os.path.join(AQP3, "prova.py")).read()
exec(compile(FQ[:FQ.index("\npreparar(com_prova=False)")], os.path.join(AQP3, "prova.py"), "exec"))
preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm("mkdir -p ~/.local/share/plasma/plasmoids && curl -fsS http://10.0.2.2:8099/sonda3.tar | tar x -C ~/.local/share/plasma/plasmoids")
novo_login(); som(); PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda3"); });'); time.sleep(5); assentar(); T0 = no_topo()
D, H, M = "~/Downloads/SerraOS-prova-avisos", "~/Downloads/SerraOS-prova-avisos/prova.sh", "~/SerraOS-prova-avisos/prova.sh"
def roda(a, onde=M, entra="yes s", limite=300): r = ui(f"({entra}) | XDG_SESSION_TYPE=wayland bash {onde} {a}; echo saiu $?", limite)[1]; time.sleep(2); return r
def solta(a, entra): vm(f"rm -f ~/s-{a}.txt; systemd-run --user --collect -q --unit=aj-{a} bash -c \"({entra}) | XDG_SESSION_TYPE=wayland bash {M} {a} > ~/s-{a}.txt 2>&1; echo saiu >> ~/s-{a}.txt\"", mostra=False)
def fim_de(a, n=60):
    for _ in range(n):
        t = vm(f"cat ~/s-{a}.txt", mostra=False)[1]
        if t.rstrip().endswith("saiu"): return t
        time.sleep(2)
    return t
def tem(): return "0.1.0" in vm("pacman -Q serraos-prova-avisos 2>/dev/null", mostra=False)[1]
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-prova-avisos.zip && bsdtar -xf SerraOS-prova-avisos.zip; ls -lR ~/Downloads")
def recusas_():
    r = roda("desligar", H); confere("desligar sem ter ligado: recusa", "Não achei o registro" in r, r); r = roda("avisos", H); confere("avisos sem a prova: recusa", "não está ligada" in r, r)
    vm(f"cp -r {D} ~/torto; echo x >> ~/torto/serraos-prova-avisos-0.1.0-1-x86_64.pkg.tar.zst; mkdir ~/vazio; cp {H} ~/vazio/", mostra=False); r = roda("ligar", "~/torto/prova.sh"); confere("pacote diferente: recusa", "não confere" in r and not tem(), r); r = roda("ligar", "~/vazio/prova.sh"); confere("sem o pacote: recusa", "Falta o pacote" in r and not tem(), r)
def ligar_():
    guardar("antes"); r = roda("ligar", H); confere("ligar", "prova: ligada" in r and "saiu 0" in r and tem(), r[-1500:]); log(vm("cat ~/SerraOS-prova-avisos/antes/estado.txt")[1])
def avisos_():
    folga(); solta("avisos", "echo"); time.sleep(3); A = avisos(); F("pc-1-avisos"); log([(x["titulo"], x["vestidos"], [b[0] for b in x["botoes"]]) for x in A]); a = aviso("Montanha"); mover(a["x"] + 60, a["y"] + a["h"] - 12)      # perto da base: quando o aviso desce, o ponteiro continua nele
    for _ in range(30):
        time.sleep(1)
        if aviso("Mar") is None: break
    b = aviso("Montanha"); log("Montanha mudou de lugar?", a["y"], "→", b and b["y"]); clicar(*botao(b, "Subir")); r = fim_de("avisos"); folga(); log(r); confere("momento 1: uma resposta, no aviso certo, com as posições anotadas", "Certo: uma resposta só" in r and b["y"] > a["y"] and r.count("aviso: x") == 2 and "painel fixo" in r, r)
    solta("avisos", "echo"); time.sleep(3); clicar(*botao(aviso("Mar"), "Nadar")); time.sleep(1); clicar(*botao(aviso("Montanha"), "Descer")); r = fim_de("avisos"); folga(); confere("cliques em outro botão: o ajudante percebe", "Diferente do esperado" in r and "descer" in r and "nadar" in r, r)
    nao_perturbe(); r = roda("avisos"); nao_perturbe(); confere("com Não perturbe ligado: avisa e não manda nada", "está ligado" in r and "Nada foi feito" in r, r)
def captura2_():
    solta("captura", "sleep 25; yes s"); time.sleep(6); j = consulta('for (const w of workspace.windowList()) if (w.normalWindow) SAI(w.resourceClass + " · " + w.frameGeometry.x + "," + w.frameGeometry.y);'); log(j); janela("kcalc", "workspace.activeWindow = w;"); teclas("meta_l+print"); time.sleep(3); A = avisos(); F("pc-2-captura"); log([(x["app"], x["titulo"]) for x in A]); r = fim_de("captura"); confere("momento 2: a Calculadora abre e a captura é contada", "kcalc" in " ".join(j) and "nesta etapa: 1" in r, r); vm("pkill kcalc; pkill spectacle", mostra=False); limpar2()
def limpar2(): vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); for i in $(seq 1 60); do busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $i >/dev/null 2>&1; done", mostra=False)
def copia2_():
    solta("copia", "sleep 105; yes s"); time.sleep(9); foto("pc-3-dolphin", 0.2); w = consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("dolphin") >= 0) SAI([w.frameGeometry.x, w.frameGeometry.y, w.frameGeometry.width, w.frameGeometry.height].map(Math.round).join(","));'); log("Dolphin:", w)
    x, y, l, h = [int(v) for v in w[0].split(",")]; janela("dolphin", "workspace.activeWindow = w;"); clicar(x + int(l * .33), y + int(h * .7)); teclas("ctrl+a", "ctrl+c"); time.sleep(1); clicar(x + int(l * .85), y + int(h * .7)); teclas("ctrl+v"); time.sleep(8); folga(); A = avisos(); F("pc-3-copiando"); log(A); a = next((k for k in A if "opia" in k["titulo"]), None); confere("momento 3: a cópia aparece como tarefa do Dolphin, com porcentagem", a is not None and "Dolphin" in a["app"] and any(re.fullmatch(r"\d+%", t[0]) for t in a["textos"]), A)
    if a:
        pc_ = lambda: next((t[0] for k in avisos() for t in k["textos"] if re.fullmatch(r"\d+%", t[0])), "?"); clicar(*botao(a, "Pausar")); time.sleep(2); p1 = pc_(); time.sleep(5); p2 = pc_(); a = next(k for k in avisos() if "opia" in k["titulo"]); clicar(*botao(a, "Continuar")); time.sleep(5); p3 = pc_(); a = next(k for k in avisos() if "opia" in k["titulo"]); clicar(*botao(a, "Detalhes")); time.sleep(1); F("pc-3-detalhes"); confere("pausa de verdade e continua", p1 == p2 != p3, f"{p1} {p2} {p3}"); folga()
    r = fim_de("copia", 90); confere("a cópia termina inteira e o servidor de mentira sai", "terminou inteira" in r and vm("pgrep -af lento.py | grep -v pgrep", mostra=False)[1].strip() == "", r); vm("pkill dolphin; pkill dolphin", mostra=False); limpar2()
def historico2_():
    folga(); envia_ = vm("echo", mostra=False); solta("historico", "echo; sleep 9; echo; sleep 40; yes s"); time.sleep(12); sonda("abrir", NOTI); time.sleep(9); p = painel(); A = avisos(); foto("pc-4-historico", 0.2); recortar("pc-4-historico", (1980, 0, 2560, 1440)); log([(x["titulo"], x["y"]) for x in A], [t[0] for t in p["textos"]]); x = aviso("Segundo"); confere("momento 4: o primeiro está no histórico e o segundo chega flutuando", texto(p, "Primeiro teste") is not None and x is not None, [t[0] for t in p["textos"]])
    if x: clicar(*botao(x, "Ver"))
    r = fim_de("historico"); confere("responde uma vez, com as posições anotadas", "Segundo teste respondeu: ver" in r and "(1 vez)" in r and "painel aberto" in r, r); p = abrir_h(); confere("os dois avisos de teste saem do histórico", texto(p, "Primeiro teste") is None and texto(p, "Segundo teste") is None, [t[0] for t in p["textos"]]); fechar_h()
def desligar_():
    r = roda("desligar"); t = vm("cat ~/SerraOS-prova-avisos/estado.txt", mostra=False)[1]; log(t); d = t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip()
    confere("desligar: Pronto, sem sobras nem quedas", "Pronto. A prova saiu" in r and not tem() and "Sobras da prova: nenhuma" in t and "Pure Glass: igual" in t and "durante a prova: 0" in t, r[-900:]); d2 = "\n".join(x for x in d.splitlines() if "comando=" not in x and not re.search(r"\[Applets\]\[\d+\]", x)); confere("configuração igual à do começo", d2 == "", d); confere("sem o nome do usuário no arquivo", "/home/teste" not in t, [x for x in t.splitlines() if "/home" in x]); guardar("depois"); e = prefs("antes", "depois"); confere("e por fora do ajudante também", e == "" and no_topo() == T0, e)
    r = roda("ligar"); confere("ligar outra vez, pela cópia guardada", "prova: ligada" in r, r[-500:]); r = roda("desligar"); confere("e sair outra vez", "Pronto. A prova saiu" in r, r[-500:]); vm("command -v gio && gio trash ~/SerraOS-prova-avisos ~/Downloads/SerraOS-prova-avisos ~/Downloads/SerraOS-prova-avisos.zip; ls ~ ~/Downloads"); confere("o comando de limpeza apaga as pastas", "SerraOS-prova" not in vm("ls ~ ~/Downloads", mostra=False)[1])
for n, f in (("recusas", recusas_), ("ligar", ligar_), ("avisos", avisos_), ("captura", captura2_), ("copia", copia2_), ("historico", historico2_), ("desligar", desligar_)): parte(n, f)
fim()
