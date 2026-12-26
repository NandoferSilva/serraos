#!/usr/bin/env python3
"""0.7.2: ensaio do ajudante do PC (pc.sh), do "antes" ao "depois", e da volta que ele escreve; e o aviso de saída
SIMULADO com o calendário em uso numa tela em que os dois não cabem lado a lado."""
import base64, io, os, sys, zipfile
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
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); nivel("low"); novo_login(); guardar("pc")
vm("curl -fsSO http://10.0.2.2:8099/pc.sh; bash -n pc.sh; which spectacle ffmpeg ffprobe bsdtar kscreen-doctor")
r = vm("bash ~/pc.sh depois")[1]; confere("sem o antes, o depois recusa", "Falta rodar" in r, r)
r = ui("bash ~/pc.sh antes < /dev/null; echo saiu $?", 120)[1]; confere("antes: guarda o pacote e explica a volta", "Pronto" in r and "saiu 0" in r and "pure-glass-0.7.1" in vm("ls -l ~/SerraOS-calendario/*; cat ~/SerraOS-calendario/COMO-VOLTAR.txt ~/SerraOS-calendario/antes/estado.txt")[1], r)
r = vm("bash ~/pc.sh depois")[1]; confere("sem a atualização, o depois recusa", "Falta a atualização" in r, r)
guardar("pc2"); confere("o antes não muda nada", compara("pc", "pc2") == "", compara("pc", "pc2"))
r = vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep pure-glass | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 5; pacman -Q | grep serraos-; pacman -Qkq serraos-pure-glass", 300)[1]
confere("0.7.2", "pure-glass 0.7.2" in r, r); novo_login()
abrir("bash -c 'bash ~/pc.sh depois > ~/depois.log 2>&1 < /dev/null'")
for n in (1, 2):
    for _ in range(90):
        if vm("pgrep -fc '[f]undo.qml'", mostra=False)[1].strip() not in ("0", ""): break
        time.sleep(1)
    time.sleep(3); clicar(*RELOGIO); time.sleep(0.8); mover(1280, 950); time.sleep(1); foto(f"tela-{n}", 0.2)
    for _ in range(40):
        if vm("pgrep -fc '[f]undo.qml'", mostra=False)[1].strip() in ("0", ""): break
        time.sleep(1)
    time.sleep(0.5); fecha()
time.sleep(8); log(vm("cat ~/depois.log; cat ~/SerraOS-calendario/depois/estado.txt; ls -l ~/SerraOS-calendario ~/SerraOS-calendario/depois")[1])
with zipfile.ZipFile(io.BytesIO(base64.b64decode(vm("base64 -w0 ~/SerraOS-calendario/SerraOS-calendario-pc.zip", mostra=False)[1]))) as a:
    nomes = a.namelist(); [open(f"previa/r07-7-pc-{n}", "wb").write(a.read(n)) for n in nomes if n.endswith(".png")]; t = a.read("estado.txt").decode()
confere("depois: estado e dois recortes, sem o nome do usuário", len([n for n in nomes if n.endswith(".png")]) == 2 and "teste" not in t.replace("de teste", ""), nomes)
confere("depois: nada mudou nas configurações, e o vidro volta", t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip() == "" and "Vidro de volta em: low" in t and "nesta sessão: 0" in t and "usuário: nenhuma" in t, t.split("(nada abaixo = igual)")[1][:600])

log("######## aviso de saída simulado sem espaço")
nivel("medium"); fonte("Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1")
esc = lambda e: (ui("o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale." + str(e)), time.sleep(8))
if not np(): nao_perturbe()
esc(2); clicar(1280, 40); time.sleep(1.5); a = cal_aberto(); foto("s-antes", 0.3); n = simular(); foto("s-sem-espaco", 0.4); log(camada())
confere("sem espaço: o calendário fecha e o aviso aparece, sem se cobrirem", a and not cal_aberto() and aberta() and novos(n, "apresentado") == 1, f"{a} · {estado_cal()} · {ultima()}")
clicar(1280, 40); time.sleep(1.5); foto("s-depois", 0.3); confere("clicar na hora abre o calendário e recolhe o aviso", cal_aberto() and not aberta() and fase() == "pendente", f"{estado_cal()} · {ultima()} · {fase()}"); fecha(); fim_simulada(); esc(1)
fonte(""); ui("sed -i '/^font\\[/d' ~/.config/kdeglobals; " + PLASMA, mostra=False); time.sleep(18); fixar(); nivel("low")
if np(): nao_perturbe()
erros("ajudante")

log("######## volta escrita no arquivo")
c = vm("grep -m1 'sudo pacman -U' ~/SerraOS-calendario/COMO-VOLTAR.txt", mostra=False)[1].strip()
r = vm(c.replace("pacman -U", "pacman -U --noconfirm") + " 2>&1 | tail -n 4; pacman -Q | grep serraos-pure", 300)[1]; confere("a linha de volta funciona", "pure-glass 0.7.1" in r, r)
novo_login(); guardar("volta"); d = compara("pc", "volta"); confere("volta: configuração como antes", d == "", d)
fim()
