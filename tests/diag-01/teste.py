#!/usr/bin/env python3
"""Diagnóstico 01: painéis do topo, avisos e OSD. Só observação e provas descartáveis, só na VM, com dados de teste."""
import os, sys, traceback
A = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(A, "..", "min-08", "candidata.py"); FD = open(C).read()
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
    ui("wl-copy 'Roteiro da Mantiqueira'; wl-copy 'https://exemplo.test/serra'"); fx(pag(*A), 14) if False else abrir_haruna("/home/teste/oceano/1-Oceano.webm"); longe()
    ui("notify-send -a Dolphin -i folder 'Arquivos' 'Cópia de teste concluída'; notify-send -a 'Teste' 'Aviso de teste' 'Texto do aviso'"); time.sleep(8)
def nativos(): album("1-nativo", mede=True); cmd("estado", espera=1.6); F("1-nativo-grade", DIR); cmd("fundos"); cmd("tamanho"); fecha(); vm("awk '/^\\[/{g=$0} /^popup(Width|Height)=/{print g, $0}' " + APP); clicar(40, 20); time.sleep(1.5); F("1-nativo-clima", (0, 0, 860, 700)); cmd("janelas", espera=1.2); teclas("esc"); longe()
def moldura(): album("2-moldura", P[:9], antes=lambda: (cmd("vestir", mostra=False), time.sleep(0.6))); cmd("estado", espera=1.6); F("2-moldura-grade", DIR); cmd("despir"); time.sleep(0.6); cmd("abrir", P[1][1], espera=1.6); F("2-despida-volume", DIR); confere("tirar a moldura devolve o desenho nativo", igual("1-nativo-volume", "2-despida-volume", (300, 60, 700, 300), 24)[0] < 400, igual("1-nativo-volume", "2-despida-volume", (300, 60, 700, 300), 24))
def estilo_(liga): ui(f"kwriteconfig6 --file plasmarc --group Theme --key name --notify {'sonda-vidro' if liga else '--delete'}", mostra=False); reabrir()
def estilo_on(): estilo_(True); cenario_(); album("3-estilo"); cmd("estado", espera=1.6); F("3-estilo-grade", DIR); fecha(); clicar(40, 20); time.sleep(1.5); F("3-estilo-clima", (0, 0, 860, 700)); teclas("esc"); longe()
def altura():
    cmd("abrir", P[3][1], espera=1.6); cmd("tamanho"); cmd("altura", 300, espera=1.2); F("4-altura-300", DIR); cmd("tamanho"); cmd("abrir", P[1][1], espera=1.6); r = cmd("tamanho"); F("4-altura-outro-painel", DIR); fecha(); time.sleep(1)
    vm("awk '/^\\[/{g=$0} /^popup(Width|Height)=/{print g, $0}' " + APP); cmd("abrir", P[1][1], espera=1.6); cmd("tamanho"); log("a altura mexida por código ficou gravada como se fosse escolha do usuário?")
def midia():
    cmd("quem", P[0][1]); cmd("trocar"); cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); confere("com o painel já criado, trocar não tem efeito (esperado pela leitura do código)", "midia-da-sonda" not in r, r); fecha()
    script(NAS % 'w.writeConfig("midiaCedo", true);'); reabrir(); cenario_(); r = cmd("quem", P[0][1]); vm("journalctl --user -b --no-pager -o cat | grep -E 'SONDA (troca|bandeja|mídia)' | tail -n 5")
    cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); F("5-midia-nossa", DIR); confere("conteúdo do SerraOS hospedado pela bandeja nativa", "midia-da-sonda" in r, r)
    a = tocando(); im = cmd("tamanho"); x, y = [float(v) for v in im.split(" em ")[1].split(" ")[0].split(",")]; w = float(im.split("×")[0]); clicar(int(x + w / 2), int(y + 330)); time.sleep(1); log("tocando antes e depois do nosso botão:", a, tocando()); vm("journalctl --user -b --no-pager -o cat | grep 'botão nosso' | tail -n 1")
    F("5-midia-nossa-depois", DIR); cmd("abrir", P[1][1], espera=1.4); F("5-volta-ao-volume", DIR); teclas("esc"); time.sleep(0.8); confere("Esc fecha", "visível false" in cmd("tamanho"))
    script(NAS % 'w.writeConfig("midiaCedo", false);'); reabrir(); cmd("abrir", P[0][1], espera=1.6); r = cmd("quem", P[0][1]); confere("sem a troca, o painel nativo volta", "midia-da-sonda" not in r, r); fecha()
