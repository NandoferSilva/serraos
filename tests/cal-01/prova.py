#!/usr/bin/env python3
"""Calendário · rodada 1: a prova sobre a base 0.7.1, na VM. Antes, o que o relógio atual faz; depois, a prova;
no fim, a volta. O relógio do sistema não é alterado: a mudança de dia vem de trocar o fuso."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r07-7"))
from base import *

RELOGIO, PAINEL = (1280, 20), (1060, 0, 1500, 480)
CX, CY = 1280 - 176, 44            # cartão a 100%
AREA = (CX, CY, CX + 352, CY + 336)


def cal(): return vm("journalctl --user -b --no-pager -o cat | grep 'serraos-calendario:'", mostra=False)[1].splitlines()
def estado_cal():
    d = [x for x in cal() if "aberta" in x or "fechada" in x]; return d[-1].split("serraos-calendario: ")[1] if d else ""
def cal_aberto(): return estado_cal() == "aberta"
def diz(): d = [x for x in cal() if "à mostra" in x]; return d[-1].split("à mostra · ")[1] if d else ""
def minutos(): return [x.split("minuto · ")[1] for x in cal() if "minuto ·" in x]
def abre(): 
    if not cal_aberto(): clicar(*RELOGIO); time.sleep(1.2)
def fecha():
    for _ in range(3):
        if not cal_aberto(): return
        teclas("esc"); time.sleep(0.6)
def ve(nome, parte): time.sleep(0.5); s = diz(); confere(nome, all(p in s for p in ([parte] if isinstance(parte, str) else parte)), s)
def F(nome, cx=PAINEL, e=0.5): foto(nome, e); recortar(nome, cx)
def longe(): mover(1280, 900); time.sleep(0.5)
def camada(): 
    script_kwin('for (const w of workspace.windowList()) { if (w.resourceClass.indexOf("plasmashell") >= 0 && !w.desktopWindow) print("CAMADA " + w.caption + " | " + [w.frameGeometry.x, w.frameGeometry.y, w.frameGeometry.width, w.frameGeometry.height].join(",")); }')
    return vm("journalctl --user -b --no-pager -o cat | grep CAMADA | tail -n 12", mostra=False)[1]
def desfoque(): return vm("busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur; journalctl --user -b --no-pager -o cat | grep 'serraos-topo: desfoque' | tail -n 1", mostra=False)[1]
def fonte(v): ui((f'kwriteconfig6 --file kdeglobals --group General --key font --notify "{v}"' if v else "kwriteconfig6 --file kdeglobals --group General --key font --notify --delete") + "; " + PLASMA, mostra=False); time.sleep(18); fixar()
def sem_hora_teste(): ui("kwriteconfig6 --file serraos-topo-livrerc --group Teste --key Hora --notify --delete", mostra=False); time.sleep(1)


preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.calendario.debug=true\\n' > ~/.config/QtProject/qtlogging.ini")
som(); papel(MANTIQUEIRA); fixar(); r = ui("serraos-pure-glass central ativar", 60)[1]; time.sleep(18)
novo_login(); vm("pacman -Q | grep serraos-; date; timedatectl | head -4; locale | head -4")
log("desfoque depois do login:", desfoque())

log("######## 1. como é hoje (0.7.1)")
vm(f"kreadconfig6 --file plasma-localerc --group Formats --key LANG; cat ~/.config/plasma-localerc; grep -c 'plugin=org.serraos.topo.relogio' {APP}; grep -iE 'enabledCalendarPlugins|digital-clock|alternate|holiday' {APP} || echo 'nenhuma agenda, feriado ou calendário alternativo configurado'; ls ~/.local/share/plasma/plasmoids 2>/dev/null; pacman -Q | grep -E 'kdepim|akonadi|kholidays|korganizer' || true")
parado(); foto("0-topo", 0.4); mover(*RELOGIO); time.sleep(2); F("0-dica"); clicar(*RELOGIO); time.sleep(1.5); longe(); F("0-popup", (960, 0, 1600, 560)); log(camada()); teclas("esc"); time.sleep(1); foto("0-fechado"); confere("hoje: Esc fecha o popup do Plasma", igual("0-topo", "0-fechado", (1000, 60, 1560, 480))[0] == 0)
clicar(*RELOGIO, botao="right"); time.sleep(1.5); F("0-menu", (1060, 0, 1700, 480)); teclas("esc"); time.sleep(0.6); parado()
sem_hora_teste(); foto("0-fuso-antes", 0.6); vm("timedatectl show -p Timezone; sudo timedatectl set-timezone Pacific/Kiritimati; date"); time.sleep(75); foto("0-fuso-depois"); recortar("0-fuso-antes", CENTRO); recortar("0-fuso-depois", CENTRO); vm("date"); vm("sudo timedatectl set-timezone America/Sao_Paulo"); time.sleep(3); fixar(); custo("hoje, parado")
guardar("antes"); t0 = no_topo()

log("######## 2. ativar a prova")
r = vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep calendario | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 5; pacman -Q | grep serraos-", 300)[1]; confere("prova instalada, sem mexer nos outros pacotes", "serraos-prova-calendario 0.1.0" in r and "pure-glass 0.7.1" in r, r)
confere("instalada e não ativada: nada muda", "desligada" in ui("serraos-prova-calendario estado")[1])
r = ui("serraos-prova-calendario ativar", 60)[1]; confere("ativar", "Prova ativa" in r, r)
if "Prova ativa" not in r: fim(); sys.exit(1)
time.sleep(18); fixar(); novo_login()
log("desfoque depois do login:", desfoque()); parado(); foto("1-topo", 0.5); guardar("com"); d = compara("antes", "com")
confere("nenhuma configuração mudou; mesmos miniaplicativos", d == "" and no_topo() == t0, d)
confere("a hora está no mesmo lugar e igual", igual("0-topo", "1-topo", CENTRO)[0] == 0, igual("0-topo", "1-topo", CENTRO)[1])

log("######## 3. abrir, fechar e foco")
mover(*RELOGIO); time.sleep(2); F("1-dica"); confere("a dica da data continua", igual("0-dica", "1-dica", (0, 0, 440, 120), 40)[0] < 60, igual("0-dica", "1-dica", (0, 0, 440, 120), 40)[1])
clicar(*RELOGIO); time.sleep(3); confere("um clique abre", cal_aberto(), estado_cal()); s = ativa("aberto"); F("1-aberto-mouse-em-cima"); confere("sem dica com o calendário aberto", "dicas: 0" in s, s)
c = camada(); log(c); g = [x for x in c.splitlines() if "Calend" in x]
confere("352 px, centralizado na hora, a 44 px do alto", g and g[-1].split("| ")[1].split(",")[:3] == [str(CX - 40), str(CY - 20), "432"], g[-1:] or c)
clicar(*RELOGIO); time.sleep(1); confere("outro clique fecha", estado_cal().startswith("fechada"), estado_cal()); time.sleep(1); confere("e não reabre", not cal_aberto())
vm("cat > ~/alvo.qml <<'Q'\nimport QtQuick\nWindow { id: j; title: 'Alvo'; width: 1160; height: 700; visible: true; color: '#20303c'\n property int n: 0\n TextInput { id: t; focus: true; color: 'white'; font.pixelSize: 40; x: 40; y: 120; onTextChanged: console.log('ALVO texto ' + text) }\n MouseArea { anchors.fill: parent; onClicked: { j.n++; console.log('ALVO clique ' + j.n) } } }\nQ", mostra=False)
def alvo(): return vm("journalctl --user -b --no-pager -o cat | grep -o 'ALVO .*' | tail -n 4", mostra=False)[1].splitlines()
abrir("bash -c 'exec $(command -v qml6 || echo /usr/lib/qt6/bin/qml) /home/teste/alvo.qml'"); time.sleep(8); janela("Alvo", f"w.frameGeometry = {G('700, 300, 1160, 700')}; workspace.activeWindow = w;"); a0 = ativa("antes")
abre(); a1 = ativa("aberto"); teclas("esc"); time.sleep(1); a2 = ativa("fechado com Esc"); confere("Esc fecha e o foco volta para a janela anterior", not cal_aberto() and "Alvo" in a0 and a2.split(" |")[0] == a0.split(" |")[0], f"{a0} → {a1} → {a2}")
digitar("abc"); time.sleep(0.6); confere("e o teclado também", "ALVO texto abc" in alvo(), alvo())
abre(); clicar(860, 700); time.sleep(1); confere("clique numa janela fecha", estado_cal().startswith("fechada"), estado_cal()); confere("e a janela recebe esse mesmo clique", "ALVO clique 1" in alvo(), alvo()); digitar("xyz"); time.sleep(0.6); confere("e o que se digita depois", "ALVO texto abcxyz" in alvo(), alvo())
janela("Alvo", "w.closeWindow();"); time.sleep(1)
abre(); clicar(400, 700); time.sleep(1); confere("clique na área de trabalho fecha", estado_cal().startswith("fechada"), estado_cal())
abre(); clicar(*BOTAO); time.sleep(1.2); confere("Central aberta por cima: o calendário fecha", aberta() and not cal_aberto(), f"{estado_cal()} · {ultima()}"); F("1-central", (1000, 0, 2560, 480))
clicar(*RELOGIO); time.sleep(1.2); confere("e o contrário também", cal_aberto() and not aberta(), f"{estado_cal()} · {ultima()}"); fecha()
clicar(*RELOGIO, botao="right"); time.sleep(1.5); F("1-menu", (1060, 0, 1700, 480)); teclas("esc"); time.sleep(0.6); parado()
# teclado: Super+Alt+P leva ao topo, Tab até o anel chegar à hora, Espaço
foto("tab-base"); teclas("meta_l+alt+p"); time.sleep(0.8); k = False
for i in range(30):
    teclas("tab", pausa=0.25); foto("tab-agora")
    if igual("tab-base", "tab-agora", (1245, 4, 1315, 36), 30)[0] > 20: F("1-foco-na-hora", CENTRO); teclas("spc"); time.sleep(1.2); k = cal_aberto(); break
F("1-pelo-teclado"); confere("pelo teclado: Tab até a hora e Espaço", k, f"Tab {i + 1} · {diz()}"); fecha()

log("######## 4. datas e teclado")
from datetime import datetime, timezone, timedelta
hoje = datetime.now(timezone(timedelta(hours=-3))); log("hoje:", hoje.date())
abre(); ve("abre em hoje, com o foco na data", ["Dezembro 2026" if hoje.month == 12 else str(hoje.year), "Hoje ·", "foco: "])
# caminha até 31 de janeiro de 2027 só com as teclas
for _ in range((2027 - hoje.year) * 12 + 1 - hoje.month): teclas("pgdn", pausa=0.2)
for _ in range(31 - hoje.day): teclas("right", pausa=0.15)
ve("31 de janeiro de 2027, seis semanas", ["Janeiro 2027", "31 de janeiro"]); longe(); F("2-seis-semanas")
teclas("pgdn"); ve("Page Down: 28 de fevereiro", ["Fevereiro 2027", "28 de fevereiro"]); teclas("pgdn"); ve("Page Down: 31 de março", ["Março 2027", "31 de março"])
teclas("home"); ve("Home: começo da semana", "domingo, 28 de março"); teclas("end"); ve("End: fim da semana", ["Abril 2027", "sábado, 3 de abril"])
teclas("up"); ve("seta para cima", "sábado, 27 de março"); teclas("left"); ve("seta para a esquerda", "sexta-feira, 26 de março"); teclas("down", "right"); ve("para baixo e para a direita", "sábado, 3 de abril")
teclas("shift+pgdn"); ve("Shift+Page Down: 2028", ["Abril 2028", "3 de abril"]); teclas("pgup", "pgup"); ve("fevereiro de 2028", "Fevereiro 2028")
for _ in range(26): teclas("right", pausa=0.12)
ve("ano bissexto: 29 de fevereiro de 2028", ["Fevereiro 2028", "terça-feira, 29 de fevereiro"]); longe(); F("2-bissexto"); teclas("right"); ve("e depois 1º de março", "quarta-feira, 1 de março")
clicar(CX + 240, CY + 31); time.sleep(0.4); ve("Hoje volta à data atual", "Hoje ·")
# mouse: título, ano, mês
clicar(CX + 80, CY + 31); ve("título abre os meses", "Escolha o mês"); clicar(CX + 40, CY + 31); ve("o ano abre os anos", "Escolha o ano"); clicar(CX + 316, CY + 31); ve("seta: 12 anos seguintes", "2028 – 2039")
clicar(CX + 68, CY + 88); ve("escolher ano volta aos meses", ["2028", "Escolha o mês"]); clicar(CX + 176, CY + 88); ve("escolher mês volta aos dias", "Fevereiro 2028")
clicar(CX + 316, CY + 31); ve("seta do cabeçalho", "Março 2028")
teclas("tab"); longe(); ve("Tab: título", "foco: Março 2028. Escolher mês"); teclas("tab", "tab", "tab"); ve("Tab: seta seguinte", "foco: Próximo mês")
teclas("ret"); time.sleep(0.3)
fecha(); abre(); teclas("tab"); F("2-foco-titulo"); teclas("ret"); ve("Enter no título abre os meses, com o foco no mês", ["Escolha o mês", "de " + str(hoje.year)]); teclas("up", "left"); F("2-foco-mes"); teclas("ret"); ve("setas e Enter escolhem o mês", "foco: ")
clicar(CX + 80, CY + 31); time.sleep(0.4); clicar(CX + 40, CY + 31); ve("nos anos", "Escolha o ano"); teclas("esc"); ve("Esc recua aos meses", "Escolha o mês"); teclas("esc"); time.sleep(0.5); s = diz(); confere("Esc recua aos dias", "Escolha" not in s and cal_aberto(), s); teclas("esc"); time.sleep(0.8); confere("Esc fecha nos dias", estado_cal() == "fechada · Esc", estado_cal())
abre(); ve("reabrir volta a hoje", "Hoje ·"); fecha()

log("######## 5. aparência, com o vidro conferido")
SEL = (CX + 18 + int(3.5 * 45.14), CY + 61 + 29 + 37 + 17)        # quarta-feira da segunda semana
vm("cat > ~/faixas.qml <<'Q'\nimport QtQuick\nWindow { title: 'Faixas'; width: 1400; height: 700; visible: true; color: '#ffffff'\n Row { Repeater { model: 24; Rectangle { required property int index; width: 60; height: 700; color: index % 2 ? '#101010' : '#f4f4f4' } } } }\nQ", mostra=False)
FX = (CX + 24, CY + 4, CX + 328, CY + 13)
def espalha(n): a, b = abrir_img(n).crop(FX).convert("L").getextrema(); return b - a
for t in ("escuro", "claro"):
    tema(t); nivel("medium"); parado(); abre(); longe(); F(f"3-{t}-hoje"); clicar(*SEL); longe(); ve(f"{t}: escolher outro dia", "quarta-feira"); F(f"3-{t}-outro")
    clicar(CX + 80, CY + 31); longe(); F(f"3-{t}-meses"); clicar(CX + 40, CY + 31); longe(); F(f"3-{t}-anos"); fecha(); fecha()
    nivel("off"); abre(); longe(); F(f"3-{t}-solido"); fecha(); nivel("medium")
    abrir("bash -c 'exec $(command -v qml6 || echo /usr/lib/qt6/bin/qml) /home/teste/faixas.qml'"); time.sleep(6); janela("Faixas", f"w.frameGeometry = {G('700, 60, 1400, 700')};"); parado(); e = {}
    for n in ("off", "low", "medium", "high"): nivel(n); time.sleep(1); abre(); longe(); foto(f"3v-{t}-{n}", 0.4); e[n] = espalha(f"3v-{t}-{n}"); fecha()
    nivel("medium"); ui(DESF.format("unloadEffect"), mostra=False); time.sleep(3); abre(); longe(); foto(f"3v-{t}-sem", 0.4); e["sem efeito"] = espalha(f"3v-{t}-sem"); fecha()
    ui(DESF.format("loadEffect"), mostra=False); time.sleep(3); abre(); longe(); foto(f"3v-{t}-volta", 0.4); e["de volta"] = espalha(f"3v-{t}-volta"); fecha(); janela("Faixas", "w.closeWindow();"); time.sleep(1)
    confere(f"{t}: vidro em cada nível, sólido sem ele, e volta", e["off"] <= 2 and e["sem efeito"] <= 2 and 2 < e["low"] <= e["medium"] <= e["high"] > e["low"] and abs(e["de volta"] - e["medium"]) <= 1, e)
    for n in ("off", "low", "medium", "high", "sem", "volta"): recortar(f"3v-{t}-{n}", PAINEL)
tema("escuro"); parado()

log("######## 6. texto a 150% e outra região")
fonte("Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"); parado(); abre(); longe(); F("4-150-hoje", (960, 0, 1600, 640)); log(camada()); teclas("pgdn"); time.sleep(0.4); F("4-150-seis", (960, 0, 1600, 640)); fecha(); fonte(""); ui("sed -i '/^font\\[/d' ~/.config/kdeglobals; " + PLASMA, mostra=False); time.sleep(18); fixar()
ui("systemctl --user set-environment LC_TIME=de_DE.UTF-8; " + PLASMA, mostra=False); time.sleep(18); abre(); longe(); F("4-alemao"); s = diz(); teclas("home"); time.sleep(0.5); log(s, "→", diz()); fecha(); ui("systemctl --user unset-environment LC_TIME; " + PLASMA, mostra=False); time.sleep(18); fixar()

log("######## 7. virada do dia pelo fuso, retomada e custo fechado")
sem_hora_teste(); abre(); d0 = diz(); vm("sudo timedatectl set-timezone Pacific/Kiritimati; date"); time.sleep(4); d1 = diz(); F("5-fuso"); hj = vm("LC_ALL=C date +%-d", mostra=False)[1]
confere("mudou o fuso, mudou o dia: a hora e a seleção de hoje acompanham", "Hoje ·" in d1 and f", {hj} de" in d1 and d1 != d0, f"{d0} → {d1} · {minutos()[-1:]} · {vm('date', mostra=False)[1]}")
teclas("left", "left", "left"); time.sleep(0.6); d2 = diz(); vm("sudo timedatectl set-timezone America/Sao_Paulo"); time.sleep(4); d3 = diz(); confere("outra data escolhida de propósito fica", d2.split(" · foco")[0] == d3.split(" · foco")[0] and "Hoje" not in d3, f"{d2} → {d3}"); fecha()
n = len(minutos()); vm("sudo systemd-run -q --collect bash -c 'sleep 2; systemctl suspend'", mostra=False); time.sleep(20); s0 = estado_qemu(); time.sleep(110); qmp({"execute": "system_wakeup"}); t = espera_vm(90); time.sleep(3)
m = minutos()[n:]; h = vm("date +%H:%M", mostra=False)[1]; confere("ao voltar da suspensão a hora se acerta sem esperar o minuto", m and m[-1].startswith(h), f"{s0} · voltou em {t} s · {m} · agora {h}"); foto("5-retomada")
if bloqueada(): teclas("shift"); time.sleep(2); digitar(SENHA); teclas("ret"); time.sleep(5)
fixar(); parado(); a = len(cal()); custo("com a prova, fechado"); confere("fechado, só o minuto do relógio", all("minuto" in x for x in cal()[a:]), cal()[a:])
erros("prova")

log("######## 8. volta")
r = ui("serraos-prova-calendario desativar", 60)[1]; confere("desativar", "Prova desativada" in r, r); time.sleep(18); fixar(); novo_login(); parado(); foto("6-topo", 0.5); guardar("volta")
d = compara("antes", "volta"); confere("configuração e topo iguais ao começo", d == "" and no_topo() == t0 and igual("0-topo", "6-topo", CENTRO)[0] == 0, d)
n = len(cal()); clicar(*RELOGIO); time.sleep(1.5); longe(); F("6-popup", (960, 0, 1600, 560)); q, x = igual("0-popup", "6-popup", (0, 40, 640, 560), 40); confere("o calendário do Plasma voltou", q < 400 and len(cal()) == n, x); teclas("esc")
r = vm("sudo pacman -R --noconfirm serraos-prova-calendario 2>&1 | tail -n 3; ls -d ~/.local/share/plasma/plasmoids/org.serraos.topo.relogio /usr/lib/qt6/qml/org/serraos/calendario 2>&1; pacman -Q | grep serraos-")[1]; confere("removida sem deixar nada", r.count("No such file") == 2 or r.count("não encontrado") == 2, r)
fim()
