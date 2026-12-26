#!/usr/bin/env python3
"""Calendário · rodada 2: o calendário integrado ao Pure Glass (0.7.2, só do ensaio) sobre a 0.7.1, na VM.
Saída pendente SIMULADA: um processo de teste ocupa o nome org.kde.Shutdown e publica um aviso com a mesma
marca do KWin. Nenhuma saída é pedida ao sistema."""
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



def fase(): d = [x for x in diario() if "saída · fase" in x]; return d[-1].split("fase ")[1].split(" ")[0] if d else ""
def central(nome): abrir_painel(); parado_painel(); foto(nome, 0.4); recortar(nome, (2120, 0, 2560, 480)); fechar_painel(); parado()
def com_volume(quando):
    """às vezes o Plasma da VM entra antes da saída de som virtual e a Central fica sem Volume (também na 0.6)"""
    for i in range(4):
        parado(); foto("v0"); abrir_painel(); parado_painel(); foto("v1", 0.4); fechar_painel()
        if dif(abrir_img("v0"), abrir_img("v1"), (X + 60, Y + 300, X + 300, Y + 325)) > 300: return log(quando, "com o volume na Central", i)
        som(); ui(PLASMA, mostra=False); time.sleep(18); fixar()
    log(quando, "SEM volume na Central")
def abre_alvo(): abrir("bash -c 'exec $(command -v qml6 || echo /usr/lib/qt6/bin/qml) /home/teste/alvo.qml'"); time.sleep(7); janela("Alvo", f"w.frameGeometry = {G('300, 560, 1160, 700')}; workspace.activeWindow = w;")
def simular():
    vm("cat > ~/saida-simulada.sh <<'S'\ndbus-test-tool echo --session --name=org.kde.Shutdown & p=$!\nsleep 2\nnotify-send --wait -t 0 -a KWin -h string:x-kde-eventId:cancellogout 'Saida simulada' 'So do ensaio'\nkill $p\nS", mostra=False)
    n = len(diario()); vm("systemd-run --user --collect -q --unit=saida-simulada bash /home/teste/saida-simulada.sh"); time.sleep(5); return n
def fim_simulada(): vm("systemctl --user stop saida-simulada; pkill -x notify-send; pkill -x dbus-test-tool; true", mostra=False); time.sleep(2)
def novos(n, t): return sum(t in x for x in diario()[n:])


RC, RK = (1090, 44, 1470, 440), (2150, 44, 2560, 400)      # regiões do calendário e da Central
def rajada(x, y, nome, n=14):
    """um clique e uma sequência de quadros da saída de vídeo, o mais depressa que o QEMU entrega"""
    mover(x, y); time.sleep(0.4); t0 = time.time(); q = []
    for d in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}})
    for k in range(n):
        f = f"/tmp/{nome}-{k}.ppm"; qmp({"execute": "screendump", "arguments": {"filename": f}}); q.append((round(time.time() - t0, 2), f))
    time.sleep(0.6); return [(t, Image.open(f).convert("RGB")) for t, f in q]
def dif(a, b, r): h = ImageChops.difference(a.crop(r), b.crop(r)).convert("L").histogram(); return sum(h[13:])


def alvo(): return vm("journalctl --user -b --no-pager -o cat | grep -o 'ALVO .*' | tail -n 4", mostra=False)[1].splitlines()

# ================================================================ base 0.7.1
preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.calendario.debug=true\\n' > ~/.config/QtProject/qtlogging.ini")
vm("cat > ~/alvo.qml <<'Q'\nimport QtQuick\nWindow { id: j; title: 'Alvo'; width: 1160; height: 700; visible: true; color: '#20303c'\n property int n: 0\n TextInput { id: t; focus: true; color: 'white'; font.pixelSize: 40; x: 40; y: 120; onTextChanged: console.log('ALVO texto ' + text) }\n MouseArea { anchors.fill: parent; onClicked: { j.n++; console.log('ALVO clique ' + j.n) } } }\nQ", mostra=False)
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); novo_login(); log("desfoque:", desfoque()); com_volume("0.7.1")
guardar("antes"); t0 = no_topo(); parado(); foto("0-topo", 0.5)
for t in ("claro", "escuro"):
    tema(t)
    for n in ("off", "medium"): nivel(n); parado(); central(f"0-central-{t}-{n}")
