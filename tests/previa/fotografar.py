#!/usr/bin/env python3
"""Prévia em VM, boot 3: fotografa a tela pelo monitor do QEMU e digita como uma pessoa.

    fotografar.py MONITOR.sock SERIAL.log PASTA_SAIDA SENHA
Espera a tela de login, fotografa, entra com a senha, fotografa a área de trabalho,
abre o menu e o terminal, fotografa, e desliga a VM.
"""
import os, socket, sys, time

mon, serial, saida, senha = sys.argv[1:5]
os.makedirs(saida, exist_ok=True)

TECLAS = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash"}
ROTEIRO = os.environ.get("ROTEIRO", "completo")


def hmp(cmd):
    for _ in range(100):
        try:
            s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            s.connect(mon)
            break
        except OSError:
            time.sleep(0.5)
    s.settimeout(5)
    try:
        s.recv(4096)
    except OSError:
        pass
    s.sendall((cmd + "\n").encode())
    time.sleep(0.4)
    try:
        resp = s.recv(65536).decode(errors="replace")
    except OSError:
        resp = ""
    s.close()
    return resp


QMP = os.path.join(os.path.dirname(mon), "qmp.sock")


def ponteiro(eventos):
    """Eventos de entrada pelo QMP, direto no tablet USB (posição absoluta em 0..32767).
    O mouse_move do HMP vai para o mouse PS/2 relativo e não sai do centro da tela.
    Sem "device": o QEMU 10 aborta ao procurar o tablet pelo id; os eventos absolutos
    vão sozinhos para o único dispositivo absoluto (o tablet)."""
    import json
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        s.connect(QMP)
    except OSError as e:
        print("[qmp] sem conexão:", e, flush=True)
        return
    s.settimeout(5)
    arq = s.makefile("rw")
    arq.readline()
    for msg in ({"execute": "qmp_capabilities"},
                {"execute": "input-send-event", "arguments": {"events": eventos}}):
        arq.write(json.dumps(msg) + "\n")
        arq.flush()
        while True:
            try:
                r = json.loads(arq.readline())
            except (OSError, ValueError) as e:
                print("[qmp] sem resposta:", e, flush=True)
                s.close()
                return
            if "return" in r or "error" in r:
                if "error" in r:
                    print("[qmp]", r["error"], flush=True)
                break
    s.close()


def foto(nome):
    caminho = os.path.join(saida, nome + ".png")
    print(f"[foto] {nome}: {hmp(f'screendump {caminho} -f png').strip()[-120:]}", flush=True)


def digitar(texto):
    for c in texto:
        if c.isupper():
            tecla = "shift-" + c.lower()
        else:
            tecla = TECLAS.get(c, c)
        hmp(f"sendkey {tecla}")
        time.sleep(0.08)


def rajada(comandos, intervalo):
    """Vários sendkey seguidos numa conexão só (digitação rápida, como uma pessoa)."""
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(mon)
    s.settimeout(2)
    try:
        s.recv(4096)
    except OSError:
        pass
    for c in comandos:
        s.sendall((c + "\n").encode())
        time.sleep(intervalo)
    time.sleep(0.5)
    s.close()


def esperar_serial(trecho, limite):
    fim = time.time() + limite
    while time.time() < fim:
        try:
            with open(serial, "rb") as f:
                if trecho.encode() in f.read():
                    return True
        except OSError:
            pass
        time.sleep(2)
    return False


# Tela de inicialização (Plymouth): uma foto por segundo nos primeiros 30 s.
# Depois que o Plymouth assume a tela a serial fica quieta, então o tempo é fixo.
# Ficam só as fotos "leves" (fundo liso do boot); as do login, pesadas, são apagadas.
for n in range(1, 31):
    time.sleep(1)
    foto(f"00-boot-{n:02d}")
for n in range(1, 31):
    caminho = os.path.join(saida, f"00-boot-{n:02d}.png")
    try:
        if os.path.getsize(caminho) > 1_000_000:
            os.remove(caminho)
    except OSError:
        pass
