#!/usr/bin/env python3
"""Rodada 3: ensaio do ajudante que vai para o PC, do jeito que Fernando vai usar. O pacote é o mesmo da rodada 2."""
import os
AQ0 = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ0, "base.py")).read(), os.path.join(AQ0, "base.py"), "exec"))
exec(compile(open(os.path.join(AQ0, "r2.py")).read(), "r2.py", "exec"))
H, M = "~/Downloads/SerraOS-bandeja/bandeja.sh", "~/SerraOS-bandeja/bandeja.sh"; Z = "XDG_SESSION_TYPE=wayland "
instalar_tudo(); tocadores(SERRA, MUSICA); cena_t("video", "serraA"); cena_t("quadrada", "serraB")
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-bandeja.zip && bsdtar -xf SerraOS-bandeja.zip; ls -lR ~/Downloads")
abre_(VO); m = medida(); y = m["y"] + m["h"] - 3; arrastar(m["x"] + 200, y, m["x"] + 200, y + 141); time.sleep(1); fecha_(); T0 = [x for x in gravado() if "[32]" in x]; log("tamanho arrastado:", T0); guardar("pc"); L = lambda: vm("pacman -Qq | grep prova-bandeja; ls ~/.local/share/plasma/desktoptheme 2>/dev/null", mostra=False)[1].strip()
log("######## recusas")
r = ui(f"{Z}bash {H} desligar")[1]; confere("desligar sem ter ligado: recusa", "Não achei o registro" in r, r)
r = ui("cp -r ~/Downloads/SerraOS-bandeja ~/torto; echo x >> ~/torto/*.zst; echo | " + Z + "bash ~/torto/bandeja.sh ligar; rm -rf ~/torto")[1]; confere("pacote diferente do ensaiado: recusa", "não confere" in r and L() == "", r)
r = ui("kwriteconfig6 --file plasmarc --group Theme --key name default; echo | " + Z + f"bash {H} ligar; kwriteconfig6 --file plasmarc --group Theme --key name --delete")[1]; confere("estilo escolhido pelo usuário: recusa e mantém", "escolhido por você (default)" in r and L() == "", r); vm("rm -f ~/.config/plasmarc", mostra=False)
def liga(): r = ui(f"echo | {Z}bash {H} ligar; echo saiu $?", 300)[1]; time.sleep(8); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5); longe(); return r
def desliga(q="desligar"): r = ui(f"{Z}bash {M} {q}; echo saiu $?", 300)[1]; time.sleep(8); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5); longe(); return r
log("######## ligar"); r = liga(); confere("ligar", "Ligada." in r and "prova: ligada" in r and "saiu 0" in r, r[-900:]); log(vm("cat ~/SerraOS-bandeja/COMO-VOLTAR.txt ~/SerraOS-bandeja/antes/estado.txt")[1])
r = ui(f"echo | {Z}bash {H} ligar")[1]; confere("ligar de novo: avisa e não muda nada", "já está neste PC" in r, r)
def usar():
    abre_(MI); m = medida(); confere("Mídia do SerraOS, na medida", "serraos-midia" in cmd("quem", MI) and lugar(m) == (44, 15, 448, 494), m); F("pc-midia", DIR); ordens_t(); toca("onde", "Próximo"); o = ordens_t(); confere("um comando, uma fonte", len(o) == 1, o); fecha_()
    abre_(BT); fecha_(); clicar(2471, 20); time.sleep(1.2); m = medida(); confere("grade pela seta depois do Bluetooth: 175 px", m["qual"] == "grade" and m["h"] == 175, m); fecha_()
    papel(f"{PAP}/branco.png"); C = {}
    for nv in ("off", "high", "medium"): nivel(nv); C[nv] = [cor_ao_abrir("krunner"), cor_ao_abrir("osd")]
    papel(MANTIQUEIRA); confere("Desativado sólido, Alto e Médio com vidro", all(solido(c, "escuro") for c in C["off"]) and not any(solido(c, "escuro") for c in C["high"] + C["medium"]), C)
usar(); vm("rm -f ~/a; cat ~/.config/serraos-pure-glassrc", mostra=True)
log("######## desligar"); r = desliga(); confere("desligar", "Pronto. A prova saiu" in r and "saiu 0" in r and "Atenção" not in r, r[-900:])
t = vm("cat ~/SerraOS-bandeja/estado.txt", mostra=False)[1]; log(t); d = [x for x in t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip().splitlines() if "Transparencia" not in x and "[Materiais]" not in x and "comando=" not in x]
confere("o arquivo: nada mudado, sem sobras nem quedas, sem nome nem cidade", d == [] and "Sobras da prova: nenhuma" in t and "durante a prova: 0" in t and "teste" not in t and "Paulo" not in t, d); confere("tamanho arrastado devolvido, estilo do tema", [x for x in gravado() if "[32]" in x] == T0 and estilo()[0] == "serraos-dock-escuro" and L() == "", f"{T0} {gravado()} {estilo()}")
abre_(VO); F("pc-volta-volume", ALTA); fecha_(); cena_t("video"); abre_(MI); confere("o painel nativo voltou", "serraos-midia" not in cmd("quem", MI)); fecha_()
log("######## de novo, com a volta pelos arquivos guardados"); r = liga(); confere("ligar pela segunda vez", "Ligada." in r, r[-500:]); nivel("off"); abre_(MI); fecha_(); r = desliga("restaurar"); r2 = desliga(); confere("restaurar e conferir", "devolvidos" in r and "Pronto. A prova saiu" in r2 and L() == "" and estilo()[0] == "serraos-dock-escuro" and [x for x in gravado() if "[32]" in x] == T0, f"{r[-500:]} {r2[-500:]} {gravado()}")
papel(f"{PAP}/branco.png"); c = cor_ao_abrir("krunner"); F("pc-volta-krunner"); confere("KRunner nativo depois de restaurar", not solido(c, "escuro"), c); nivel("medium"); novo_login(); som(); guardar("volta"); d = [x for x in compara("pc", "volta").splitlines() if "comando=" not in x and "Transparencia" not in x and "[Materiais]" not in x]; confere("sessão nova: configuração do começo", d == [], d)
fim()