energia(); parado_painel(); F("0-energia", (2120, 0, 2560, 480)); fechar_painel(); parado()
clicar(*RELOGIO); time.sleep(1.5); longe(); F("0-popup", (960, 0, 1600, 560)); teclas("esc"); time.sleep(0.8); custo("0.7.1, fechado")

log("######## 1. pacote integrado")
r = vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep pure-glass | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 5; pacman -Q | grep serraos-; pacman -Qkq serraos-pure-glass", 300)[1]
confere("0.7.2 no lugar da 0.7.1", "pure-glass 0.7.2" in r, r)
if "pure-glass 0.7.2" not in r: fim(); sys.exit(1)
novo_login(); log("desfoque:", desfoque()); com_volume("0.7.2"); guardar("com"); parado(); foto("1-topo", 0.5)
r = vm("ls ~/.local/share/plasma/plasmoids 2>&1; pacman -Qo /usr/share/plasma/plasmoids/org.serraos.topo.relogio/contents/ui/main.qml; ls /usr/lib/qt6/qml/org/serraos")[1]
confere("o relógio em uso é o do pacote, sem cópia na pasta do usuário", "org.serraos.topo.relogio\n" not in r.split("/usr/share")[0] and "owned by serraos-pure-glass 0.7.2" in r, r)
d = compara("antes", "com"); confere("nenhuma configuração mudou; mesmos miniaplicativos", d == "" and no_topo() == t0, d)
confere("topo igual, com a hora no mesmo lugar", igual("0-topo", "1-topo", TOPO)[0] == 0, igual("0-topo", "1-topo", TOPO)[1])

for i in (1, 2, 3): ui(PLASMA, mostra=False); time.sleep(18); fixar(); parado(); foto(f"1-topo-{i}", 0.5); confere(f"a hora no mesmo pixel ao reiniciar o Plasma ({i})", igual("0-topo", f"1-topo-{i}", (1160, 0, 1400, 40))[0] == 0, igual("0-topo", f"1-topo-{i}", (1160, 0, 1400, 40))[1])
com_volume("0.7.2")

log("######## 2. posição, pela geometria")
def centros(rotulo, escala=1.0, e=1.0):
    """meio do realce da hora (diferença ao apontar, na foto) e do cartão (geometria que o KWin informa)"""
    parado(); foto("p0", 0.5); mover(1280, round(20 * escala)); time.sleep(0.6); foto("p1"); z = (1160, 0, 1400, round(40 * escala))
    b = ImageChops.difference(abrir_img("p0").crop(z), abrir_img("p1").crop(z)).convert("L").point(lambda v: 255 * (v > 6)).getbbox(); confere(f"{rotulo}: a hora responde ao apontar", bool(b)); b = b or (80, 0, 160, 0); hora = (z[0] + (b[0] + b[2]) / 2) / escala
    clicar(1280, round(20 * escala)); time.sleep(1.5); foto("p2"); confere(f"{rotulo}: aberto, sem realce na hora, mesmo com o ponteiro nela", igual("p0", "p2", (z[0], 0, z[2], z[3] - 8), 6)[0] == 0, igual("p0", "p2", (z[0], 0, z[2], z[3] - 8), 6)[1]); g = [x.split("| ")[1] for x in camada().splitlines() if x.startswith("CAMADA") and float(x.split(",")[-1]) > 200]; log(g); g = g[-1]
    x, y, w, h = map(float, g.split(",")); cartao = x + 40 + (w - 80) / 2; fecha(); parado()
    confere(f"{rotulo}: cartão centralizado na hora, a 44 px do alto", abs(cartao - hora) <= 1 and y + 20 == 44 and round(w - 80) == round(352 * e), f"hora {hora} · cartão {cartao} · alto {y + 20} · largura {w - 80}")
