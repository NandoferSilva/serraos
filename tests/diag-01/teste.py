#!/usr/bin/env python3
"""Diagnóstico 01: painéis do topo, avisos e OSD. Só observação e provas descartáveis, só na VM, com dados de teste."""
import os, sys, traceback
AQD = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQD, "..", "min-08", "candidata.py"); FD = open(C).read()
exec(compile(FD[:FD.index("\npreparar(com_prova=False)")], C, "exec"))
N = [0]
def script(js): return vm("cat > /tmp/s.js <<'J'\n" + js + "\nJ\nexport XDG_RUNTIME_DIR=/run/user/$(id -u); dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript \"string:$(cat /tmp/s.js)\"", mostra=False)[1]
NAS = 'panels().forEach(function (p) { p.widgets().forEach(function (w) { if (w.type === "org.serraos.sonda") { w.currentConfigGroup = ["General"]; %s } }); });'
def cmd(v, a="", b="", espera=0.8, mostra=True):
    N[0] += 1; n = N[0]; script(NAS % f'w.writeConfig("comando", "{n};{v};{a};{b}");'); time.sleep(espera)
    r = vm(f"journalctl --user -b --no-pager -o cat | sed -n '/SONDA #{n} /,/^[^ ]*SONDA #{n+1} /p' | head -80", mostra=False)[1]; r = r.split("→", 1)[-1].strip()
    if mostra: log(f"[sonda {v} {a} {b}]", r)
    return r
def parte(nome, f):
    log("########", nome)
    try: f()
    except Exception: log("QUEBROU", traceback.format_exc()[-1500:]); confere(f"trecho: {nome}", False)
    try: cmd("fechar", mostra=False); longe()
    except Exception: log("QUEBROU ao fechar")
def reabrir(): ui(PLASMA, mostra=False); time.sleep(20); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1)
DIR = (1700, 0, 2560, 1040)
P = [("midia", "org.kde.plasma.mediacontroller"), ("volume", "org.kde.plasma.volume"), ("redes", "org.kde.plasma.networkmanagement"), ("bluetooth", "org.kde.plasma.bluetooth"), ("brilho", "org.kde.plasma.brightness"), ("area", "org.kde.plasma.clipboard"), ("avisos", "org.kde.plasma.notifications"),
     ("discos", "org.kde.plasma.devicenotifier"), ("bateria", "org.kde.plasma.battery"), ("impressoras", "org.kde.plasma.printmanager"), ("tela", "org.kde.kscreen"), ("cofres", "org.kde.plasma.vault"), ("clima-bandeja", "org.kde.plasma.weather"), ("camera", "org.kde.plasma.cameraindicator"), ("teclas", "org.kde.plasma.keyboardindicator"), ("permanencia", "org.kde.plasma.dwellclicker")]
def album(pre, lista=P, antes=None, mede=False):
    for nome, i in lista:
        r = cmd("abrir", i, espera=1.6, mostra=False)
        if "true" not in r: log(pre, nome, "→ não abriu:", r); continue
        if antes: antes()
        F(f"{pre}-{nome}", DIR)
        if mede: log(pre, nome, "tamanho", cmd("tamanho", mostra=False), "· fundos", cmd("fundos", mostra=False))
def fecha(): cmd("fechar", mostra=False); longe()

preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
vm("cd ~ && curl -fsSO http://10.0.2.2:8099/serraos-pure-glass-0.7.5-1-x86_64.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-pure-glass-0.7.5-1-x86_64.pkg.tar.zst 2>&1 | tail -n 1")
ui("serraos-pure-glass miniaturas ativar", 60); time.sleep(16); guardar("antes"); fx_preparar()
vm("mkdir -p ~/oceano; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o ~/oceano/1-Oceano.webm; cd /tmp && curl -fsS http://10.0.2.2:8099/diag.tar | tar x && sudo cp -r /tmp/diag/qml/* /usr/lib/qt6/qml/ && mkdir -p ~/.local/share/plasma/plasmoids ~/.local/share/plasma/desktoptheme && cp -r /tmp/diag/sonda ~/.local/share/plasma/plasmoids/org.serraos.sonda && cp -r /tmp/diag/estilo ~/.local/share/plasma/desktoptheme/sonda-vidro; ls -R /usr/lib/qt6/qml/org/serraos/olheiro | head")
novo_login(); som(); script('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda"); });'); time.sleep(6)

