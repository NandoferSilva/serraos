#!/usr/bin/env python3
"""Rodada 6: ensaio do ajudante do PC com o pacote exato da rodada 5 (montado no ensaio 52145372723), do jeito que
Fernando vai usar: ligar, fotos, relatório, voltar (com a senha esquecida no meio) e a volta à mão."""
import os, sys, io, base64, zipfile
AQUI6 = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQUI6, "..", "min-05", "candidata.py"); FONTE5 = open(C).read()
exec(compile(FONTE5[:FONTE5.index("\npreparar(com_prova=False)")], C, "exec"))
H, M = "~/Downloads/SerraOS-073/teste.sh", "~/SerraOS-073/teste.sh"
def pacote(): return vm("pacman -Q serraos-pure-glass", mostra=False)[1].strip()
def dolphins(n): vm("pkill dolphin", mostra=False); time.sleep(2); abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F(n); longe(); vm("pkill dolphin", mostra=False); time.sleep(2)
def ler():
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(vm("base64 -w0 ~/SerraOS-073/SerraOS-073-pc.zip", mostra=False)[1]))) as a:
        for n in a.namelist():
            if n.endswith(".png"): open("previa/r07-7-pc-" + os.path.basename(n), "wb").write(a.read(n))
        return a.namelist(), a.read("estado.txt").decode()
mudou = lambda t: [x for x in t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip().splitlines() if x]

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.calendario.debug=true\\nserraos.miniaturas=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml; mkdir -p ~/oceano; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o ~/oceano/1-Oceano.webm")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); haruna_fim(); fx_preparar(); nivel("low"); novo_login(); som(); vm("pkill dolphin; pkill konsole; pkill haruna", mostra=False); time.sleep(3); guardar("antes")
longe(); foto("0-dock", 0.4); recortar("0-dock", (980, 1350, 1580, 1440)); t0 = no_topo(); k0 = chaves(); dolphins("0-nativo-dolphin")
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-073.zip && bsdtar -xf SerraOS-073.zip; ls -lR ~/Downloads; ls -l /var/cache/pacman/pkg | grep pure-glass")

log("######## recusas")
r = ui(f"bash {H} voltar")[1]; confere("voltar sem ter ligado: recusa", "Não achei o registro" in r and "0.7.2-1" in pacote(), r)
r = ui("cp -r ~/Downloads/SerraOS-073 ~/torto; echo x >> ~/torto/*.zst; echo | bash ~/torto/teste.sh ligar; rm -r ~/torto")[1]; confere("pacote diferente do ensaiado: recusa", "não confere" in r and "0.7.2-1" in pacote(), r)
r = ui(f"mkdir -p ~/.local/share/plasma/plasmoids/org.serraos.lancador; echo | bash {H} ligar; rmdir ~/.local/share/plasma/plasmoids/org.serraos.lancador")[1]; confere("cópia de prova no perfil: recusa", "Ainda há uma cópia" in r and "0.7.2-1" in pacote(), r)

log("######## ligar")
r = ui(f"echo | bash {H} ligar; echo saiu $?", 300)[1]; confere("ligar", "Pronto: a 0.7.3" in r and "saiu 0" in r and "quebrado" not in r and "0.7.3-1" in pacote(), r[-900:]); time.sleep(8); fixar(); log(vm("cat ~/SerraOS-073/COMO-VOLTAR.txt ~/SerraOS-073/antes/estado.txt; ls -R ~/SerraOS-073")[1])
r = ui(f"echo | bash {H} ligar")[1]; confere("ligar de novo: avisa", "já está instalada" in r, r)
def uso():
    """depois de ligar: espiada, retorno e vídeo"""
    cena(); p0 = pilha(); c = abre(); V = []
    for i in (0, 1, 2): anda_ate(mini(c, i, 3)); V.append(frente())
    longe(); confere("espiada ligada, e sair devolve", sorted(V) == ["Dois", "Tres", "Um"] and frente() == "outra" and pilha() == p0 and marca() == "0", f"{V} {pilha()}")
    fechar_j(); vm("pkill konsole", mostra=False); fx(pag(*A), 18)