def par(n):
    parado(); abre(); longe(); F(n + "-cal"); fecha(); parado(); central(n + "-cen")
par("2-e100"); tema("claro"); centros("100%")
mover(*RELOGIO); time.sleep(0.4); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}}); time.sleep(0.4); foto("p3"); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}}); time.sleep(1)
longe(); mover(*RELOGIO); time.sleep(0.5); foto("p4"); a, b = igual("p0", "p3", (1160, 0, 1400, 32), 6)[0], igual("p0", "p4", (1160, 0, 1400, 32), 6)[0]; confere("e responde ao apertar, e ao sair e voltar", a > 100 and b > 100 and cal_aberto(), f"{a} {b}"); recortar("p1", CENTRO); fecha(); parado()
ui("o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale.1.25"); time.sleep(8); centros("escala da tela 125%", 1.25); clicar(int(2010 * 1.25), 25); time.sleep(1.2); log("Central a 125%:", ultima()); foto("2-central-125", 0.3); teclas("esc", "esc"); time.sleep(0.8)
ui("o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale.1"); tema("escuro"); time.sleep(3); parado(); foto("2-voltou", 0.5); log("de volta a 100%:", igual("1-topo", "2-voltou", CENTRO)[1])
par("2-volta"); a, b = igual("2-e100-cal", "2-volta-cal", (0, 40, 440, 480), 20), igual("2-e100-cen", "2-volta-cen", (0, 40, 440, 480), 20); confere("depois de mudar a escala e voltar, os dois painéis continuam nítidos", a[0] == 0 and b[0] == 0, f"{a} {b}")

log("######## 3. troca de painéis, foco e clique externo")
for t in ("claro", "escuro"):
    tema(t)
    for n in ("off", "medium"):
        nivel(n); parado(); central(f"3-central-{t}-{n}"); abre(); longe(); F(f"3-{t}-{n}"); fecha(); parado()
        q, x = igual(f"0-central-{t}-{n}", f"3-central-{t}-{n}", (0, 40, 440, 480)); confere(f"Central igual à da 0.7.1 · {t} · {n}", q == 0, x)
energia(); parado_painel(); F("3-energia", (2120, 0, 2560, 480)); fechar_painel(); parado(); confere("Energia igual à da 0.7.1", igual("0-energia", "3-energia", (0, 40, 440, 480))[0] == 0, igual("0-energia", "3-energia", (0, 40, 440, 480))[1])
def inteira(n): foto(n, 0.6); return abrir_img(n)
livre = inteira("f-livre"); clicar(*RELOGIO); time.sleep(1.2); cal_ = inteira("f-cal"); clicar(*BOTAO); time.sleep(1.2); cen_ = inteira("f-central")
def julga(rotulo, quadros, novo, r_novo, velho, r_velho):
    ok, linhas = True, []
    for t, q in quadros:
        a = min((dif(q, livre, r_novo), "fechado"), (dif(q, novo, r_novo), "aberto")); b = min((dif(q, livre, r_velho), "fechado"), (dif(q, velho, r_velho), "outro aberto"))
        ok &= not (a[1] == "aberto" and b[1] == "outro aberto"); linhas.append(f"{t}s novo {a} velho {b}")
        if a[1] == "aberto" and a[0] > 400 or b[0] > 400: ok = False
    ok &= "novo (0, 'aberto')" in linhas[-1] or min(dif(quadros[-1][1], novo, r_novo), 9999) < 400
    confere(rotulo, ok, "\n" + "\n".join(linhas)); return ok
