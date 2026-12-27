#!/usr/bin/env python3
"""Rodada 4: ensaio do ajudante que vai para o PC, do jeito que Fernando vai usar: zip em Downloads, ligar, fotos,
vidro, desligar; e a volta à mão que ele escreve."""
import base64, io, os, sys, zipfile
AQUI4 = os.path.dirname(os.path.abspath(__file__)); FONTE = open(os.path.join(AQUI4, "..", "min-03", "prova.py")).read()
exec(compile(FONTE[:FONTE.index("\npreparar(com_prova=False)")], os.path.join(AQUI4, "..", "min-03", "prova.py"), "exec"))
W = (1204, 1400); H = "~/Downloads/SerraOS-miniaturas/miniaturas.sh"; M = "~/SerraOS-miniaturas/miniaturas.sh"
def nivel_agora(): return vm("kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia", mostra=False)[1].strip()
def espera(proc, n=60):
    for _ in range(n):
        if vm(f"pgrep -fc '{proc}'", mostra=False)[1].split("\n")[0].strip() in ("0", ""): return True
        time.sleep(1)
    return False
def surge(proc, n=40):
    for _ in range(n):
        if vm(f"pgrep -fc '{proc}'", mostra=False)[1].split("\n")[0].strip() not in ("0", ""): return True
        time.sleep(0.5)
    return False
def nativo(nome): abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F(nome); longe(); vm("pkill dolphin", mostra=False); time.sleep(2)

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas.debug=true\\n' > ~/.config/QtProject/qtlogging.ini")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); fx_preparar(); nivel("low"); novo_login(); som(); vm("pkill dolphin; pkill konsole; pkill haruna", mostra=False); time.sleep(3); guardar("pc"); t0 = no_topo()
longe(); foto("0-dock", 0.4); recortar("0-dock", (980, 1350, 1580, 1440)); nativo("1-nativo-dolphin")
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-miniaturas.zip && bsdtar -xf SerraOS-miniaturas.zip; ls -lR ~/Downloads; which spectacle ffmpeg ffprobe bsdtar kscreen-doctor coredumpctl")

log("######## recusas")
r = ui(f"bash {H} desligar")[1]; confere("desligar sem ter ligado: recusa e não muda nada", "Não achei o registro" in r, r)
r = ui("cp -r ~/Downloads/SerraOS-miniaturas ~/torto; echo x >> ~/torto/*.zst; echo | bash ~/torto/miniaturas.sh ligar; rm -rf ~/torto")[1]; confere("pacote diferente do ensaiado: recusa", "não confere" in r and "prova" not in vm("pacman -Qq | grep prova", mostra=False)[1], r)
r = ui("mkdir -p ~/.local/share/plasma/plasmoids/org.serraos.lancador; echo | bash " + H + " ligar; rmdir -p ~/.local/share/plasma/plasmoids/org.serraos.lancador 2>/dev/null; true")[1]; confere("lançador próprio na pasta do usuário: recusa", "Já existe um lançador seu" in r, r)

log("######## ligar")
r = ui(f"echo | bash {H} ligar; echo saiu $?", 300)[1]; confere("ligar", "Ligada." in r and "saiu 0" in r, r[-900:]); time.sleep(8); fixar(); log(vm("cat ~/SerraOS-miniaturas/COMO-VOLTAR.txt ~/SerraOS-miniaturas/antes/estado.txt; ls ~/SerraOS-miniaturas")[1])
r = ui(f"echo | bash {H} ligar")[1]; confere("ligar de novo: avisa que já está ligada", "já está ligada" in r, r)
abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); c = card(); F("2-dolphin"); confere("a prova está na Dock", c and abs(c[2] - 441) < 1 and abs(c[3] - 174) < 1, c); longe(); vm("pkill dolphin", mostra=False); time.sleep(2)
fx(pag(*A), 18); abrir(f"bash -c 'bash {M} foto firefox-uma > ~/foto.log 2>&1'"); time.sleep(1.5); mover(*W); time.sleep(13); longe(); log(vm("cat ~/foto.log")[1]); fx(pag(*B), 14)
abrir(f"bash -c 'bash {M} foto firefox-duas > ~/foto.log 2>&1'"); time.sleep(1.5); mover(*W); time.sleep(13); longe(); fx_fim()

