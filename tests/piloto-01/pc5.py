#!/usr/bin/env python3
"""Rodada 5: ensaio do ajudante que leva a cor e a bandeja juntas ao PC, do jeito que Fernando vai usar. Os pacotes são os mesmos
da bateria completa da rodada 4. O que se prova aqui é só o que faltava: a entrada e a volta do par, a normal e a de emergência."""
import os
AQ0 = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ0, "base.py")).read(), os.path.join(AQ0, "base.py"), "exec"))
for a_ in ("r2.py", "r4.py"): exec(compile(open(os.path.join(AQ0, a_)).read(), a_, "exec"))
H, M = "~/Downloads/SerraOS-prova-cor/prova.sh", "~/SerraOS-prova-cor/prova.sh"; Z = "XDG_SESSION_TYPE=wayland "
AZUL = lambda p: p[2] > p[0] + 20
instalar_tudo(); tocadores(SERRA, MUSICA); cena_t("video", "serraA"); cena_t("quadrada", "serraB")
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-prova-cor.zip && bsdtar -xf SerraOS-prova-cor.zip; ls -lR ~/Downloads; echo 'serraos.painel.debug=true' >> ~/.config/QtProject/qtlogging.ini")
ui("kwriteconfig6 --file kdeglobals --group General --key accentColorFromWallpaper --notify true", mostra=False); tema("claro"); papel(f"{PAP}/listras.png"); papel(MANTIQUEIRA); time.sleep(4)
abre_(VO); m = medida(); y = m["y"] + m["h"] - 3; arrastar(m["x"] + 200, y, m["x"] + 200, y + 141); time.sleep(1); fecha_(); T0 = [x for x in gravado() if "[32]" in x]; log("tamanho arrastado:", T0)
def V(): return vm("pacman -Q serraos-pure-glass serraos-prova-bandeja 2>/dev/null; ls ~/.local/share/plasma/desktoptheme 2>/dev/null", mostra=False)[1].split()
def disco(nome): abre_central(); F(nome, DIR); p = abrir_img(nome).getpixel((CX + 30 - 1980, CY + 95)); fecha_central(); return p
BASE = ["serraos-pure-glass", "0.7.5-1"]; confere("começo: 0.7.5-1 e Central azul", V() == BASE and AZUL(disco("pc5-antes-central")), V()); guardar("pc"); S0 = vm("pacman -Qlq serraos-pure-glass | while read -r f; do [ -f \"$f\" ] && sha256sum \"$f\"; done | sha256sum; pacman -Qe serraos-pure-glass", mostra=False)[1]
log("######## recusas")
r = ui(f"{Z}bash {H} desligar")[1]; confere("desligar sem ter ligado: recusa", "Não achei o registro" in r, r)
r = ui("cp -r ~/Downloads/SerraOS-prova-cor ~/torto; echo x >> $(ls ~/torto/*0.7.5.1*.zst); echo | " + Z + "bash ~/torto/prova.sh ligar; rm -rf ~/torto")[1]; confere("pacote diferente do ensaiado: recusa", "não conferem" in r and V() == BASE, r)
r = ui("cp -r ~/Downloads/SerraOS-prova-cor ~/torto; rm ~/torto/*0.7.5-1*; echo | " + Z + "bash ~/torto/prova.sh ligar; rm -rf ~/torto")[1]; confere("sem o pacote da volta: recusa", "Faltam pacotes" in r and V() == BASE, r)
def assenta(): time.sleep(8); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5); longe()
def liga(): r = ui(f"echo | {Z}bash {H} ligar; echo saiu $?", 400)[1]; assenta(); return r
def desliga(q="desligar"): r = ui(f"echo | {Z}bash {M} {q}; echo saiu $?", 400)[1]; assenta(); return r
def limpo(rot, r):
    t = vm("cat ~/SerraOS-prova-cor/estado.txt", mostra=False)[1]; log(t); d = [x for x in t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip().splitlines() if "Transparencia" not in x and "[Materiais]" not in x and "comando=" not in x]
    confere(f"{rot}: Pronto, 0.7.5-1 arquivo por arquivo, sem sobras nem quedas", "Pronto. A prova saiu" in r and "saiu 0" in r and "Atenção" not in r and V() == BASE and "de volta: sim" in t and "Sobras da prova: nenhuma" in t and "durante a prova: 0" in t, r[-900:])
    confere(f"{rot}: configuração do começo, sem nome nem cidade no arquivo", d == [] and "teste" not in t and "Paulo" not in t, d); confere(f"{rot}: tamanho da bandeja e estilo do tema", [x for x in gravado() if "[32]" in x] == T0 and estilo()[0] == "serraos-dock-claro", f"{T0} {gravado()} {estilo()}"); return t