# a Central fica em Energia e o calendário nos anos de outra época antes de cada troca: nada disso pode aparecer
for v in (1, 2):
    clicar(*ENERGIA); time.sleep(0.8); mover(*RELOGIO); time.sleep(0.4); energia_ = inteira("f-energia"); q = rajada(*RELOGIO, f"a{v}"); s = diz()
    if not julga(f"Central → calendário, um clique ({v})", q, cal_, RC, energia_, RK): [im.crop((1000, 0, 2560, 480)).save(f"previa/r07-7-t-a{v}-{i}.png") for i, (_, im) in enumerate(q)]
    confere(f"o calendário reabre em hoje ({v})", cal_aberto() and not aberta() and "Hoje ·" in s, f"{s} · {ultima()}")
    clicar(CX + 80, CY + 31); time.sleep(0.3); clicar(CX + 40, CY + 31); time.sleep(0.3); clicar(CX + 316, CY + 31); time.sleep(0.5); mover(*BOTAO); time.sleep(0.4); anos_ = inteira("f-anos"); q = rajada(*BOTAO, f"b{v}")
    if not julga(f"calendário → Central, um clique ({v})", q, cen_, RK, anos_, RC): [im.crop((1000, 0, 2560, 480)).save(f"previa/r07-7-t-b{v}-{i}.png") for i, (_, im) in enumerate(q)]
    confere(f"e só a Central fica aberta ({v})", aberta() and not cal_aberto(), f"{estado_cal()} · {ultima()}")
fechar_painel(); parado()
abre(); clicar(CX + 80, CY + 31); time.sleep(0.3); clicar(CX + 40, CY + 31); ve("nos anos", "Escolha o ano"); teclas("esc"); ve("Esc: meses", "Escolha o mês"); teclas("esc"); time.sleep(0.5); s = diz(); confere("Esc: dias", "Escolha" not in s and cal_aberto(), s); teclas("esc"); time.sleep(0.8); confere("Esc: fecha", estado_cal() == "fechada · Esc", estado_cal())
abre_alvo(); abre(); s = ativa("aberto"); clicar(400, 900); time.sleep(1); digitar("ab"); time.sleep(0.6); a = alvo(); confere("clique externo chega uma vez, e o teclado depois dele", not cal_aberto() and a.count("ALVO clique 1") == 1 and not any("clique 2" in x for x in a) and "ALVO texto ab" in a, a)
abre(); teclas("esc"); time.sleep(0.8); digitar("c"); time.sleep(0.5); confere("Esc devolve o teclado à janela", "ALVO texto abc" in alvo(), alvo())
# aberto pelo teclado, a partir do topo
def ate_a_hora():
    foto("tab-base"); teclas("meta_l+alt+p"); time.sleep(0.8)
    for i in range(30):
        teclas("tab", pausa=0.25); foto("tab-agora")
        if igual("tab-base", "tab-agora", (1245, 4, 1315, 36), 30)[0] > 20: return True
parado(); k = ate_a_hora(); F("3-foco-na-hora", CENTRO); teclas("spc"); time.sleep(1.2); k2 = cal_aberto(); F("3-pelo-teclado"); teclas("esc"); time.sleep(1); s1 = ativa("depois do Esc"); foto("3-depois-do-esc"); anel = igual("tab-base", "3-depois-do-esc", (1245, 4, 1315, 36), 30)[0] > 20; recortar("3-depois-do-esc", CENTRO)
digitar("d"); time.sleep(0.6); confere("pelo teclado: abre, Esc fecha, e o foco volta à hora ou à janela", k and k2 and not cal_aberto() and (anel or any("d" in x.split("texto ")[-1] for x in alvo())), f"anel na hora: {anel} · {s1} · {alvo()[-1:]}")
teclas("esc"); parado(); clicar(400, 900); time.sleep(0.5)

