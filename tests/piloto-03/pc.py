#!/usr/bin/env python3
"""Piloto 03, rodada 5: ensaio do ajudante que conduz a conferência da 0.7.11-1 publicada no PC, do jeito que Fernando vai usar."""
import os
AQP3 = os.path.dirname(os.path.abspath(__file__)); FQ = open(os.path.join(AQP3, "prova.py")).read()
exec(compile(FQ[:FQ.index("\npreparar(com_prova=False)")], os.path.join(AQP3, "prova.py"), "exec"))
preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm("mkdir -p ~/.local/share/plasma/plasmoids && curl -fsS http://10.0.2.2:8099/sonda3.tar | tar x -C ~/.local/share/plasma/plasmoids; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
novo_login(); som(); PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda3"); });'); time.sleep(5); assentar()
H, M = "~/Downloads/SerraOS-conferencia-0.7.11/conferencia.sh", "~/SerraOS-0.7.11/conferencia.sh"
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
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-conferencia-0.7.11.zip && bsdtar -xf SerraOS-conferencia-0.7.11.zip; ls -lR ~/Downloads")
def ver(n):
    """o que está à vista no lugar do sino: o anel do Plasma, o nosso círculo ou o nosso sino"""
    o = js(sonda("topo")); foto(n, 0.1); recortar(n, (2180, 0, 2560, 44)); l = [i[0] for i in o["icones"] if i[2] > 0.5 and i[3] > 0] + ([o["desenho"]] if o["desenho"] else []) + (["círculo"] if o.get("circulo") and o["circulo"][1] and o["circulo"][2] > 0.5 else []); log(n, o, l); return l
def antes_():
    r = roda("teste", H); confere("teste sem antes: recusa", "Falta o" in r, r); guardar("antes"); r = roda("antes", H); confere("antes", "Agora atualize" in r and "saiu 0" in r, r); r = roda("teste"); confere("antes de atualizar: recusa", "Atualize antes" in r, r)
def atualiza_():
    r = candidata(); confere("0.7.10-1 → 0.7.11-1", "serraos-pure-glass 0.7.11-1" in r, r[-300:]); r = roda("teste"); confere("antes de entrar de novo: percebe", "Encerre a sessão" in r, r); novo_login(); som(); assentar()
def teste_():
    solta("teste", "echo; sleep 14; echo s; sleep 22; echo s; sleep 105; echo; echo s; echo s; sleep 30; echo s"); time.sleep(11); a = ver("r5pc-1-sino"); time.sleep(4); nao_perturbe(); time.sleep(3); b = ver("r5pc-2-silencio"); time.sleep(12); colar(); time.sleep(4); c = ver("r5pc-3-copia"); time.sleep(62); d = ver("r5pc-4-depois"); time.sleep(22); nao_perturbe(); time.sleep(3); e = ver("r5pc-5-sino"); r = fim_de("teste"); log(r)
    confere("a sequência inteira, um símbolo de cada vez", a == ["serra-notifications-active"] and b == ["círculo"] and c == ["notification-progress-inactive"] and d == ["círculo"] and e == ["serra-notifications-active"], f"{a} {b} {c} {d} {e}"); confere("o ajudante acompanha até o fim", "terminou inteira" in r and "depois da cópia: ligado" in r and "Pronto. Tirei" in r and "continuou ligado" not in r, r); confere("e não deixa nada rodando", vm("pgrep -af 'lento.py|avisa.py' | grep -v pgrep", mostra=False)[1].strip() == ""); vm("pkill dolphin; pkill dolphin", mostra=False)
    r = roda("teste", M, "echo; echo n"); confere("sem sino: para e avisa", "Parei aqui" in r, r)
def fim_():
    r = roda("fim"); t = vm("cat ~/SerraOS-0.7.11/estado.txt", mostra=False)[1]; log(t); d = t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip(); confere("fim: versão, teste e arquivo", "0.7.11-1 instalado" in r and "Falta o teste" not in r and "Topo novo no Plasma em uso: sim" in t and "nenhuma" in t.split("== Quedas")[1][:20], r); confere("sem diferença nas configurações", "\n".join(x for x in d.splitlines() if "comando=" not in x and not re.search(r"\[Applets\]\[\d+\]", x)) == "", d); confere("sem o nome do usuário", "/home/teste" not in t); vm("gio trash ~/SerraOS-0.7.11 ~/Downloads/SerraOS-conferencia-0.7.11 ~/Downloads/SerraOS-conferencia-0.7.11.zip; ls ~ ~/Downloads"); confere("a limpeza apaga as pastas", "0.7.11" not in vm("ls ~ ~/Downloads", mostra=False)[1])
for n, f in (("antes", antes_), ("atualiza", atualiza_), ("teste", teste_), ("fim", fim_)): parte(n, f)
fim()
