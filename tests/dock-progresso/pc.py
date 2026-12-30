#!/usr/bin/env python3
"""Maré na Dock, rodada 3: ensaio do ajudante que conduz a conferência da 0.7.13-1 publicada no PC, do jeito que Fernando vai usar. O jogo aqui é o vkcube em tela cheia, com o MangoHud escondido como na Steam do PC."""
import os
AQR3 = os.path.dirname(os.path.abspath(__file__)); FR = open(os.path.join(AQR3, "prova.py")).read()
exec(compile(FR[:FR.index("\ndef tarefa_teste(")], os.path.join(AQR3, "prova.py"), "exec"))
H, M = "~/Downloads/SerraOS-conferencia-0.7.13/conferencia.sh", "~/SerraOS-0.7.13/conferencia.sh"; EST = "~/SerraOS-0.7.13/"
def roda(a, onde=M): r = ui(f"bash {onde} {a} < /dev/null; echo saiu $?", 120)[1]; time.sleep(2); return r
def solta(a): vm(f": > ~/ent; rm -f ~/s-{a}.txt; systemd-run --user --collect -q --unit=aj-{a} bash -c 'bash {M} {a} < <(tail -n +1 -f ~/ent) > ~/s-{a}.txt 2>&1; echo saiu >> ~/s-{a}.txt'", mostra=False)
def responde(*l): [vm(f"echo {shlex.quote(x)} >> ~/ent", mostra=False) for x in l]
def tela_(a): return vm(f"cat ~/s-{a}.txt", mostra=False)[1]
def ate(a, frase, s=120):
    f = time.time() + s
    while time.time() < f:
        if frase in tela_(a): return True
        time.sleep(1)
    log("não chegou a:", frase, "\n", tela_(a)); return False
def colar():
    time.sleep(9); w = consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("dolphin") >= 0) SAI([w.frameGeometry.x, w.frameGeometry.y, w.frameGeometry.width, w.frameGeometry.height].map(Math.round).join(","));'); x, y, l, h = [int(v) for v in w[-1].split(",")]; janela("dolphin", "workspace.activeWindow = w;"); clicar(x + int(l * .33), y + int(h * .7)); teclas("ctrl+a", "ctrl+c"); time.sleep(1); clicar(x + int(l * .85), y + int(h * .7)); teclas("ctrl+v"); time.sleep(3); fora()
def medidas(c): return [l.split() for l in vm(f"grep '^{c} ' {EST}medidas.txt", mostra=False)[1].splitlines()]
def anim_(): return vm("grep -c AnimationDurationFactor ~/.config/kdeglobals", mostra=False)[1].strip()
def pausar(q="Pausar"): a = tarefa_(); b = botao(a, q) if a else None; b and clicar(*b); time.sleep(1.2); fora(); return b is not None
def atalho(): qmp({"execute": "send-key", "arguments": {"keys": [{"type": "qcode", "data": k} for k in ("shift", "f2")], "hold-time": 250}}); time.sleep(0.4)
def copiando(): return next((x for x in avisos() if "opia" in x["titulo"] and pct(x) >= 0), None)
def sobra(): return vm("pgrep -af 'lento.py' | grep -v pgrep", mostra=False)[1].strip()
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-conferencia-0.7.13.zip && bsdtar -xf SerraOS-conferencia-0.7.13.zip; ls -lR ~/Downloads; v=$(pacman -Q mesa | cut -d' ' -f2); A=https://archive.archlinux.org/packages/v/vulkan-swrast; echo mesa $v; sudo pacman -U --noconfirm $A/vulkan-swrast-$(echo $v | sed 's/:/%3A/')-x86_64.pkg.tar.zst 2>&1 | tail -n 3; pacman -Q vulkan-swrast || sudo pacman -Sy --noconfirm --needed vulkan-swrast 2>&1 | tail -n 3; pacman -Q mangohud vulkan-tools vulkan-swrast mesa; ls /usr/share/vulkan/icd.d")
def antes_():
    r = roda("mesa", H); confere("mesa sem antes: recusa", "Falta o" in r, r); r = roda("antes", H); confere("antes", "Agora atualize" in r and "saiu 0" in r, r); r = roda("mesa"); confere("antes de atualizar: recusa", "Atualize antes" in r, r)
