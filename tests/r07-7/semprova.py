#!/usr/bin/env python3
"""0.7 r7: 0.6.0 sem a prova → candidata; ativação e retirada independentes da Central; perfil sem o Pure
Glass; e o complemento de símbolos (o que a VM mostra de verdade e, à parte, a amostra simulada)."""
from base import *

preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
novo_login(); guardar("antes"); t0 = no_topo(); foto("20-antes", 0.5)
confere("ponto de partida: Pure Glass ativo, sem a prova", "ativo" in pg("estado")[1] and "org.serraos.controle" not in t0, t0)

log("######## 2. 0.6.0 sem a prova → candidata")
r = candidata(); confere("candidata instalada", "pure-glass 0.7.0" in r and "prova-07" not in r, r)
novo_login(); guardar("depois"); foto("21-depois", 0.5); d = compara("antes", "depois")
confere("a Central não se ativa sozinha; painéis e preferências iguais", d == "" and no_topo() == t0, d)
confere("topo igual", igual("20-antes", "21-depois", TOPO)[0] == 0, igual("20-antes", "21-depois", TOPO)[1])
r = pg("estado")[1]; confere("estado diz que a Central está desligada", "Central de Controle: desligada" in r, r)
r = ui("serraos-pure-glass central ativar", 60)[1]; time.sleep(18); fixar(); parado(); foto("22-ativada", 0.5); confere("ativada por escolha", "Central de Controle ativa" in r, r); central_ok("ativada", "22-central")
r = ui("serraos-pure-glass central ativar", 60)[1]; confere("pedir de novo não duplica", "já está" in r and no_topo().count("org.serraos.controle") == 1, r)
novo_login(); confere("continua ativa depois de novo login", no_topo().count("org.serraos.controle") == 1); foto("22-novo-login", 0.5)
r = ui("serraos-pure-glass central retirar", 60)[1]; time.sleep(18); fixar(); parado(); guardar("retirada"); foto("23-retirada", 0.5); d = compara("antes", "retirada")
confere("retirada sozinha: o painel volta ao que era", d == "" and igual("20-antes", "23-retirada", TOPO)[0] == 0, d)

log("######## 2b. diário desligado por padrão")
vm("mv ~/.config/QtProject/qtlogging.ini ~/qtlogging.guardado", mostra=False); ui("serraos-pure-glass central ativar", 60); time.sleep(18); n = len(diario()); clicar(*BOTAO); time.sleep(1.5); foto("24-sem-diario", 0.2); teclas("esc", "esc"); time.sleep(1)
confere("em uso normal a Central não escreve no diário", len(diario()) == n, diario()[n:]); vm("mv ~/qtlogging.guardado ~/.config/QtProject/qtlogging.ini", mostra=False)
fixar()

# ================================================================ 3. complemento de símbolos: o que é real na VM
log("######## 3. símbolos na VM (reais)")
def sempre(itens):
    ui("""dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:panels().forEach(function (p) { p.widgetIds.forEach(function (i) { var w = p.widgetById(i); if (w.type !== "org.kde.plasma.systemtray") return; w.currentConfigGroup = ["General"]; w.writeConfig("shownItems", """ + json.dumps(itens) + """); }); });'""", mostra=False)
    time.sleep(3)