log("######## 4. saída pendente simulada")
nao_perturbe() if not np() else None; confere("Não perturbe ligado", np()); janela("Alvo", "workspace.activeWindow = w;")
n = simular(); s = ativa("aviso"); digitar("e"); time.sleep(0.5); confere("o aviso aparece uma vez, sem tirar o foco", fase() == "pendente" and aberta() and "sem foco" in ultima() and novos(n, "apresentado") == 1 and "Alvo" in s and any(x.endswith("e") for x in alvo()), f"{fase()} · {ultima()} · {s} · {alvo()[-1:]}")
parado(); foto("4-aviso", 0.4); recortar("4-aviso", (1000, 0, 2560, 480))
clicar(*RELOGIO); time.sleep(1.2); longe(); confere("clicar na hora: abre o calendário e recolhe o aviso; o pedido continua", cal_aberto() and not aberta() and fase() == "pendente", f"{ultima()} · {fase()}"); foto("4-calendario-com-ponto", 0.4)
ponto = [abrir_img("4-calendario-com-ponto").getpixel((x, y)) for x in range(2495, 2530) for y in range(2, 20)]; confere("o ponto âmbar aparece no botão da Central", sum(1 for p in ponto if p[0] > 225 and 180 < p[1] < 235 and p[2] < 170) > 15, sum(1 for p in ponto if p[0] > 225 and 180 < p[1] < 235 and p[2] < 170)); recortar("4-calendario-com-ponto", (1000, 0, 2560, 480))
clicar(*BOTAO); time.sleep(1.2); parado_painel(); foto("4-central-de-volta", 0.4); recortar("4-central-de-volta", (1000, 0, 2560, 480)); confere("clicar na Central: volta ao aviso, com o calendário fechado", aberta() and not cal_aberto() and fase() == "pendente", f"{estado_cal()} · {fase()}")
clicar(*RELOGIO); time.sleep(1); clicar(*BOTAO); time.sleep(1); clicar(*CANCELAR); time.sleep(2.5); parado_painel(); foto("4-cancelada", 0.3); recortar("4-cancelada", (2120, 0, 2560, 480)); confere("depois de duas trocas, Cancelar saída funciona", fase() == "cancelada", f"{fase()} · {ordens()[-2:]}")
fechar_painel(); fim_simulada(); confere("e tudo volta ao normal", fase() in ("nenhuma", ""), fase())
# o aviso chega com o calendário em uso
parado(); clicar(400, 900); abre(); teclas("left"); time.sleep(0.4); d0 = diz(); n = simular(); teclas("left"); time.sleep(0.6); d1 = diz(); longe(); foto("4-os-dois", 0.4); recortar("4-os-dois", (1000, 0, 2560, 480))
confere("aviso com o calendário aberto: não cobre, não fecha e não tira o teclado", cal_aberto() and aberta() and novos(n, "apresentado") == 1 and d1 != d0, f"{d0} → {d1} · {ultima()}")
clicar(X + 187, Y + 34); time.sleep(1); confere("clicar no aviso fecha o calendário e mantém o aviso", not cal_aberto() and aberta(), f"{estado_cal()} · {ultima()}"); fim_simulada(); fechar_painel(); parado()
# tela cheia e bloqueio adiam
janela("Alvo", "w.fullScreen = true; workspace.activeWindow = w;"); time.sleep(2); n = simular(); a = novos(n, "apresentado"); foto("4-tela-cheia", 0.3); janela("Alvo", "w.fullScreen = false;"); time.sleep(2.5); b = novos(n, "apresentado"); confere("tela cheia adia o aviso, que aparece uma vez ao sair dela", (a, b) == (0, 1), f"{a} {b} · {ultima()}"); fim_simulada(); fechar_painel()
abre(); vm("loginctl lock-session $(loginctl list-sessions --no-legend | awk '/seat0/{print $1; exit}')", mostra=False); time.sleep(5); c = cal_aberto(); n = simular(); a = novos(n, "apresentado"); l = bloqueada(); teclas("shift"); time.sleep(2); digitar(SENHA); teclas("ret"); time.sleep(6); b = novos(n, "apresentado")
confere("bloqueio adia o aviso, que aparece uma vez na volta", l and not bloqueada() and (a, b) == (0, 1), f"bloqueada {l} · {a} {b} · calendário depois de bloquear: {'aberto' if c else 'fechado'}"); fim_simulada(); fechar_painel(); fecha()
if np(): nao_perturbe()
janela("Alvo", "w.closeWindow();"); vm("loginctl list-sessions --no-legend; pgrep -c plasmashell")