def atualiza_():
    r = candidata(); confere("0.7.11-1 → 0.7.13-1", "serraos-pure-glass 0.7.13-1" in r, r[-300:]); r = roda("mesa"); confere("antes de entrar de novo: percebe", "Encerre a sessão" in r, r); novo_login(); som(); assentar()
def mesa_():
    solta("mesa"); ate("mesa", "Ctrl+V", 30); colar(); confere("percebe a cópia sozinho", ate("mesa", "A cópia começou", 30)); t = []
    for k in range(4): ate("mesa", f"trecho {k + 1} de 4", 40); t.append(dock())
    log(t); ate("mesa", "Agora é com você", 20); time.sleep(1); m = medidas("mesa"); log(m); confere("quatro trechos: Plasma, Maré, Maré, Plasma", [x[2] for x in m] == ["voltar", "ativar", "ativar", "voltar"], m); confere("cada trecho dura 15 s", all(14.9 < float(x[4]) - float(x[3]) < 16.5 for x in m), m)
    v = sum(float(x[5]) for x in m if x[2] == "voltar") / 2; a = sum(float(x[5]) for x in m if x[2] == "ativar") / 2; confere("a medida enxerga a diferença entre os dois modos", a > v + 30, f"{v} {a}")
    responde("s", "s"); ate("mesa", "Pause a cópia", 10); limpa = pausar("Pausar"); time.sleep(3); a = dock(); time.sleep(3); b = dock(); log("pausada:", limpa, a, b); confere("ao pausar: nível parado e água serena", a["mare"]["onda"] == b["mare"]["onda"] and a["mare"]["situacao"] == "pausada" and a["valor"] == b["valor"], f"{a} {b}"); q = quadros(8); confere("pausada: nenhum redesenho", q <= 1, q); responde("", "s"); ate("mesa", "Continue a cópia", 10); pausar("Continuar"); time.sleep(5); c = dock(); confere("continua do mesmo ponto, sem salto", c["valor"] - b["valor"] <= 4 and not c["mare"]["sereno"], f"{b} {c}")
    responde("", "s"); ate("mesa", "Vou desligar", 10); time.sleep(6); d = dock(); d2 = sonda4("duracao"); time.sleep(4); e = dock(); log("sem animações:", d, d2, e); confere("animações desligadas: o Plasma percebe, a água para e o nível segue", int(float(d2)) < 2 and d["mare"]["sereno"] and e["valor"] >= d["valor"], f"{d} {d2} {e}")
    ate("mesa", "Animações desligadas às", 30); responde("s"); ate("mesa", "Animações de volta", 15); time.sleep(3); f = dock(); confere("animações de volta: a água anda, e a chave sai do arquivo", not f["mare"]["sereno"] and anim_() == "0", f"{f} {anim_()}"); responde("s"); confere("termina a cópia e sai", ate("mesa", "saiu", 40) and "terminou inteira" in tela_("mesa"), tela_("mesa")); confere("nada fica rodando", sobra() == "", sobra()); confere("a Maré segue ativa", estado_() == "Progresso na Dock: do SerraOS", estado_()); vm("pkill dolphin; pkill dolphin", mostra=False)
def interrompe_():
    """fechar o Konsole com as animações desligadas: a barra e as animações voltam sozinhas"""
    vm("systemctl --user stop aj-mesa 2>/dev/null; cp ~/SerraOS-0.7.13/medidas.txt ~/med; cp ~/SerraOS-0.7.13/testes.txt ~/tes; pkill dolphin; pkill dolphin", mostra=False); time.sleep(3); solta("mesa"); ate("mesa", "Ctrl+V", 30); colar(); ate("mesa", "Agora é com você", 130); responde("s", "s", "", "s", "", "s"); ate("mesa", "Vou desligar", 20); time.sleep(6); a = anim_(); vm("systemctl --user kill -s HUP aj-mesa; sleep 5", mostra=False); b = anim_(); vm("systemctl --user stop aj-mesa 2>/dev/null; cp ~/med ~/SerraOS-0.7.13/medidas.txt; cp ~/tes ~/SerraOS-0.7.13/testes.txt", mostra=False); time.sleep(1)
    confere("interrompido com as animações desligadas: elas voltam, a Maré fica e nada roda", a == "1" and b == "0" and estado_() == "Progresso na Dock: do SerraOS" and sobra() == "", f"{a} {b} {estado_()} {sobra()}"); vm("pkill dolphin; pkill dolphin", mostra=False); time.sleep(3); limpar_()
