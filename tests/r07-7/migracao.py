#!/usr/bin/env python3
"""0.7 r7: a configuração do PC de Fernando (0.6.0 com a prova 0.4.2 ativa) → candidata 0.7.0 → volta à
mesma configuração → candidata de novo → retirada só da Central → 0.6.0 sem a prova."""
from base import *

preparar(); som(); papel(MANTIQUEIRA); fixar(); video()
vm("sudo pacman -Sy --noconfirm --needed kwrite 2>&1 | tail -n 1")
# preferências que não são as de fábrica
nivel("low"); pg("cor", "branco"); pg("bandeja", "esconder", "org.kde.plasma.clipboard"); time.sleep(3)
abrir_video(); fechar_video()        # o Plasma grava o reprodutor na bandeja na primeira mídia
novo_login(); guardar("sem-prova"); foto("00-sem-prova", 0.5)
r = prova("ativar")[1]; time.sleep(18); parado(); confere("ponto de partida: prova 0.4.2 ativa", "Prova 0.7 ativa" in r, r)
novo_login(); guardar("pc"); t0 = no_topo(); foto("01-pc-topo", 0.5); abrir_painel(); parado_painel(); foto("01-pc-central", 0.3); fechar_painel()

log("######## 1. 0.6.0 com a prova → candidata")
r = candidata()
confere("a candidata substitui a prova sozinha", "pure-glass 0.7.0" in r and "serraos-prova-07 0" not in r and "onedrive-painel 0.1.8" in r and r.count("removing serraos-prova-07") == 1, r)
vm("ls /usr/bin | grep serraos-prova; ls /usr/share/plasma/plasmoids | grep serraos; pacman -Qkq serraos-pure-glass; sudo snapper -c root list 2>&1 | tail -n 4")
r = vm("pacman -Qlq serraos-pure-glass | grep -v '/$' > /tmp/arquivos; wc -l < /tmp/arquivos; grep -aliE 'DADOS DE TESTE|bt-varios|retrato|tecla-teste|medirPedido|Cenario' $(cat /tmp/arquivos)")[1]
confere("nenhuma ferramenta de ensaio no pacote", len(r.split()) == 1, r)
abrir_painel(); confere("antes do novo login, a Central continua respondendo", aberta(), ultima()); fechar_painel()
confere("novo login", novo_login()); guardar("candidata"); t1 = no_topo(); foto("02-topo", 0.5)
confere("mesmos miniaplicativos, na mesma ordem", t0 == t1, f"{t0}\n{t1}")
d = compara("pc", "candidata"); confere("painéis, preferências, atalhos e serviços iguais", d == "", d)
confere("topo igual ao de antes", igual("01-pc-topo", "02-topo", TOPO)[0] == 0, igual("01-pc-topo", "02-topo", TOPO)[1])
vm("pgrep -c serraos-central; pgrep -af serraos-onedrive-painel | wc -l")
r = pg("estado")[1]; confere("estado: ativo, com a Central", "Pure Glass: ativo" in r and "Central de Controle: ativa" in r and "Transparência: low" in r and "Cor do topo: branco" in r, r)
central_ok("candidata", "02-central")
confere("Central igual à da prova", igual("01-pc-central", "02-central", (X, Y, X + 374, Y + 330))[0] == 0, igual("01-pc-central", "02-central", (X, Y, X + 374, Y + 330))[1])

log("######## 3. regressão mínima")
pg("cor", "auto")
for t, n in (("claro", "medium"), ("claro", "off"), ("escuro", "off"), ("escuro", "medium")):
    tema(t); nivel(n); parado(); foto(f"03-topo-{t}-{n}", 0.4); abrir_painel(); parado_painel(); foto(f"03-central-{t}-{n}", 0.3); fechar_painel()
n = len(simbolos()); parado(); foto("04-sem", 0.3)
abrir_video(); parado(); foto("04-tocando", 0.4); mpris("Pause"); time.sleep(2); foto("04-pausa", 0.4); mpris("Stop"); time.sleep(1.2); foto("04-parado")
janela("haruna", "w.fullScreen = true; workspace.activeWindow = w;"); mpris("Play"); time.sleep(2.5); foto("05-tela-cheia", 0.3); janela("haruna", "w.fullScreen = false;"); time.sleep(1.5)
fechar_video(); parado(); foto("04-fechado", 0.4)
confere("mídia: três estados, e o topo volta ao que era", all(tem(f"→ serra-media-{x}", n) for x in ("play", "pause", "stop")) and igual("04-sem", "04-fechado", TOPO)[0] == 0, igual("04-sem", "04-fechado", TOPO)[1])
confere("mídia: a hora não se move", igual("04-sem", "04-pausa", CENTRO)[0] == 0)
caps = []
for i in (1, 2):
    n = len(simbolos()); teclas("caps_lock"); time.sleep(4); foto(f"06-caps-{i}", 0.2); teclas("caps_lock"); time.sleep(4)
    d = ImageChops.difference(abrir_img("04-fechado").crop(FAIXA), abrir_img(f"06-caps-{i}").crop(FAIXA)).getbbox(); caps.append((bool(tem("→ serra-caps-lock", n)), d is not None))
