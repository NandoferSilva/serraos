#!/usr/bin/env python3
"""0.7 r7: painel do OneDrive 0.1.8 com o cliente simulado (mensagens no formato do 2.5.12) e volta à 0.1.7."""
from base import *

PAINEL = "systemctl --user restart 'app-serraos\\x2donedrive\\x2dpainel@autostart.service'"
preparar(); fixar(); papel(MANTIQUEIRA)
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
JANELA = (380, 280, 980, 740)
COTA = http(507, "Insufficient Storage", "Quota limit reached", "quotaLimitReached")
SEM = "O OneDrive tentará se reconectar automaticamente."


def foto_od(nome): foto(f"od-{nome}", 0.5); recortar(f"od-{nome}", JANELA)
def arrumar(): janela("nedrive", f"w.frameGeometry = {G('400, 300, 560, 420')}; workspace.activeWindow = w;"); parado()


def nuvem(nome, icone, texto):
    time.sleep(8); s = vm("python3 ~/sni.py", mostra=False)[1]
    arrumar(); foto_od(nome)
    confere(f"OneDrive · {nome}", f"serra-onedrive-{icone}" in s and s.strip().endswith(texto), s)


def aviso(nome):
    """a caixa laranja do aviso, na tela: (esquerda, topo, direita, base), ou None"""
    im = Image.open(f"previa/r07-7-od-{nome}.png").convert("RGB")
    px = [(x, y) for y in range(100, im.height - 22) for x in range(40, im.width - 40) if (lambda r, g, b: r > 225 and 95 < g < 140 and b < 40)(*im.getpixel((x, y)))]
    if len(px) < 200: return None
    xs, ys = [p[0] for p in px], [p[1] for p in px]
    return JANELA[0] + min(xs), JANELA[1] + min(ys), JANELA[0] + max(xs), JANELA[1] + max(ys)


def botao(nome):
    c = aviso(nome); log("aviso em", nome, c); return (c[2] - 45, c[3] - 20) if c else None


def rolar(passos, baixo=True):
    mover(660, 560)
    for _ in range(passos):
        for d in (True, False):
            qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "wheel-down" if baixo else "wheel-up"}}]}}); time.sleep(0.04)
    time.sleep(0.8)


# antes: 0.1.7
servico(); tema("claro"); cliente([INI, FIM] + CAIU); ui(PAINEL, mostra=False); time.sleep(6); ui("serraos-onedrive-painel & sleep 4", mostra=False)
vm("cp ~/.config/serraos-onedrive-painelrc ~/od-antes 2>/dev/null; true")
r = candidata(); confere("painel 0.1.8 instalado", "painel 0.1.8" in r, r)
novo_login(); time.sleep(6); ui("serraos-onedrive-painel & sleep 4", mostra=False)

log("######## 1. estados")
cliente([INI, FIM] + CAIU); nuvem("sem-rede", "offline", "Sem conexão")
cliente([INI, FIM] + COTA + CAIU); nuvem("cota-sem-rede", "error", "Precisa de atenção")
cliente([INI, FIM] + COTA + CAIU + [VOLTOU, INI]); nuvem("cota-rede-voltou", "error", "Precisa de atenção")
cliente([INI, FIM] + COTA + CAIU + [VOLTOU, INI] + COTA + ["Sync with Microsoft OneDrive has completed, however there are items that failed to sync."]); nuvem("cota-terminou-faltando", "error", "Precisa de atenção")
cliente([INI, FIM] + COTA + CAIU + [VOLTOU, INI, FIM]); nuvem("cota-resolvida", "synced", "Tudo em dia")
cliente([INI, FIM] + COTA + (CAIU + ["", "tentando de novo"]) * 40); time.sleep(3); ui(PAINEL, mostra=False); time.sleep(5); ui("serraos-onedrive-painel & sleep 4", mostra=False); nuvem("cota-antiga-no-registro", "error", "Precisa de atenção")
cliente([INI, FIM] + CAIU + [CAB]); nuvem("sem-rede-e-incerto", "offline", "Sem conexão")
cliente([INI, FIM] + CAIU + ["ERROR: Was unable to reconnect to the Microsoft OneDrive service after 100 attempts!"]); nuvem("desistiu", "error", "Precisa de atenção")
cliente([INI, FIM] + http(401, "Unauthorized", "Access token has expired", "InvalidAuthenticationToken") + CAIU); nuvem("sessao-sem-rede", "error", "Precisa de atenção")
cliente([INI, FIM] + CAIU, "sleep 2; exit 1"); nuvem("servico-caiu", "error", "Precisa de atenção")
# erro de um login anterior: não pode ser promovido depois de entrar com outra conta
cliente([INI, FIM] + COTA + CAIU); time.sleep(6)
vm("python3 - <<'P'\nimport subprocess, datetime\nd = datetime.datetime.now() + datetime.timedelta(seconds=1)\nsubprocess.run(['kwriteconfig6', '--file', 'serraos-onedrive-painelrc', '--group', 'pessoal', '--key', 'Desde', d.strftime('%Y,%-m,%-d,%-H,%-M,%-S')])\nP", mostra=False)
time.sleep(2); ui(PAINEL, mostra=False); time.sleep(5); ui("serraos-onedrive-painel & sleep 4", mostra=False)
cliente([INI]); nuvem("outra-conta", "syncing", "Sincronizando…")
# pausa pedida com a cota cheia e sem rede: pausa explícita, sem promessa
cliente([INI, FIM] + COTA + CAIU); time.sleep(8); arrumar()
clicar(900, 370); time.sleep(5); nuvem("pausa-com-cota", "paused", "Pausado")