def inventario():
    vm("pacman -Q plasma-workspace plasma-desktop libplasma kwin plasma-pa plasma-nm bluedevil powerdevil kdeplasma-addons plasma-vault print-manager kscreen qt6-base qt6-declarative qt6-wayland frameworkproject 2>/dev/null; pacman -Q ksvg kirigami kwindowsystem firefox spectacle kclock merkuro 2>&1")
    vm("ls /usr/lib/qt6/plugins/plasma/applets | sed 's/.so$//' | tr '\\n' ' '; echo; ls /usr/share/plasma/plasmoids")
    vm("for f in /usr/lib/qt6/plugins/plasma/applets/*.so /usr/share/plasma/plasmoids/*/metadata.json; do n=$(strings -e l $f 2>/dev/null | head -0; strings $f | grep -c 'X-Plasma-NotificationArea'); [ $n -gt 0 ] && basename $(echo $f | sed 's|/metadata.json||') .so; done | tr '\\n' ' '")
    vm("awk '/^\\[/{g=$0} /^(extraItems|knownItems|hiddenItems|shownItems|disabledStatusNotifiers|popupWidth|popupHeight|pin)=/{print g, $0}' " + APP); cmd("itens", espera=1.5); cmd("janelas", espera=1.5)
def cenario_():
    [ui(f"busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper setClipboardContents s '{x}'", mostra=False) for x in ('Roteiro da Mantiqueira', 'https://exemplo.test/serra')]; fx(pag(*A), 14) if False else abrir_haruna("/home/teste/oceano/1-Oceano.webm"); longe()
    ui("notify-send -a Dolphin -i folder 'Arquivos' 'Cópia de teste concluída'; notify-send -a 'Teste' 'Aviso de teste' 'Texto do aviso'"); time.sleep(8)
def nativos(): album("1-nativo", mede=True); cmd("estado", espera=1.6); F("1-nativo-grade", DIR); cmd("fundos"); cmd("tamanho"); fecha(); vm("awk '/^\\[/{g=$0} /^popup(Width|Height)=/{print g, $0}' " + APP); clicar(40, 20); time.sleep(1.5); F("1-nativo-clima", (0, 0, 860, 700)); cmd("janelas", espera=1.2); teclas("esc"); longe()
def moldura(): album("2-moldura", P[:9], antes=lambda: (cmd("vestir", mostra=False), time.sleep(0.6))); cmd("estado", espera=1.6); F("2-moldura-grade", DIR); cmd("despir"); time.sleep(0.6); cmd("abrir", P[1][1], espera=1.6); F("2-despida-volume", DIR); confere("tirar a moldura devolve o desenho nativo", igual("1-nativo-volume", "2-despida-volume", (300, 60, 700, 300), 24)[0] < 400, igual("1-nativo-volume", "2-despida-volume", (300, 60, 700, 300), 24))
def estilo_(liga): ui(f"kwriteconfig6 --file plasmarc --group Theme --key name --notify {'sonda-vidro' if liga else '--delete'}", mostra=False); reabrir()
def estilo_on(): estilo_(True); cenario_(); album("3-estilo"); cmd("estado", espera=1.6); F("3-estilo-grade", DIR); fecha(); clicar(40, 20); time.sleep(1.5); F("3-estilo-clima", (0, 0, 860, 700)); teclas("esc"); longe()
def altura():
    cmd("abrir", P[1][1], espera=1.6); cmd("tamanho"); cmd("altura", 300, espera=1.2); cmd("tamanho"); cmd("abrir", P[4][1], espera=1.6); cmd("tamanho"); F("4-altura-outro-painel", DIR); fecha(); time.sleep(1)
    vm("awk '/^\\[/{g=$0} /^popup(Width|Height)=/{print g, $0}' " + APP); cmd("altura", 432, espera=1); cmd("abrir", P[1][1], espera=1.6); cmd("altura", 432, espera=1); fecha()