AV = (1700, 40, 2560, 1040)
def enviar(): vm("systemd-run --user --collect -q bash -c \"notify-send -a 'Mensagens' -i firefox -A abrir=Abrir -A calar=Silenciar 'Mãe' 'Mensagem de voz de teste, com um texto um pouco mais longo para quebrar linha' > /tmp/resposta.txt\"", mostra=False); time.sleep(0.6); ui("notify-send -a Teste 'Só texto' 'Um aviso sem imagem'", mostra=False); time.sleep(0.9)
def avisos():
    longe(); enviar(); F("6-aviso-nativo", AV); cmd("avisos"); cmd("globais"); cmd("janelas", espera=1); time.sleep(8)
    ui("notify-send -a Teste -u critical 'Crítico' 'Aviso crítico de teste'"); time.sleep(1); F("6-aviso-critico", AV); cmd("avisos"); cmd("vestirClasse", "NotificationWindow"); time.sleep(0.5); F("6-aviso-critico-moldura", AV); ui("busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $(($(date +%s)%2)) || true", mostra=False)
    ui("spectacle -b -f -o /home/teste/Captura_de_teste.png"); time.sleep(3); F("6-aviso-spectacle", AV); cmd("avisos")
    time.sleep(12); enviar(); cmd("avisoNosso"); time.sleep(0.5); F("6-aviso-nosso", AV); r = cmd("avisos"); time.sleep(0.2)
    ls_ = [l for l in r.splitlines() if "Mensagens" in l]
    if ls_:
        x, y = [int(float(v)) for v in ls_[0].split(" em ")[1].split(" vis")[0].split(",")]; mover(x + 200, y + 40); time.sleep(9); r2 = cmd("avisos"); confere("com o ponteiro em cima, o nosso conteúdo também segura o aviso", "Mensagens" in r2, r2[:200]); F("6-aviso-nosso-segurado", AV)
        clicar(x + 60, y + 108); time.sleep(1.2); s = vm("cat /tmp/resposta.txt")[1]; confere("a ação do nosso botão chega ao aplicativo de origem", s.strip() == "abrir", s)
    cmd("globais", 11, 366); enviar(); F("6-aviso-espaco-11", AV); cmd("avisos"); time.sleep(9)
def firefox_():
    vm("for p in ff; do cat >> ~/$p/user.js <<'J'\nuser_pref(\"permissions.default.desktop-notification\", 1);\nuser_pref(\"dom.securecontext.allowlist\", \"10.0.2.2\");\nuser_pref(\"dom.webnotifications.allowinsecure\", true);\nJ\ndone", mostra=False)
    vm("systemd-run --user --collect -q --unit=escuta bash -c \"dbus-monitor --session \\\"interface='org.freedesktop.Notifications'\\\" > /tmp/nota.txt\"", mostra=False); longe()
    fx("http://10.0.2.2:8099/aviso.html", 12); F("6-aviso-firefox", AV); cmd("avisos"); vm("systemctl --user stop escuta; grep -A60 'member=Notify' /tmp/nota.txt | grep -E 'string|int32|variant' | grep -v 'array of' | cut -c1-120 | head -50; grep -c 'member=Notify' /tmp/nota.txt"); fx_fim()
def copia_():
    exec(open(os.path.join(A, "..", "r07-3", "copia.py")).read(), globals()); copiar(); time.sleep(4); F("6-aviso-copia", AV); cmd("avisos"); cmd("vestirClasse", "NotificationWindow"); F("6-aviso-copia-moldura", AV); time.sleep(4); r = cmd("avisos"); esperar_copia(); time.sleep(2); F("6-aviso-copia-fim", AV); vm("pkill dolphin; pkill dolphin", mostra=False)