def jogo_():
    vm("grep '^mesa ' ~/SerraOS-0.7.13/medidas.txt | wc -l"); solta("jogo"); responde("vkcube"); ate("jogo", "Ctrl+V", 30); colar(); ate("jogo", "Abra o jogo", 40); vm("systemd-run --user --collect -q --unit=cubo -E MANGOHUD=1 -E MANGOHUD_CONFIG=no_display,toggle_hud=Shift_R+F12,position=top-left,fps,frametime vkcube --wsi xcb --width 640 --height 480", mostra=False); time.sleep(10); log(consulta('for (const w of workspace.windowList()) if (w.normalWindow) SAI(w.caption + " | " + w.resourceClass);'))
    janela("Vkcube", "w.fullScreen = true; workspace.activeWindow = w;"); time.sleep(4); foto("r3pc-1-jogo", 0.5); log(vm("p=$(pgrep -x vkcube); grep -c -i mangohud /proc/$p/maps; tr '\\0' '\\n' < /proc/$p/environ | grep -E 'MANGO|DISPLAY|^HOME'; ls /usr/share/vulkan/implicit_layer.d; journalctl --user -u cubo --no-pager -o cat | tail -n 8")[1]); atalho(); time.sleep(4); log(vm("ls -la ~/*.csv; head -c 600 ~/*.csv")[1]); foto("r3pc-2-jogo", 0.5); foco = consulta('SAI(workspace.activeWindow ? workspace.activeWindow.caption : "nada");')
    ok = ate("jogo", "Medi. Responda", 200); foco2 = consulta('SAI(workspace.activeWindow ? workspace.activeWindow.caption + " cheia=" + workspace.activeWindow.fullScreen : "nada");'); m = medidas("jogo"); log(m, foco, foco2); confere("mede sozinho, sem tirar o foco do jogo", ok and [x[2] for x in m] == ["voltar", "ativar", "ativar", "voltar"] and "cheia=true" in str(foco2), f"{m} {foco2}"); atalho(); time.sleep(1); vm("systemctl --user stop cubo", mostra=False); time.sleep(2); fora(); t = dock(); a = copiando(); log(t, a); foto("r3pc-3-volta", 0.3); confere("de volta à área de trabalho: o nível é o do aviso", t["mare"] and t["nativa"] == 0 and a and abs(t["valor"] - pct(a)) <= 1 and t["valor"] > 30, f"{t} {a and pct(a)}")
    responde("s", "s", "n", "s", ""); confere("termina e sai", ate("jogo", "saiu", 40) and "terminou inteira" in tela_("jogo"), tela_("jogo")); confere("nada fica rodando", sobra() == ""); vm("pkill dolphin; pkill dolphin", mostra=False)
def fim_():
    r = roda("fim"); t = vm(f"cat {EST}estado.txt", mostra=False)[1]; log(t); d = t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip(); confere("fim: versão, os dois testes e o arquivo", "0.7.13-1 instalado" in r and "Falta o teste" not in r and "Dock nova no Plasma em uso: sim" in t and "nenhuma" in t.split("== Quedas")[1][:20], r); confere("com tempos de quadro nos dois modos", t.count("p99") >= 6 and "sem tempos" not in t)
    confere("sem diferença nas configurações", "\n".join(x for x in d.splitlines() if "comando=" not in x and not re.search(r"\[Applets\]\[\d+\]", x)) == "", d); confere("sem o nome do usuário", "/home/teste" not in t); confere("nenhum registro do MangoHud solto na pasta pessoal", vm("ls ~/*.csv 2>/dev/null", mostra=False)[1].strip() == ""); vm("gio trash ~/SerraOS-0.7.13 ~/Downloads/SerraOS-conferencia-0.7.13 ~/Downloads/SerraOS-conferencia-0.7.13.zip; ls ~ ~/Downloads"); confere("a limpeza apaga as pastas", "0.7.13" not in vm("ls ~ ~/Downloads", mostra=False)[1])
for n, f in (("antes", antes_), ("atualiza", atualiza_), ("mesa", mesa_), ("interrompe", interrompe_), ("jogo", jogo_), ("fim", fim_)): parte(n, f)
fim()