def midia():
    cmd("quem", P[0][1]); cmd("trocar"); cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); confere("com o painel já criado, trocar não tem efeito (esperado pela leitura do código)", "midia-da-sonda" not in r, r); fecha()
    script(NAS % 'w.writeConfig("midiaCedo", true);'); reabrir(); vm('pkill haruna', mostra=False); time.sleep(3); cenario_(); r = cmd("quem", P[0][1]); vm("journalctl --user -b --no-pager -o cat | grep -E 'SONDA (troca|bandeja|mídia)' | tail -n 5")
    cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); F("5-midia-nossa", DIR); confere("conteúdo do SerraOS hospedado pela bandeja nativa", "midia-da-sonda" in r, r)
    a = tocando(); x, y = [int(float(v)) for v in cmd("botao").split()[0].split(",")]; clicar(x, y); time.sleep(1.2); b = tocando(); confere("o nosso botão comanda o tocador pelo miniaplicativo nativo", a != b, f"{a} {b}"); clicar(x, y); time.sleep(1); confere("e o painel continua aberto", "visível true" in cmd("tamanho"))
    vm("pkill haruna", mostra=False); time.sleep(12); log("tocador fechado:", cmd("quem", P[0][1])); fecha(); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); time.sleep(3); log("tocador de volta, sem reaplicar a troca:", cmd("quem", P[0][1])); cmd("abrir", P[0][1], espera=1.6)
    F("5-midia-nossa-depois", DIR); cmd("abrir", P[1][1], espera=1.4); F("5-volta-ao-volume", DIR); teclas("esc"); time.sleep(0.8); confere("Esc fecha", "visível false" in cmd("tamanho"))
    script(NAS % 'w.writeConfig("midiaCedo", false);'); reabrir(); cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); confere("sem a troca, o painel nativo volta", "midia-da-sonda" not in r, r); fecha()
AV = (1960, 860, 2560, 1440)
def enviar(): vm("systemd-run --user --collect -q bash -c \"notify-send -a 'Mensagens' -i firefox -A abrir=Abrir -A calar=Silenciar 'Mãe' 'Mensagem de voz de teste, com um texto um pouco mais longo para quebrar linha' > /tmp/resposta.txt\"", mostra=False); time.sleep(0.6); ui("notify-send -a Teste 'Só texto' 'Um aviso sem imagem'", mostra=False); time.sleep(0.9)
def onde(app):
    for l in cmd("avisos", espera=0.4).splitlines():
        if f"| {app} |" in l: x, y = [int(float(v)) for v in l.split(" em ")[1].split(" vis")[0].split(",")]; w, h = [int(v) for v in l.split(" em ")[0].strip().split("×")]; return x, y, w, h
def mandar(t=20000): vm(f"rm -f /tmp/resposta.txt; systemd-run --user --collect -q bash -c \"notify-send -t {t} -a 'Mensagens' -i firefox -A abrir=Abrir -A calar=Silenciar 'Remetente' 'Mensagem de voz de teste, com um texto um pouco mais longo para quebrar linha' > /tmp/resposta.txt\"", mostra=False); time.sleep(0.8)
def limpar(): ui("for i in $(seq 1 60); do busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $i >/dev/null 2>&1; done", mostra=False); time.sleep(0.6)
def avisos():
    longe(); limpar(); enviar(); foto("6-nativo", 0); recortar("6-nativo", AV); cmd("avisos"); limpar()
    mandar(); cmd("avisoNosso"); time.sleep(0.4); F("6-nosso", AV); p = onde("Mensagens"); mover(p[0] + 200, p[1] + 40); time.sleep(1); clicar(p[0] + 60, p[1] + 106); time.sleep(1.5); s = vm("cat /tmp/resposta.txt")[1]; confere("a ação do nosso botão chega ao aplicativo de origem", s.strip() == "abrir", s); confere("e o aviso se fecha", onde("Mensagens") is None)
    longe(); limpar(); mandar(6000); cmd("avisoNosso", espera=0.4); p = onde("Mensagens"); mover(p[0] + 200, p[1] + 40); time.sleep(9); confere("com o ponteiro em cima, o aviso não expira", onde("Mensagens") is not None); longe(); time.sleep(8); confere("e expira depois que o ponteiro sai", onde("Mensagens") is None)
    limpar(); mandar(); cmd("avisoNosso", espera=0.4); p = onde("Mensagens"); clicar(p[0] + p[2] - 26, p[1] + 16); time.sleep(1.2); confere("o nosso fechar fecha", onde("Mensagens") is None); longe()
    limpar(); ui("notify-send -a Teste -u critical 'Crítico' 'Aviso crítico de teste'", mostra=False); time.sleep(1); F("6-critico", AV); limpar()
    cmd("globais", 11, 366); enviar(); F("6-espaco-11", AV, 0); cmd("avisos"); time.sleep(7); limpar()