log("######## vidro")
abrir(f"bash -c 'echo | bash {M} vidro > ~/vidro.log 2>&1'"); L2 = []
for n in (1, 2):
    surge("[S]erraOS-miniaturas/janelas.qml"); time.sleep(6); J = icone("Serra"); L2.append(nivel_agora()); mover(1280, 700); time.sleep(0.4); mover(J[0] - 30, J[1]); time.sleep(1.5); log("seletor:", dica()); foto(f"tela-vidro-{n}", 0.2); espera("[S]erraOS-miniaturas/janelas.qml", 25); longe()
time.sleep(4); r = vm("cat ~/vidro.log; ls -l ~/SerraOS-miniaturas/fotos")[1]; confere("vidro: duas fotos, e o nível volta ao que era", L2 == ["low", "off"] and nivel_agora() == "low" and "vidro-1-low.png" in r and "vidro-2-off.png" in r, f"{L2} {nivel_agora()} {r}")

log("######## Konsole sem o Plasma"); vm("systemctl --user stop plasma-plasmashell.service", mostra=False); time.sleep(3); teclas("ctrl+alt+t"); time.sleep(6); k = consulta('for (const w of workspace.windowList()) if (w.normalWindow) SAI(w.resourceClass);'); confere("sem a Dock e o topo, Ctrl+Alt+T abre o Konsole", any("konsole" in x for x in k), k); vm("pkill konsole; systemctl --user start plasma-plasmashell.service", mostra=False); time.sleep(18); fixar()

log("######## desligar")
r = ui(f"bash {M} desligar; echo saiu $?", 300)[1]; confere("desligar", "Pronto. A prova saiu" in r and "saiu 0" in r and "ficou diferente" not in r, r[-900:]); time.sleep(6); fixar()
with zipfile.ZipFile(io.BytesIO(base64.b64decode(vm("base64 -w0 ~/SerraOS-miniaturas/SerraOS-miniaturas-pc.zip", mostra=False)[1]))) as a:
    nomes = a.namelist(); [open("previa/r07-7-pc-" + os.path.basename(n), "wb").write(a.read(n)) for n in nomes if n.endswith(".png")]; t = a.read("estado.txt").decode()
log(t); confere("o arquivo: estado e quatro fotos, sem o nome do usuário, nada mudado, sem sobras nem quedas", len([n for n in nomes if n.endswith(".png")]) == 4 and "teste" not in t and t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip() == "" and "Sobras da prova: nenhuma" in t and "durante a prova: 0" in t, nomes)
nativo("3-nativo-dolphin"); q, x = igual("1-nativo-dolphin", "3-nativo-dolphin", (0, 0, 920, 300), 40); confere("o seletor da 0.7.2 voltou", q < 3000, x)
fx(pag(*A), 18); confere("o Firefox abre e toca depois da volta", anda("A")[0], anda("A")); fx_fim()

log("######## de novo, com a volta à mão")
r = ui(f"echo | bash {H} ligar; echo saiu $?", 300)[1]; time.sleep(8); c = [y.strip() for y in vm("cat ~/SerraOS-miniaturas/COMO-VOLTAR.txt", mostra=False)[1].splitlines() if y.startswith("  ") and "miniaturas.sh" not in y]; log(c)
r = "\n".join(ui(y.replace("pacman -R", "pacman -R --noconfirm"), 120)[1] for y in c); time.sleep(18); fixar(); nativo("4-nativo-dolphin"); q, x = igual("1-nativo-dolphin", "4-nativo-dolphin", (0, 0, 920, 300), 40); confere("a volta à mão, pelos três comandos escritos", len(c) == 3 and q < 3000 and "prova" not in vm("pacman -Qq | grep prova; ls ~/.local/share/plasma/plasmoids 2>/dev/null | grep lancador", mostra=False)[1], f"{c} {x} {r[-300:]}")
novo_login(); guardar("volta"); d = compara("pc", "volta"); longe(); foto("5-dock", 0.4); recortar("5-dock", (980, 1350, 1580, 1440)); confere("depois de entrar de novo: configuração, topo e Dock como no começo", d == "" and no_topo() == t0 and igual("0-dock", "5-dock", (0, 0, 600, 90))[0] == 0, d)
fim()
