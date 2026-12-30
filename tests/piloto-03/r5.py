#!/usr/bin/env python3
"""Piloto 03, rodada 5: o anel da cópia que sumia no topo com o Não perturbe. Primeiro na 0.7.10-1, como no PC, depois na correção."""
import os
AQP3 = os.path.dirname(os.path.abspath(__file__)); FQ = open(os.path.join(AQP3, "prova.py")).read()
exec(compile(FQ[:FQ.index("\npreparar(com_prova=False)")], os.path.join(AQP3, "prova.py"), "exec"))
preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm("mkdir -p ~/.local/share/plasma/plasmoids && curl -fsS http://10.0.2.2:8099/sonda3.tar | tar x -C ~/.local/share/plasma/plasmoids; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
novo_login(); som(); PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda3"); });'); time.sleep(5); assentar()
def limpar_(): vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); for i in $(seq 1 80); do busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $i >/dev/null 2>&1; done", mostra=False)
exec(open(os.path.join(AQP3, "..", "r07-3", "copia.py")).read(), globals())
def passo(mb): vm("n=$(cut -d' ' -f1 /sys/fs/cgroup/user.slice/io.max | head -n 1); echo \"$n rbps=%d\" | sudo tee /sys/fs/cgroup/user.slice/io.max" % (mb * 1000000), mostra=False)
def acabar(): passo(80); esperar_copia(); time.sleep(4); passo(6)
def ver(n):
    """o que o topo mostra: a leitura do Plasma e a foto. nativo = largura de cada ícone do Plasma que está à vista"""
    folga(); o = js(sonda("topo")); foto(n, 0.1); recortar(n, (2180, 0, 2560, 44)); o["nativo"] = {re.sub("-symbolic$", "", i[0]): i[3] for i in o["icones"] if i[2] > 0.5 and i[3] > 0}; log(n, o); return o
def sino():
    """um aviso que passou sem ser visto: é o que deixa o sino no topo"""
    vm("mkdir -p ~/.local/share/applications; printf '[Desktop Entry]\\nType=Application\\nName=Agenda\\nIcon=office-calendar\\nExec=true\\nNoDisplay=true\\n' > ~/.local/share/applications/teste-agenda.desktop; export XDG_RUNTIME_DIR=/run/user/$(id -u); kbuildsycoca6 >/dev/null 2>&1; busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Notify 'susssasa{sv}i' Agenda 0 office-calendar 'Reunião' 'Sala da varanda' 0 1 desktop-entry s teste-agenda 1500", mostra=False); folga(); time.sleep(5)
R = {}
def janelas_de(c): return consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("%s") >= 0) SAI(w.caption);' % c)
def dolphins():
    """entrar de novo na sessão fecha as janelas da cópia"""
    if len(janelas_de("dolphin")) >= 2: return
    vm("pkill dolphin", mostra=False); time.sleep(1); abrir("dolphin --new-window /mnt/lento"); time.sleep(6); abrir("dolphin --new-window /home/teste/copias"); time.sleep(6); janela("lento", f"w.frameGeometry = {G('200, 700, 800, 500')};"); janela("copias", f"w.frameGeometry = {G('1050, 700, 800, 500')};"); janela("lento", "workspace.activeWindow = w;"); clicar(900, 1120); teclas("ctrl+a", "ctrl+c"); time.sleep(1.5); parado()