def firefox_():
    vm("for p in ff; do cat >> ~/$p/user.js <<'J'\nuser_pref(\"permissions.default.desktop-notification\", 1);\nuser_pref(\"dom.securecontext.allowlist\", \"10.0.2.2\");\nJ\ndone", mostra=False); longe()
    abrir("firefox --profile /home/teste/ff --new-window 'http://10.0.2.2:8099/aviso.html'"); r = ""
    for _ in range(25):
        r = cmd("avisos", espera=0.3, mostra=False)
        if "Firefox" in r: break
    F("6-firefox", AV, 0); log(r); cmd("vestirClasse", "NotificationWindow"); F("6-firefox-moldura", AV, 0.2); fx_fim(); limpar()
def spectacle_():
    longe(); limpar(); vm("mkdir -p ~/Imagens; rm -f ~/Captura_de_teste.png"); teclas("meta_l+shift+print"); r = ""
    for k in range(14):
        r = cmd("avisos", espera=0.6, mostra=False)
        if "Spectacle" in r: break
        if k == 5: abrir("spectacle -b -f -d 200")
    log(k, r); vm("ls -R ~/Imagens | head; ls ~/*.png; journalctl --user -b --no-pager -o cat | grep -i spectacle | tail -n 5"); F("6-spectacle", AV, 0); cmd("vestirClasse", "NotificationWindow"); F("6-spectacle-moldura", AV, 0.2); limpar()
def bluetooth_():
    vm("curl -fsS http://10.0.2.2:8099/bluez_falso.py -o ~/bluez_falso.py; sudo pacman -S --noconfirm --needed python-dbus python-gobject 2>&1 | tail -n 1; sudo systemctl stop bluetooth; sudo systemctl mask --now bluetooth; sudo systemd-run --collect -q --unit=bluezfalso python3 /home/teste/bluez_falso.py; sleep 4; systemctl is-active bluezfalso", 200)
    reabrir(); cmd("abrir", P[3][1], espera=2); F("8-bluetooth-nativo", DIR); cmd("fundos"); cmd("tamanho"); estilo_(True); cmd("abrir", P[3][1], espera=2); F("8-bluetooth-estilo", DIR); cmd("afastar", 4, 15, espera=1.2); cmd("altura", 300, espera=1.2); F("8-bluetooth-300-afastado", DIR); cmd("tamanho"); fecha(); cmd("abrir", P[3][1], espera=1.6); cmd("tamanho"); F("8-bluetooth-reaberto", DIR)
def copia_():
    exec(open(os.path.join(AQD, "..", "r07-3", "copia.py")).read(), globals()); copiar(); time.sleep(4); F("6-aviso-copia", AV); cmd("avisos"); cmd("vestirClasse", "NotificationWindow"); F("6-aviso-copia-moldura", AV); time.sleep(4); r = cmd("avisos"); esperar_copia(); time.sleep(2); F("6-aviso-copia-fim", AV); vm("pkill dolphin; pkill dolphin", mostra=False)
OS = (900, 800, 1660, 1100)
def osd(m, *a): return ui("busctl --user call org.kde.plasmashell /org/kde/osdService org.kde.osdService " + m + " " + " ".join(str(x) for x in a), mostra=False)
def indicadores():
    longe(); log("antes do primeiro uso:", cmd("osd"))
    for nome, a in (("50", ("volumeChanged", "i", 50)), ("0", ("volumeChanged", "i", 0)), ("100", ("volumeChanged", "i", 100)), ("120", ("volumeChanged", "ii", 120, 150)), ("mic40", ("microphoneVolumeChanged", "i", 40)), ("mic0", ("microphoneVolumeChanged", "i", 0)), ("brilho", ("screenBrightnessChanged", "issi\\(iiii\\)", 75, "Virtual-1", "Tela-de-teste", 0, 0, 0, 0, 0))):
        osd(*a); time.sleep(0.35); F(f"7-osd-{nome}", OS, 0.05); cmd("osd", espera=0.3); time.sleep(2.2)
    vm("wpctl get-volume @DEFAULT_AUDIO_SINK@; pactl list short sinks")
    for k_, t in enumerate(("volumeup", "volumedown", "audiomute", "audiomute")): teclas(t); time.sleep(0.4); F(f"7-tecla-{k_}-{t}", OS, 0.05); cmd("osd", espera=0.3); time.sleep(2.2)
    vm("wpctl get-volume @DEFAULT_AUDIO_SINK@; pactl set-sink-volume @DEFAULT_SINK@ 0%", mostra=True); teclas("volumedown"); time.sleep(0.4); cmd("osd", espera=0.3); som(); time.sleep(2)
    osd("volumeChanged", "i", 50); time.sleep(0.3); r = cmd("osdNosso", espera=0.4); time.sleep(2.5)
    for k in range(45, 60): osd("volumeChanged", "i", k)
    F("7-osd-nosso", OS, 0.1); r = cmd("osd", espera=0.3); confere("ajustes rápidos usam uma janela só", r.count("×") == 1 and "valor 59" in r, r); cmd("janelas", espera=1); time.sleep(2)
    osd("volumeChanged", "i", 0); time.sleep(0.3); F("7-osd-nosso-mudo", OS, 0.05); time.sleep(2)
