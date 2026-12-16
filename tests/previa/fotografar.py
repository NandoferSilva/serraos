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
# Google Chrome (instalado pelo serraos-app)
krunner("konsole --hold -e google-chrome-stable", 30)
foto("09-chrome")
hmp("sendkey alt-f4")
time.sleep(3)
# Conector VPN: janela, conectar (abre o login no Chrome), volta do login simulada, erro
krunner("konsole --hold -e serraos-vpn", 12)
foto("10a-vpn")
krunner("serraos-vpn --conectar", 15)
foto("10b-vpn-login")
krunner("serraos-vpn", 5)
foto("10c-vpn-aguardando")
krunner("vpn-falso-login", 10)
krunner("serraos-vpn", 5)
foto("10d-vpn-erro")
hmp("sendkey alt-f4")
time.sleep(3)
# Escritório (ONLYOFFICE): planilha com datas e Aptos Narrow, slide com Aptos Display
# (o que o ONLYOFFICE escreve vai para /tmp/oo.log, fotografado no fim)
krunner("onlyoffice-abrir-teste", 75)
foto("10g-onlyoffice-planilha")
krunner("onlyoffice-desktopeditors /home/teste/Documentos/teste-status.pptx", 30)
foto("10h-onlyoffice-slide")
hmp("sendkey alt-f4")
time.sleep(5)
krunner("konsole --hold -e tail -n 45 /tmp/oo.log", 8)
foto("10i-onlyoffice-log")
hmp("sendkey alt-f4")
time.sleep(3)
# Teams (janela própria do Chrome; sem conta na VM: tela de login da Microsoft)
krunner("teams-for-linux", 35)
foto("10j-teams")
hmp("sendkey alt-f4")
time.sleep(4)
foto("10k-teams-bandeja")
krunner("pkill -f teams-for-linux", 4)
# Slack (oficial, pelo serraos-app): tela de entrada; fechar deixa na bandeja
krunner("slack", 35)
foto("10l-slack")
hmp("sendkey alt-f4")
time.sleep(4)
foto("10m-slack-bandeja")
krunner("pkill -f /usr/lib/slack/slack", 4)
# Apidog (oficial, pelo serraos-app)
krunner("apidog", 40)
foto("10n-apidog")
krunner("pkill -f /opt/Apidog/apidog", 4)
# Painel do OneDrive (sem contas na VM: as duas "Não conectada")
krunner("serraos-onedrive-painel", 10)
foto("10f-onedrive")
hmp("sendkey alt-f4")
time.sleep(3)
# Notepad Next
krunner("konsole --hold -e notepadnext", 12)
foto("10e-notepadnext")
hmp("sendkey alt-f4")
time.sleep(3)
# DataGrip (instalado pelo serraos-app, direto da JetBrains)
krunner("konsole --hold -e datagrip", 60)
foto("11-datagrip")
hmp("system_powerdown")
time.sleep(20)
hmp("quit")
