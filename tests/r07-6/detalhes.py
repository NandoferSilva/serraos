#!/usr/bin/env python3
"""0.7 r6, complemento curto: o botão "Detalhes" do painel do OneDrive (abre, fecha e some com o erro)."""
from base import *

PAINEL = "systemctl --user restart 'app-serraos\\x2donedrive\\x2dpainel@autostart.service'"
preparar(); fixar()
# o OneDrive de mentira: a conta e o serviço do ensaio, com as mensagens no formato do cliente 2.5.12
CONTA, SRV = "~/.config/serraos-onedrive/pessoal", "serraos-onedrive@pessoal.service"
INI, FIM = "Starting a sync with Microsoft OneDrive", "Sync with Microsoft OneDrive is complete"
CAB = "ERROR: Microsoft OneDrive API returned an error with the following message:"
DNS = "Could not resolve hostname on handle 5581C0DE"
CAIU = ["Cannot connect to the Microsoft OneDrive Service - Network Connection Issue: " + DNS, "", CAB, "  Error Message:       " + DNS, "",
        "Unable to reach the Microsoft OneDrive API service at this point in time, re-trying network tests based on applicable intervals"]
VOLTOU = "Internet connectivity to Microsoft OneDrive service has been restored"
def http(c, nome, motivo, cod): return [CAB, f"  Error Message:       HTTP request returned status code {c} ({nome})", f"  Error Reason:        {motivo}", f"  Error Code:          {cod}", "  API Request ID:      11111111-2222"]


def servico(reinicia="no"):
    vm(f"mkdir -p {CONTA} ~/.config/systemd/user/serraos-onedrive@.service.d; cat > ~/.config/systemd/user/serraos-onedrive@.service.d/teste.conf <<'C'\n[Service]\nExecStart=\nExecStart=/bin/bash /home/teste/onedrive-simulado.sh\nSyslogIdentifier=onedrive\nRestart={reinicia}\nNice=0\nIOSchedulingClass=none\nC\nsystemctl --user daemon-reload", mostra=False)


def cliente(linhas, fim="sleep infinity"):
    corpo = "\n".join("echo " + json.dumps(x) for x in linhas)
    vm(f"echo simulado > {CONTA}/refresh_token; sleep 2; cat > ~/onedrive-simulado.sh <<'C'\n{corpo}\n{fim}\nC\nsystemctl --user reset-failed {SRV}; systemctl --user restart {SRV}", mostra=False)


SNI = r'''cat > ~/sni.py <<'P'
import json, subprocess
def b(*a):
    r = subprocess.run(["busctl", "--user", "--json=short", *a], capture_output=True, text=True)
    return json.loads(r.stdout)["data"] if r.stdout.strip() else None
for x in b("get-property", "org.kde.StatusNotifierWatcher", "/StatusNotifierWatcher", "org.kde.StatusNotifierWatcher", "RegisteredStatusNotifierItems") or []:
    d, o = x.split("/", 1); o = "/" + o
    n = str(b("get-property", d, o, "org.kde.StatusNotifierItem", "IconName"))
    if "nedrive" in n: print(n, "|", b("get-property", d, o, "org.kde.StatusNotifierItem", "ToolTip")[2])
P'''
vm(SNI, mostra=False)
def nuvem(nome, icone, texto):
    time.sleep(8); s = vm("python3 ~/sni.py", mostra=False)[1]
    janela("nedrive", f"w.frameGeometry = {G('400, 300, 560, 420')}; workspace.activeWindow = w;"); parado(); foto(f"od-{nome}", 0.6)
    recortar(f"od-{nome}", (380, 280, 980, 740))
    confere(f"OneDrive · {nome}", f"serra-onedrive-{icone}" in s and s.strip().endswith(texto), s)
def janela_od():
    ui("serraos-onedrive-painel & sleep 4", mostra=False)


r = vm("mkdir -p r6 && cd r6 && curl -fsSO http://10.0.2.2:8099/r6/lista && for f in $(cat lista); do curl -fsSO http://10.0.2.2:8099/r6/$f; done; rm lista; sudo pacman -U --noconfirm ./*.pkg.tar.zst 2>&1 | tail -n 3; pacman -Q serraos-pure-glass serraos-onedrive-painel", 200)[1]
ui(PAINEL, mostra=False); time.sleep(6); servico(); tema("claro")
cliente([INI, FIM] + http(403, "Forbidden", "Access denied", "accessDenied")); ui("serraos-onedrive-painel & sleep 4", mostra=False)
nuvem("permissao", "error", "Precisa de atenção")
B = (870, 528)
clicar(*B); time.sleep(1); parado(); foto("od-detalhes", 0.5); recortar("od-detalhes", (380, 280, 980, 740))
clicar(870, 543); time.sleep(1); parado(); foto("od-detalhes-fechado", 0.5); recortar("od-detalhes-fechado", (380, 280, 980, 740))
teclas("tab", "tab", "tab"); foto("od-teclado", 0.5); recortar("od-teclado", (380, 280, 980, 740))
cliente([INI, FIM]); nuvem("resolvido", "synced", "Tudo em dia")
fim()