OS = (900, 800, 1660, 1100)
def osd(m, *a): return ui("busctl --user call org.kde.plasmashell /org/kde/osdService org.kde.osdService " + m + " " + " ".join(str(x) for x in a), mostra=False)
def indicadores():
    longe(); log("antes do primeiro uso:", cmd("osd"))
    for nome, a in (("50", ("volumeChanged", "i", 50)), ("0", ("volumeChanged", "i", 0)), ("100", ("volumeChanged", "i", 100)), ("120", ("volumeChanged", "ii", 120, 150)), ("mic40", ("microphoneVolumeChanged", "i", 40)), ("mic0", ("microphoneVolumeChanged", "i", 0)), ("brilho", ("screenBrightnessChanged", "issi\\(iiii\\)", 75, "Virtual-1", "Tela-de-teste", 0, 0, 0, 0, 0))):
        osd(*a); time.sleep(0.35); F(f"7-osd-{nome}", OS, 0.05); cmd("osd", espera=0.3); time.sleep(2.2)
    vm("wpctl get-volume @DEFAULT_AUDIO_SINK@; pactl list short sinks")
    for t in ("volumeup", "volumedown", "audiomute", "audiomute"): teclas(t); time.sleep(0.4); F(f"7-tecla-{t}", OS, 0.05); cmd("osd", espera=0.3); time.sleep(2.2)
    vm("wpctl get-volume @DEFAULT_AUDIO_SINK@; pactl set-sink-volume @DEFAULT_SINK@ 0%", mostra=True); teclas("volumedown"); time.sleep(0.4); cmd("osd", espera=0.3); som(); time.sleep(2)
    osd("volumeChanged", "i", 50); time.sleep(0.3); r = cmd("osdNosso", espera=0.4); time.sleep(2.5)
    for k in range(45, 60): osd("volumeChanged", "i", k)
    F("7-osd-nosso", OS, 0.1); r = cmd("osd", espera=0.3); confere("ajustes rápidos usam uma janela só", r.count("×") == 1 and "valor 59" in r, r); cmd("janelas", espera=1); time.sleep(2)
    osd("volumeChanged", "i", 0); time.sleep(0.3); F("7-osd-nosso-mudo", OS, 0.05); time.sleep(2)
def desligado():
    ui("kwriteconfig6 --file plasmashellrc --group OSD --key Enabled --type bool false", mostra=False); reabrir(); vm("systemd-run --user --collect -q --unit=escuta2 bash -c \"dbus-monitor --session \\\"interface='org.kde.osdService',type='signal'\\\" > /tmp/osd.txt\"", mostra=False); time.sleep(1); osd("volumeChanged", "i", 50); time.sleep(1); a = vm("grep -c osdProgress /tmp/osd.txt")[1]
    ui("kwriteconfig6 --file plasmashellrc --group OSD --key Enabled --delete", mostra=False); reabrir(); osd("volumeChanged", "i", 50); time.sleep(1); b = vm("grep -c osdProgress /tmp/osd.txt")[1]; vm("systemctl --user stop escuta2", mostra=False); log("sinal osdProgress com o OSD nativo desligado e ligado:", a, b)
def volta():
    script('panels().forEach(function (p) { p.widgets().forEach(function (w) { if (w.type === "org.serraos.sonda") w.remove(); }); });'); vm("rm -rf ~/.local/share/plasma/desktoptheme/sonda-vidro ~/.local/share/plasma/plasmoids/org.serraos.sonda; sudo rm -rf /usr/lib/qt6/qml/org/serraos/olheiro; pkill haruna", mostra=False); time.sleep(4); novo_login(); guardar("volta"); d = compara("antes", "volta"); log("diferenças depois de tudo retirado:", d)
for n, f in (("inventário", inventario), ("cenário", cenario_), ("1. nativos", nativos), ("2. só a moldura", moldura), ("6. avisos", avisos), ("6b. Firefox", firefox_), ("6c. cópia", copia_), ("7. OSD", indicadores), ("3. só o estilo", estilo_on), ("6d. avisos com o estilo", lambda: (enviar(), F("3-estilo-aviso", AV), osd("volumeChanged", "i", 50), time.sleep(0.35), F("3-estilo-osd", OS, 0.05))), ("4. altura", altura), ("5. mídia nossa", midia), ("volta do estilo", lambda: estilo_(False)), ("7b. OSD desligado", desligado), ("8. volta", volta)): parte(n, f)
vm("journalctl --user -b --no-pager -o cat | grep -iE 'sonda|olheiro' | grep -iE 'error|cannot|undefined|ERRO' | sort | uniq -c | head -20"); fim()