bloco(uso)
abrir(f"bash -c 'bash {M} foto dock-video > ~/foto.log 2>&1'"); time.sleep(1.5); mover(*W); time.sleep(13); longe(); r = vm("cat ~/foto.log")[1]; confere("foto", "foto guardada" in r, r); fx_fim()
log("######## relatório, ficando na 0.7.3")
r = ui(f"bash {M} relatorio; echo saiu $?", 120)[1]; n, t = ler(); log(t); confere("relatório: só as duas preferências, sem nome de usuário, sem quedas", "continua na 0.7.3" in r and "Outra configuração" not in r and sorted(x.split(": ", 1)[1] for x in mudou(t)) == ["< highlightWindows=false", "> highlightWindows=true", "> indicateAudioStreams=false"] and "teste/" not in t and "/home" not in t and "esquecida: nenhuma" in t and "KWin ou do Firefox durante o usuario: 0" in t and any("dock-video" in x for x in n), f"{r} {n} {mudou(t)}")

log("######## voltar, com a senha esquecida na primeira vez")
r = ui(f"mkdir -p ~/falso; printf '#!/bin/bash\\nexit 1\\n' > ~/falso/sudo; chmod +x ~/falso/sudo; PATH=$HOME/falso:$PATH bash {M} voltar; echo saiu $?", 200)[1]; confere("sem a senha: avisa o que falta", "ainda não foi reinstalada" in r and "saiu 1" in r and "0.7.3-1" in pacote() and chaves() == k0, r[-500:]); time.sleep(12)
r = ui(f"bash {M} voltar; echo saiu $?", 300)[1]; confere("de novo: completa a volta", "Pronto. O PC voltou à 0.7.2." in r and "ficou diferente" not in r and "saiu 0" in r and "0.7.2-1" in pacote(), r[-700:]); n, t = ler(); log(t); confere("o arquivo da volta: nada mudado", mudou(t) == [] and "/home" not in t, mudou(t))
time.sleep(4); fixar(); dolphins("1-nativo-dolphin"); q, x = igual("0-nativo-dolphin", "1-nativo-dolphin", (0, 0, 920, 300), 40); confere("o seletor da 0.7.2 voltou, sem sair da sessão", q < 3000 and chaves() == k0, x)
log("######## ligar e voltar direto, e depois à mão")
r = ui(f"echo | bash {H} ligar; echo saiu $?", 300)[1]; time.sleep(6); r2 = ui(f"bash {M} voltar; echo saiu $?", 300)[1]; confere("ligar e voltar de uma vez", "Pronto: a 0.7.3" in r and "Pronto. O PC voltou" in r2 and "ficou diferente" not in r2 and chaves() == k0, r2[-400:])
ui(f"echo | bash {H} ligar", 300); time.sleep(6); c = [y.strip() for y in vm("cat ~/SerraOS-073/COMO-VOLTAR.txt", mostra=False)[1].splitlines() if y.startswith("  ") and "teste.sh" not in y]; log(c)
r = "\n".join(ui(y.replace("pacman -U", "pacman -U --noconfirm"), 200)[1] for y in c); time.sleep(18); fixar(); dolphins("2-nativo-dolphin"); q, x = igual("0-nativo-dolphin", "2-nativo-dolphin", (0, 0, 920, 300), 40); confere("a volta à mão, pelos três comandos escritos", len(c) == 3 and q < 3000 and "0.7.2-1" in pacote() and chaves() == k0, f"{c} {x} {r[-300:]}")
novo_login(); guardar("volta"); d = compara("antes", "volta"); longe(); foto("9-dock", 0.4); recortar("9-dock", (980, 1350, 1580, 1440)); confere("depois de entrar de novo: tudo como no começo", d == "" and no_topo() == t0 and igual("0-dock", "9-dock", (0, 0, 600, 90))[0] == 0, d)
import glob
for f in glob.glob("previa/r07-7-*.png"):
    if any(k in f for k in ("agora", "qual", "tab-", "cena")): os.remove(f)
fim()