def cenas(v):
    r = R[v] = {}; dolphins()
    for cor in ("claro", "escuro"):
        tema(cor); time.sleep(5); limpar_(); time.sleep(1)
        # 2 vem primeiro: a sessão nova com o sino já no topo é o caso do PC, e cada ida e volta do Não perturbe muda o que o Plasma guardou
        sino(); r[cor, "2 sino"] = ver(f"r5-{v}-{cor}-2-sino"); nao_perturbe(); r[cor, "2 silêncio"] = ver(f"r5-{v}-{cor}-2-silencio"); copiar(); time.sleep(5); r[cor, "2 com sino, silêncio, cópia"] = ver(f"r5-{v}-{cor}-2-copia"); acabar(); r[cor, "2 depois"] = ver(f"r5-{v}-{cor}-2-depois"); nao_perturbe(); r[cor, "2 fim"] = ver(f"r5-{v}-{cor}-2-fim"); limpar_()
        # 3: o silêncio ligado no meio da cópia, e desligado depois dela, com o sino
        sino(); copiar(); time.sleep(5); r[cor, "3 sino e cópia"] = ver(f"r5-{v}-{cor}-3-copia"); nao_perturbe(); r[cor, "3 silêncio no meio"] = ver(f"r5-{v}-{cor}-3-meio"); acabar(); r[cor, "3 depois"] = ver(f"r5-{v}-{cor}-3-depois"); nao_perturbe(); sino(); r[cor, "3 fim"] = ver(f"r5-{v}-{cor}-3-fim"); limpar_()
        # 1: sem sino antes
        nao_perturbe(); copiar(); time.sleep(5); r[cor, "1 sem sino, silêncio, cópia"] = ver(f"r5-{v}-{cor}-1-copia"); acabar(); r[cor, "1 depois"] = ver(f"r5-{v}-{cor}-1-depois"); nao_perturbe(); limpar_()
    return r
def certo(k, o):
    """um símbolo só de cada vez: o anel do Plasma, o nosso círculo do Não perturbe ou o nosso sino"""
    n, d, c = o["nativo"], o["desenho"], bool(o.get("circulo") and o["circulo"][1] and o["circulo"][2] > 0.5)
    if "cópia" in k or "meio" in k: return o["copias"] == 1 and list(n) == ["notification-progress-inactive"] and d == "" and not c
    if "depois" in k or k.endswith("silêncio"): return n == {} and d == "" and c
    return n == {} and d != "" and not c
def antes_():
    r = cenas("0710"); ruins = [k for k, o in r.items() if not certo(k[1], o)]; log("NA 0.7.10-1, ERRADAS:", ruins); confere("0.7.10-1: na sessão nova, com o sino no topo, o anel da cópia some, como no PC", ("claro", "2 com sino, silêncio, cópia") in ruins and r["claro", "2 com sino, silêncio, cópia"]["copias"] == 1 and r["claro", "2 com sino, silêncio, cópia"]["nativo"] == {}, r["claro", "2 com sino, silêncio, cópia"]); confere("0.7.10-1: e o sino fica em dobro depois do Não perturbe", any("fim" in k[1] and "notification-active" in r[k]["nativo"] for k in ruins), ruins)
def corrigida_():
    r = candidata(); confere("0.7.10-1 → 0.7.11-1", "serraos-pure-glass 0.7.11-1" in r, r[-300:]); novo_login(); som(); assentar(); r = cenas("0711")
    for k, o in r.items(): confere(f"0.7.11-1 · {k[0]} · {k[1]}", certo(k[1], o), f"{o['nativo']} {o['desenho']} {o.get('circulo')}")
def geral_():
    """os outros símbolos do topo: a troca pelo nosso desenho continua valendo em todos, e a volta também"""
    d = [x for x in vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-topo: símbolo' | sort | uniq -c", mostra=False)[1].splitlines()]; log(d); foto("r5-topo", 0.1); recortar("r5-topo", (2000, 0, 2560, 44)); e = vm("journalctl --user -b --no-pager -o cat | grep -aE 'SimboloTopo|topo.*(Error|undefined|null)' | sort | uniq -c", mostra=False)[1].strip(); confere("nenhum erro dos símbolos no diário", e == "", e); q = vm("coredumpctl list --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|kwin'", mostra=False)[1].strip(); confere("o Plasma não caiu", q in ("0", ""), q)
for n, f in (("antes", antes_), ("corrigida", corrigida_), ("geral", geral_)): parte(n, f)
fim()