def desligado():
    ui("kwriteconfig6 --file plasmarc --group OSD --key Enabled --type bool false", mostra=False); reabrir(); vm("systemd-run --user --collect -q --unit=escuta2 bash -c \"dbus-monitor --session \\\"interface='org.kde.osdService',type='signal'\\\" > /tmp/osd.txt\"", mostra=False); time.sleep(1); osd("volumeChanged", "i", 50); time.sleep(1); a = vm("grep -c osdProgress /tmp/osd.txt")[1]
    ui("kwriteconfig6 --file plasmarc --group OSD --key Enabled --delete", mostra=False); reabrir(); osd("volumeChanged", "i", 50); time.sleep(1); b = vm("grep -c osdProgress /tmp/osd.txt")[1]; vm("systemctl --user stop escuta2", mostra=False); log("sinal osdProgress com o OSD nativo desligado e ligado:", a, b)
def volta():
    script('panels().forEach(function (p) { p.widgets().forEach(function (w) { if (w.type === "org.serraos.sonda") w.remove(); }); });'); vm("rm -rf ~/.local/share/plasma/desktoptheme/sonda-vidro ~/.local/share/plasma/plasmoids/org.serraos.sonda; sudo rm -rf /usr/lib/qt6/qml/org/serraos/olheiro; pkill haruna", mostra=False); time.sleep(4); novo_login(); guardar("volta"); d = compara("antes", "volta"); log("diferenças depois de tudo retirado:", d)
cmd("itens", espera=1.5)
def borda(): estilo_(True); cenario_(); cmd("abrir", P[1][1], espera=1.6); cmd("afastar", 4, 15, espera=1.2); time.sleep(0.5); fecha(); cmd("abrir", P[1][1], espera=1.6); cmd("tamanho"); F("9-volume-afastado", DIR); cmd("abrir", P[4][1], espera=1.6); cmd("tamanho"); F("9-brilho-afastado", DIR)
def hospedada():
    log("antes:", cmd("quem", P[0][1])); cmd("trocar"); cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); F("5-hospedada", DIR); confere("conteúdo do SerraOS hospedado pela bandeja nativa, sem reiniciar", "midia-da-sonda" in r, r)
    x, y = [int(float(v)) for v in cmd("botao").split()[0].split(",")]; a = tocando(); clicar(x, y); time.sleep(1.2); b = tocando(); F("5-hospedada-depois", DIR); clicar(x, y); time.sleep(1.2); c = tocando(); confere("o nosso botão comanda o tocador pelo miniaplicativo nativo", a != b and a == c, f"{a} {b} {c}"); confere("e o painel continua aberto", "visível true" in cmd("tamanho"))
    cmd("abrir", P[1][1], espera=1.4); cmd("abrir", P[0][1], espera=1.4); confere("trocar de painel e voltar mantém o nosso", "midia-da-sonda" in cmd("quem", P[0][1])); teclas("esc"); time.sleep(0.8); confere("Esc fecha", "visível false" in cmd("tamanho"))
    vm("pkill haruna", mostra=False); time.sleep(12); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); time.sleep(3); cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); confere("tocador fechado e reaberto: a troca se perde e precisa ser refeita (esperado)", "midia-da-sonda" not in r, r)
for n, f in (("cenário", cenario_), ("5. mídia hospedada", hospedada), ("9. volta", volta)): parte(n, f)
vm("journalctl --user -b --no-pager -o cat | grep -iE 'sonda|olheiro' | grep -iE 'error|cannot|undefined|ERRO' | sort | uniq -c | head -20"); fim()