tema("claro"); parado(); foto("30-base", 0.4); n = len(simbolos())
# rede por cabo sem conexão, com o cabo ligado: a VM se desliga por 25 s e volta sozinha (o SSH cai junto)
dev = vm("nmcli -t -f DEVICE,TYPE dev | grep ':ethernet' | cut -d: -f1 | head -1", mostra=False)[1]
vm(f"sudo systemd-run -q --collect bash -c 'sleep 3; nmcli dev disconnect {dev}; sleep 25; nmcli dev connect {dev}'", mostra=False)
time.sleep(12); foto("30-cabo-desconectado", 0.3); d = ImageChops.difference(abrir_img("30-base").crop(FAIXA), abrir_img("30-cabo-desconectado").crop(FAIXA)).convert("L").point(lambda v: 255 * (v > 40)).getbbox()
if d:
    p = (FAIXA[0] + (d[0] + d[2]) // 2, 20); mover(*p); time.sleep(2); foto("30-cabo-dica", 0.2); clicar(*p); time.sleep(2); foto("30-cabo-aberto", 0.2); teclas("esc")
log("esperando a rede:", espera_vm()); time.sleep(6); parado(); foto("30-voltou", 0.4)
confere("cabo sem conexão: desenho novo, e volta ao de antes", tem("network-wired-disconnected-symbolic → serra-network-wired-disconnected", n) and igual("30-base", "30-voltou", FAIXA)[0] == 0, "\n".join(sorted(set(tem("networkmanagement", n)))))
# cofres: sempre à vista, sem nenhum aberto → tem de continuar nativo
n = len(simbolos()); sempre(["org.kde.plasma.vault", "org.kde.plasma.manage-inputmethod", "org.kde.plasma.cameraindicator"]); ui(PLASMA, mostra=False); time.sleep(18); fixar(); parado(); foto("31-sempre", 0.5)
log("sempre à vista:", "\n".join(sorted(set(tem("vault", n) + tem("inputmethod", n) + tem("camera", n)))))
confere("cofre sem nenhum aberto continua nativo", not tem("→ serra-vault", n), tem("vault", n))
# teclado virtual do Plasma, se a VM conseguir instalá-lo
r = vm("sudo pacman -S --noconfirm --needed plasma-keyboard 2>&1 | tail -n 2; ls /usr/share/applications | grep -i keyboard", 200)[1]
ent = next((x for x in r.split() if x.endswith(".desktop") and "keyboard" in x and "kcm" not in x), "")
if ent:
    ui(f"kwriteconfig6 --file kwinrc --group Wayland --key InputMethod /usr/share/applications/{ent}; kwriteconfig6 --file kwinrc --group Wayland --key VirtualKeyboardEnabled --type bool true"); novo_login(); parado(); foto("32-teclado", 0.5)
    log("teclado:", "\n".join(sorted(set(tem("inputmethod", 0)))), vm("busctl --user introspect org.kde.KWin /VirtualKeyboard org.kde.kwin.VirtualKeyboard --no-pager | grep property", mostra=False)[1])
    for m in (0, 1, 2):
        ui(f"kwriteconfig6 --file kwinrc --group Wayland --key VirtualKeyboardMode --notify {m}; busctl --user set-property org.kde.KWin /VirtualKeyboard org.kde.kwin.VirtualKeyboard mode i {m}"); time.sleep(3); foto(f"32-teclado-modo{m}", 0.3)
    ui("busctl --user call org.kde.KWin /VirtualKeyboard org.kde.kwin.VirtualKeyboard forceActivate"); time.sleep(4); foto("32-teclado-visivel", 0.3)
    log("teclado:", "\n".join(sorted(set(tem("inputmethod", 0)))))

log("######## 3b. amostra isolada (simulação)")
vm("curl -fsSO http://10.0.2.2:8099/amostra.qml; ls /usr/lib/qt6/bin/qml /usr/bin/qml6")
for e in ("1", "1.5"):
    abrir(f"--setenv=ESCALA={e} --setenv=QT_QUICK_CONTROLS_STYLE=org.kde.desktop bash -c 'exec $(command -v qml6 || echo /usr/lib/qt6/bin/qml) /home/teste/amostra.qml -- {e}'"); time.sleep(7); janela("Amostra", f"w.frameGeometry = {G('200, 200, 1500, 560')}; workspace.activeWindow = w;"); parado(); foto(f"40-amostra-{e}", 0.5); janela("Amostra", "w.closeWindow();"); time.sleep(2)
s = vm("journalctl --user -b --no-pager -o cat | grep 'AMOSTRA' | sort -u")[1]
ruins = [x for x in s.splitlines() if "ERRADO" in x]
confere("amostra: cada estado com o desenho previsto ou o nativo", "AMOSTRA" in s and not ruins, "\n".join(ruins) or f"{len(s.splitlines())} linhas")
erros("sem prova")

log("######## 2c. perfil sem o Pure Glass")
r = ui("serraos-pure-glass desativar", 60)[1]; time.sleep(18); antigos("pure-glass"); novo_login(); guardar("p-antes"); parado(); foto("50-antes", 0.5)
candidata(); novo_login(); guardar("p-depois"); parado(); foto("50-depois", 0.5); d = compara("p-antes", "p-depois")
confere("perfil sem Pure Glass: o layout não muda", d == "" and vm(f"grep -c org.serraos.controle {APP}", mostra=False)[1] == "0", d)
r = ui("serraos-pure-glass central ativar", 60)[1]; confere("e a Central não entra sem ele", "precisa do Pure Glass ativo" in r, r)
fim()