log("######## 5. texto a 150%, seis semanas")
tema("claro"); fonte("Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"); centros("texto a 150%", 1.0, 1.5); abre(); teclas("pgdn"); time.sleep(0.4); longe(); ve("janeiro de 2027", "Janeiro 2027"); F("5-150-seis", (960, 0, 1600, 640)); fecha(); tema("escuro"); fonte(""); ui("sed -i '/^font\\[/d' ~/.config/kdeglobals; " + PLASMA, mostra=False); time.sleep(18); fixar()

log("######## 6. hora, fuso, retomada e reserva")
sem_hora_teste(); abre(); d0 = diz(); vm("sudo timedatectl set-timezone Pacific/Kiritimati"); time.sleep(4); d1 = diz(); vm("sudo timedatectl set-timezone America/Sao_Paulo"); time.sleep(4); d2 = diz(); confere("fuso: a hora e o dia acompanham, ida e volta", "Hoje ·" in d1 and d1 != d0 and d2 == d0, f"{d0} → {d1} → {d2}"); fecha()
n = len(minutos()); vm("sudo systemd-run -q --collect bash -c 'sleep 2; systemctl suspend'", mostra=False); time.sleep(20); s0 = estado_qemu(); time.sleep(100); qmp({"execute": "system_wakeup"}); t = espera_vm(90); time.sleep(3)
m = minutos()[n:]; h = vm("date +%H:%M", mostra=False)[1]; confere("retomada: a hora se acerta", m and m[-1].startswith(h), f"{s0} · voltou em {t} s · {m} · agora {h}")
if bloqueada(): teclas("shift"); time.sleep(2); digitar(SENHA); teclas("ret"); time.sleep(5)
parado(); a = len(cal()); b = len(diario()); custo("0.7.2, fechado"); confere("fechados, só o minuto da hora", all("minuto" in x for x in cal()[a:]) and len(diario()) == b, cal()[a:] + diario()[b:])
erros("integrado")
M = "/usr/lib/qt6/qml/org/kde/plasma/clock"
vm(f"sudo mv {M} {M}.guardado"); ui(PLASMA, mostra=False); time.sleep(20); r = vm("journalctl --user -b --no-pager -o cat | grep -c 'sem o relógio do Plasma'", mostra=False)[1]; parado(); time.sleep(65); h = vm("date +%H:%M", mostra=False)[1]; m = minutos()[-1:]; foto("6-reserva", 0.3); recortar("6-reserva", CENTRO); abre(); s = diz(); fecha(); vm(f"sudo mv {M}.guardado {M}"); ui(PLASMA, mostra=False); time.sleep(18)
confere("sem o módulo do Plasma, a hora usa a reserva e o calendário abre", r != "0" and m and m[0].startswith(h) and "Hoje ·" in s, f"{r} · {m} · agora {h} · {s}"); fixar()

log("######## 7. volta à 0.7.1")
tema("escuro"); nivel("medium"); r = antigos("pure-glass"); confere("0.7.1 de volta", "pure-glass 0.7.1" in r, r); novo_login(); com_volume("volta"); parado(); foto("7-topo", 0.5); guardar("volta")
d = compara("antes", "volta"); confere("configuração e topo iguais ao começo", d == "" and no_topo() == t0 and igual("0-topo", "7-topo", TOPO)[0] == 0, d)
clicar(*RELOGIO); time.sleep(1.5); longe(); F("7-popup", (960, 0, 1600, 560)); q, x = igual("0-popup", "7-popup", (0, 40, 640, 560), 40); confere("o calendário do Plasma voltou", q < 400, x); teclas("esc"); time.sleep(0.6)
central("7-central"); confere("e a Central é a mesma", igual("0-central-escuro-medium", "7-central", (0, 40, 440, 480), 70)[0] == 0, igual("0-central-escuro-medium", "7-central", (0, 40, 440, 480), 70)[1])
r = vm("ls -d /usr/lib/qt6/qml/org/serraos/calendario /usr/lib/qt6/qml/org/serraos/painel /usr/share/plasma/plasmoids/org.serraos.topo.relogio/contents/ui/Minuto* 2>&1")[1]; confere("sem sobras da integração", r.count("No such file") == 3, r)
fim()