log("######## 2. Detalhes")
LONGO = " ".join(["The upload of this item could not be completed because the storage quota of this account has been reached and the service refused the request."] * 6)
SUJO = " contact fulano@exemplo.com drive 0F1E2D3C4B5A6978!123 request 3f2504e0-4f89-11d3-9a0c-0305e82c3301 https://graph.exemplo.com/v1.0/me?access_token=EwBwA8l6BAAUbDba3x2OMJElkF7gJ4zPbR1AAWkLm9Qx"
grande = [CAB, "  Error Message:       HTTP request returned status code 507 (Insufficient Storage)", "  Error Reason:        " + LONGO + SUJO, "  Error Code:          quotaLimitReached"]
ui("kwriteconfig6 --file serraos-onedrive-painelrc --group pessoal --key Pausada --delete", mostra=False)
cliente([INI, FIM] + grande + CAIU); ui(PAINEL, mostra=False); time.sleep(5); ui("serraos-onedrive-painel & sleep 4", mostra=False)
nuvem("longo-recolhido", "error", "Precisa de atenção"); ref = "longo-recolhido"
for v in (1, 2):
    clicar(*botao(ref)); time.sleep(1); parado(); foto_od(f"longo-aberto-{v}")
    rolar(30); parado(); foto_od(f"longo-aberto-fim-{v}")
    b = botao(f"longo-aberto-fim-{v}"); clicar(*b); time.sleep(1.2); parado(); rolar(30, False); parado(); foto_od(f"longo-fechado-{v}")
    a, f = Image.open(f"previa/r07-7-od-longo-aberto-{v}.png"), Image.open(f"previa/r07-7-od-longo-fechado-{v}.png")
    d = ImageChops.difference(Image.open(f"previa/r07-7-od-{ref}.png").convert("L"), f.convert("L")).point(lambda x: 255 * (x > 40)).crop((40, 120, 560, 330)).getbbox()
    confere(f"Detalhes, volta {v}: abre e recolhe com o mouse", ImageChops.difference(a, f).getbbox() is not None and d is None, d)
# teclado: Tab até "Detalhes" (depois de "Pausar tudo"), Espaço abre, Espaço recolhe; e os comandos continuam ao alcance
ui(PAINEL, mostra=False); time.sleep(5); ui("serraos-onedrive-painel & sleep 4", mostra=False); arrumar()
teclas("tab", "tab"); foto_od("tecla-1-foco"); teclas("spc"); time.sleep(1); foto_od("tecla-2-aberto"); teclas("tab"); time.sleep(0.8); foto_od("tecla-3-proximo"); teclas("shift+tab"); time.sleep(0.8); foto_od("tecla-4-ocultar")
teclas("spc"); time.sleep(1.2); foto_od("tecla-5-recolhido"); teclas("spc"); time.sleep(1); foto_od("tecla-6-aberto-de-novo"); teclas("spc"); time.sleep(1.2); foto_od("tecla-7-recolhido-de-novo")
a, b, c = (Image.open(f"previa/r07-7-od-tecla-{n}.png").convert("L") for n in ("2-aberto", "5-recolhido", "7-recolhido-de-novo"))
confere("Detalhes: abre e recolhe duas vezes só com o teclado", ImageChops.difference(a, b).getbbox() and not ImageChops.difference(b, c).point(lambda x: 255 * (x > 40)).getbbox())
janela("nedrive", "w.closeWindow();"); time.sleep(1.5); ui("serraos-onedrive-painel & sleep 3", mostra=False)
arrumar(); foto_od("tecla-volta")
log("foco no teclado: ver as capturas tecla-*")
# mudar de estado com "Detalhes" aberto: o aviso antigo sai e o próximo começa recolhido
cliente([INI, FIM] + grande + CAIU); nuvem("muda-1", "error", "Precisa de atenção"); clicar(*botao("muda-1")); time.sleep(1); parado(); foto_od("muda-aberto")
cliente([INI, FIM]); nuvem("muda-resolvido", "synced", "Tudo em dia"); confere("resolvido: nenhum aviso antigo", aviso("muda-resolvido") is None)
cliente([INI, FIM, INI, FIM] + http(403, "Forbidden", "Access denied", "accessDenied")); nuvem("muda-outro", "error", "Precisa de atenção")
c = aviso("muda-outro"); confere("outro aviso começa recolhido", c and c[3] - c[1] < 100, c)
# texto a 150%
ui('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"', mostra=False)
cliente([INI, FIM] + grande + CAIU); ui(PAINEL, mostra=False); time.sleep(5); ui("serraos-onedrive-painel & sleep 4", mostra=False); nuvem("150-recolhido", "error", "Precisa de atenção")
rolar(30); parado(); foto_od("150-fim"); b = botao("150-fim")
if b: clicar(b[0] - 15, b[1] - 6); time.sleep(1); parado(); foto_od("150-aberto"); rolar(40); parado(); foto_od("150-aberto-fim")
arrumar()
rolar(60, False); arrumar(); foto_od("150-topo")
for i in range(1, 7):
    teclas("tab"); time.sleep(0.4); foto_od(f"150-tab{i}")
ui("kwriteconfig6 --file kdeglobals --group General --key font --notify --delete", mostra=False)

log("######## 3. volta só do painel")
r = antigos("onedrive-painel"); confere("painel 0.1.7 de volta, sem mexer no Pure Glass", "painel 0.1.7" in r and "pure-glass 0.7.0" in r, r)
cliente([INI, FIM] + CAIU); novo_login(); cliente([INI, FIM] + CAIU); time.sleep(6); ui("serraos-onedrive-painel & sleep 4", mostra=False); nuvem("volta", "offline", "Sem conexão")
confere("a Central continua no topo", no_topo().count("org.serraos.controle") <= 1); erros("OneDrive")
fim()