confere("Caps Lock: desenho novo nas duas vezes, e igual", caps[0][1] and caps[1][1] and igual("06-caps-1", "06-caps-2", FAIXA)[0] == 0 and tem("→ serra-caps-lock", 0), caps)
# atalhos do próprio painel: volume, brilho e Não perturbe continuam mandando
abrir_painel(); clicar(xv(60), Y_VOLUME); time.sleep(1); v1 = vol(); clicar(xv(40), Y_VOLUME); time.sleep(1); v2 = vol(); clicar(xv(50), Y_BRILHO); time.sleep(1.5); b1 = bri(); fechar_painel(); brilho(10000)
confere("volume e brilho pela Central", v1.startswith("0.6") and v2.startswith("0.4") and 4500 < b1 < 5500, f"{v1} {v2} {b1}")

# um cancelamento com rascunho e Não perturbe ligado
log("######## 3b. saída com rascunho e Não perturbe")
def fase():
    d = [x for x in diario() if "saída · fase" in x]
    return d[-1].split("fase ")[1] if d else ""
boot0 = boot(); login0 = vm("loginctl list-sessions --no-legend | grep teste | grep seat0 | awk '{print $1}'", mostra=False)[1]
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel(); confere("Não perturbe ligado pela Central", np())
vm("printf 'linha original\\n' > ~/rascunho.txt", mostra=False); abrir("kwrite /home/teste/rascunho.txt"); time.sleep(8)
janela("rascunho", f"w.frameGeometry = {G('300, 300, 1000, 700')}; workspace.activeWindow = w;"); digitar("a ")
energia(); n = len(diario()); clicar(*ACAO["encerrar"]); t = time.time(); time.sleep(3.5); teclas("esc"); time.sleep(0.6)
while not fase().startswith("pendente") and time.time() - t < 40: time.sleep(0.5)
time.sleep(1.2); parado(); s = ativa("aviso"); digitar("bc "); foto("07-aviso", 0.3)
confere("o aviso aparece uma vez, sem tirar o foco do editor", aberta() and "sem foco" in ultima() and "kwrite" in s.lower() and sum("apresentado" in x for x in diario()[n:]) == 1, f"{fase()} · {ultima()} · {s}")
clicar(*CANCELAR); time.sleep(2); foto("07-cancelada", 0.3); confere("cancelar: confirmado pelo gerenciador da sessão", fase().startswith("cancelada"), fase())
teclas("esc"); time.sleep(0.8); fechar_painel()
while time.time() - t < 135: time.sleep(2)
r = vm("echo $(pgrep -xc plasmashell) $(pgrep -xc kwrite); cat ~/rascunho.txt; loginctl list-sessions --no-legend | grep teste | grep seat0 | awk '{print $1}'", mostra=False)[1]
confere("dois minutos depois: mesma sessão, editor aberto, nada salvo sozinho", r.split("\n")[:2] == ["1 1", "linha original"] and r.split("\n")[-1] == login0 and boot() == boot0, r)
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel(); confere("Não perturbe desligado", not np())
vm("pkill -9 -x kwrite", mostra=False); time.sleep(2); erros("candidata")

log("######## 4a. volta à configuração do PC: 0.6.0 com a prova 0.4.2 ativa")
nivel("low"); pg("cor", "branco"); tema("escuro")
r = antigos("pure-glass", "prova-07", "onedrive"); confere("pacotes de hoje do PC", all(x in r for x in ("pure-glass 0.6.0", "prova-07 0.4.2", "painel 0.1.7")), r)
confere("novo login na volta", novo_login()); guardar("volta"); parado(); foto("08-topo", 0.5)
d = compara("pc", "volta"); confere("volta: painéis, preferências, atalhos e serviços iguais aos de antes", d == "", d)
r = prova("estado")[1]; confere("volta: a prova está ativa", "Prova 0.7: ativa" in r, r)
confere("volta: topo igual", igual("01-pc-topo", "08-topo", TOPO)[0] == 0, igual("01-pc-topo", "08-topo", TOPO)[1])
abrir_painel(); parado_painel(); foto("08-central", 0.3); confere("volta: a Central abre", aberta(), ultima()); fechar_painel()

log("######## 4b. candidata de novo; retirar só a Central; 0.6.0 sem a prova")
candidata(); novo_login(); confere("segunda atualização: um botão só", no_topo() == t0, no_topo())
r = ui("serraos-pure-glass central retirar", 60)[1]; time.sleep(18); parado(); fixar(); guardar("retirada"); foto("09-sem-central", 0.5)
d = compara("sem-prova", "retirada", "plasma-org.kde.plasma.desktop-appletsrc serraos-topo-livrerc serraos-pure-glassrc kglobalshortcutsrc autostart servicos")
confere("só a Central sai: o painel volta ao que era antes da prova", "retirada do topo" in r and "org.serraos.controle" not in no_topo() and d == "", f"{r}\n{d}")
confere("topo igual ao de antes da prova", igual("00-sem-prova", "09-sem-central", TOPO)[0] == 0, igual("00-sem-prova", "09-sem-central", TOPO)[1])
r = antigos("pure-glass"); confere("0.6.0 sem a prova", "pure-glass 0.6.0" in r and "prova-07" not in r, r)
novo_login(); guardar("seis"); foto("10-seis", 0.5); d = compara("sem-prova", "seis", "plasma-org.kde.plasma.desktop-appletsrc serraos-topo-livrerc serraos-pure-glassrc kglobalshortcutsrc autostart servicos")
confere("0.6.0 sem a prova: tudo como antes dela", d == "" and "ativo" in pg("estado")[1], d)
fim()