log("######## ligar"); r = liga(); confere("ligar", "Ligada." in r and "prova: ligada" in r and "saiu 0" in r and "0.7.5.1-1" in V(), r[-1500:]); log(vm("cat ~/SerraOS-prova-cor/COMO-VOLTAR.txt ~/SerraOS-prova-cor/antes/estado.txt")[1])
r = ui(f"echo | {Z}bash {H} ligar")[1]; confere("ligar de novo: avisa e não muda nada", "já está neste PC" in r, r)
def usar():
    p = disco("pc5-central"); a = recebido(); confere("Central na cor do papel de parede, a mesma do Plasma", not AZUL(p) and a[0] == cmd("paleta").split()[1], f"{p} {a}")
    cena_t("video", pos=750); abre_(MI); m = medida(); confere("Mídia do SerraOS, na medida", "serraos-midia" in cmd("quem", MI) and lugar(m) == (44, 15, 448, 494), m); F("pc5-midia", DIR); ordens_t(); toca("onde", "Próximo"); o = ordens_t(); confere("um comando, uma fonte", len(o) == 1, o); fecha_()
    clicar(1280, 20); time.sleep(1.2); F("pc5-calendario", (1060, 0, 1500, 460)); teclas("esc")
    # a tela que Fernando vai usar, para as instruções terem os nomes certos
    vm("systemd-run --user --collect -q --unit=ajustes systemsettings kcm_colors", mostra=False); time.sleep(9); F("pc5-configuracoes", (0, 0, 2560, 1440)); vm("systemctl --user stop ajustes; pkill systemsettings; true", mostra=False); time.sleep(1)
parte("uso", usar)
log("######## desligar com escolhas trocadas e devolvidas"); acento(CORES4["vermelho"]); nivel("high"); p = disco("pc5-central-vermelha"); confere("cor trocada", p[0] > p[1] + 60, p)
ui("kwriteconfig6 --file kdeglobals --group General --key accentColorFromWallpaper --notify true", mostra=False); nivel("medium"); papel(f"{PAP}/listras.png"); papel(MANTIQUEIRA); time.sleep(4)
r = desliga(); confere("sem diferença, não pergunta nada", "diferente do começo:" not in r, r[-700:]); t = limpo("volta normal", r); confere("escolhas iguais", "iguais às do começo" in t, t[-900:]); confere("a Central volta ao azul da 0.7.5", AZUL(disco("pc5-volta-central"))); cena_t("video"); abre_(MI); confere("o painel nativo voltou", "serraos-midia" not in cmd("quem", MI)); F("pc5-volta-midia", DIR); fecha_()
S1 = vm("pacman -Qlq serraos-pure-glass | while read -r f; do [ -f \"$f\" ] && sha256sum \"$f\"; done | sha256sum; pacman -Qe serraos-pure-glass", mostra=False)[1]; confere("arquivos do pacote e motivo da instalação iguais", S0 == S1, (S0, S1))
log("######## só a cor instalada (ligação interrompida) e cor trocada"); r = liga(); confere("ligar pela segunda vez", "Ligada." in r, r[-500:]); prova_b("voltar"); vm("sudo pacman -R --noconfirm serraos-prova-bandeja | tail -n 1"); acento(CORES4["vermelho"])
r = desliga(); confere("avisa o que ficou diferente e segue", "diferente do começo:" in r and "era:" in r and "do papel de parede" in r, r[:900]); limpo("só com a cor", r)
ui("kwriteconfig6 --file kdeglobals --group General --key accentColorFromWallpaper --notify true", mostra=False); papel(f"{PAP}/listras.png"); papel(MANTIQUEIRA); time.sleep(4)
log("######## volta de emergência"); r = liga(); confere("ligar pela terceira vez", "Ligada." in r, r[-500:]); nivel("off"); abre_(MI); fecha_(); r = desliga("restaurar"); confere("restaurar", "devolvidos" in r and V() == BASE, r[-700:]); nivel("medium"); r2 = desliga(); limpo("emergência", r2)
novo_login(); som(); guardar("volta"); d = [x for x in compara("pc", "volta").splitlines() if "comando=" not in x and "Transparencia" not in x and "[Materiais]" not in x and "accentColor" not in x]; confere("sessão nova: configuração do começo", d == [], d); confere("sessão nova: Central azul", AZUL(disco("pc5-sessao-central"))); erros("rodada 5")
fim()