ok = esperar_serial("Plasma Login", 30)
print(f"[serial] tela de login {'apareceu' if ok else 'não apareceu (seguindo assim mesmo)'}", flush=True)
time.sleep(40)
foto("01-login")
hmp("sendkey shift")
time.sleep(4)
foto("01b-login-senha")
digitar(senha)
hmp("sendkey ret")
time.sleep(90)
foto("02-area-de-trabalho")
if ROTEIRO in ("pure-glass", "pure-glass-leitura", "pure-glass-r4", "pure-glass-r4b", "pure-glass-r5", "pure-glass-r5b", "prova-06", "prova-07", "prova-07b", "prova-07c", "prova-07d", "prova-08", "prova-08b", "prova-08c", "prova-08d", "prova-09"):
    import roteiro_pure_glass
    roteiro_pure_glass.ponteiro = ponteiro
    roteiro_pure_glass.senha = senha
    if ROTEIRO == "prova-09":
        roteiro_pure_glass.r9(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-08d":
        roteiro_pure_glass.r8d(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-08c":
        roteiro_pure_glass.r8c(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-08b":
        roteiro_pure_glass.r8b(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-08":
        roteiro_pure_glass.r8(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-07d":
        roteiro_pure_glass.r7d(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-07c":
        roteiro_pure_glass.r7c(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-07b":
        roteiro_pure_glass.r7b(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-07":
        roteiro_pure_glass.r7(hmp, foto, digitar, rajada)
    elif ROTEIRO == "prova-06":
        roteiro_pure_glass.r6(hmp, foto, digitar, rajada)
    elif ROTEIRO == "pure-glass-r5b":
        roteiro_pure_glass.r5b(hmp, foto, digitar, rajada)
    elif ROTEIRO == "pure-glass-r5":
        roteiro_pure_glass.r5(hmp, foto, digitar, rajada)
    elif ROTEIRO == "pure-glass-r4b":
        roteiro_pure_glass.r4b(hmp, foto, digitar, rajada)
    elif ROTEIRO == "pure-glass-r4":
        roteiro_pure_glass.r4(hmp, foto, digitar, rajada)
    elif ROTEIRO == "pure-glass-leitura":
        roteiro_pure_glass.leitura(hmp, foto, digitar, rajada)
    else:
        roteiro_pure_glass.rodar(hmp, foto, digitar, rajada)
    hmp("system_powerdown")
    time.sleep(20)
    hmp("quit")
    sys.exit(0)
hmp("sendkey meta_l")
time.sleep(5)
foto("03-menu")
hmp("sendkey esc")
time.sleep(2)
hmp("sendkey ctrl-alt-t")
time.sleep(15)
foto("04-terminal")
def krunner(comando, espera):
    hmp("sendkey alt-spc")
    time.sleep(3)
    digitar(comando)
    hmp("sendkey ret")
    time.sleep(espera)


# Central de Aparência (dia)
# (pelo Konsole com --hold: se o app falhar, a mensagem de erro fica na tela)
krunner("konsole --hold -e serraos-aparencia", 15)
foto("04b-central")
hmp("sendkey alt-f4")
time.sleep(3)
# Dolphin de dia, sem janelas atrás (fecha os terminais) e com o tema claro forçado
# (a VM costuma rodar à noite)
krunner("pkill -x konsole", 4)
krunner("serraos-aparencia --tema claro", 25)
krunner("dolphin", 12)
foto("09a-dolphin-dia")
hmp("sendkey alt-f4")
time.sleep(3)
# Versão noite: pela própria Central de Aparência (linha de comando)
krunner("serraos-aparencia --tema escuro", 25)
foto("05-noite")
hmp("sendkey meta_l")
time.sleep(5)
foto("06-menu-noite")
hmp("sendkey esc")
time.sleep(2)
# Outra paisagem e texto maior, e a Central aberta à noite
krunner("serraos-aparencia --papel ipe --texto 12", 15)
krunner("serraos-aparencia", 15)
foto("07-central-noite")
hmp("sendkey alt-f4")
time.sleep(2)
# Claude Desktop (primeira abertura: tela de entrar na conta)
krunner("konsole --hold -e serraos-claude parede", 12)
foto("08a-parede")
hmp("sendkey alt-f4")
time.sleep(2)
krunner("konsole --hold -e claude-desktop", 40)
foto("08-claude")
hmp("sendkey alt-f4")
time.sleep(3)
# Painel do OneDrive (sem conta na VM: "Não conectada")
krunner("serraos-onedrive-painel", 10)
foto("10f-onedrive")
hmp("sendkey alt-f4")
time.sleep(3)
# Notepad Next
krunner("konsole --hold -e notepadnext", 12)
foto("10e-notepadnext")
hmp("sendkey alt-f4")
time.sleep(3)
# Jogos: ES-DE (primeira abertura) em tela cheia
krunner("es-de", 20)
foto("12-es-de")
hmp("sendkey alt-f4")
time.sleep(4)
# Diagnóstico do visual e dos jogos (o que o KDE e o sistema estão usando de fato)
krunner("konsole --hold -e previa-diag", 10)
foto("11-diag")
hmp("sendkey alt-f4")
time.sleep(2)
hmp("system_powerdown")
time.sleep(20)
hmp("quit")
