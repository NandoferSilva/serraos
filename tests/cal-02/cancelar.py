#!/usr/bin/env python3
"""Calendário · rodada 2, complemento: cancelar a saída (simulada) depois de trocar de painel. O calendário integrado ao Pure Glass (0.7.2, só do ensaio) sobre a 0.7.1, na VM.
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

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.calendario.debug=true\\n' > ~/.config/QtProject/qtlogging.ini")
vm("cat > ~/alvo.qml <<'Q'\nimport QtQuick\nWindow { id: j; title: 'Alvo'; width: 1160; height: 700; visible: true; color: '#20303c'\n property int n: 0\n TextInput { id: t; focus: true; color: 'white'; font.pixelSize: 40; x: 40; y: 120; onTextChanged: console.log('ALVO texto ' + text) }\n MouseArea { anchors.fill: parent; onClicked: { j.n++; console.log('ALVO clique ' + j.n) } } }\nQ", mostra=False)
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18)
r = vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep pure-glass | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 5; pacman -Q | grep serraos-; pacman -Qkq serraos-pure-glass", 300)[1]
novo_login()
confere("0.7.2", "pure-glass 0.7.2" in r, r)
if not np(): nao_perturbe()
for com_app in (True, False):
    y = Y + (165 if com_app else 140); q = "com aplicativo aberto" if com_app else "sem aplicativo"
    if com_app: abre_alvo()
    n = simular(); clicar(*RELOGIO); time.sleep(1.2); a = (cal_aberto(), aberta(), fase()); clicar(*BOTAO); time.sleep(1.2); b = (cal_aberto(), aberta(), fase()); clicar(*RELOGIO); time.sleep(1.2); c = (cal_aberto(), aberta(), fase()); clicar(*BOTAO); time.sleep(1.2)
    parado_painel(); foto(f"c-antes-{com_app}", 0.3); recortar(f"c-antes-{com_app}", (1000, 0, 2560, 480)); clicar(X + 187, y); time.sleep(2.5); f = fase(); parado_painel(); foto(f"c-depois-{com_app}", 0.3); recortar(f"c-depois-{com_app}", (1000, 0, 2560, 480))
    s = vm("pgrep -c dbus-test-tool; busctl --user --no-pager list | grep -c 'org.kde.Shutdown .*dbus-test'", mostra=False)[1]
    confere(f"{q}: o pedido atravessa quatro trocas e Cancelar saída o encerra", a == c == (True, False, "pendente") and b == (False, True, "pendente") and f == "cancelada" and "cancelar saída" in ordens()[-1:] and novos(n, "apresentado") == 1 and s.split()[0] == "0", f"{a} {b} {c} · {f} · {ordens()[-1:]} · {s.split()}")
    clicar(*RELOGIO); time.sleep(1); confere(f"{q}: resolvida, o calendário abre e não fica ponto nem pedido", cal_aberto() and fase() in ("", "nenhuma"), fase()); longe(); foto(f"c-fim-{com_app}", 0.3); recortar(f"c-fim-{com_app}", (1000, 0, 2560, 480)); fecha(); fim_simulada()
    if com_app: janela("Alvo", "w.closeWindow();"); time.sleep(3)
erros("cancelar"); vm("loginctl list-sessions --no-legend"); fim()
