#!/usr/bin/env python3
"""0.7 r2a · etapa 1: Central de Controle só leitura, na VM. As capturas com "sim-" usam dados de teste."""
from comum import *
from PIL import Image, ImageChops

BOTAO = (2510, 20)
FORA = "'^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)'"
APP = "~/.config/plasma-org.kde.plasma.desktop-appletsrc"
CARTAO_X = 2560 - 15 - 374


def diario():
    """linhas do painel no diário (as da sessão atual do plasmashell)"""
    return vm("journalctl --user -b --no-pager -o cat | grep 'serraos-controle:'", mostra=False)[1].splitlines()


def conta():
    d = diario()
    return sum("aberta" in x for x in d), sum("fechada" in x for x in d), sum("acionado" in x for x in d)


def aberta():
    a, f, _ = conta()
    return a > f


def ultima():
    d = [x for x in diario() if "aberta" in x or "fechada" in x]
    return d[-1] if d else ""


def abrir_painel():
    if not aberta():
        clicar(*BOTAO)
        time.sleep(1)
    return aberta()


def fechar_painel():
    if aberta():
        teclas("esc", "esc")
        time.sleep(0.8)
    if aberta():
        clicar(*BOTAO)
        time.sleep(0.8)


def segurar(tecla, tempo):
    k = {"type": "qcode", "data": tecla}
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "key", "data": {"down": True, "key": k}}]}})
    time.sleep(tempo)
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "key", "data": {"down": False, "key": k}}]}})
    time.sleep(0.3)


def arrastar(x0, y0, x1, y1):
    mover(x0, y0)
    time.sleep(0.2)
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}})
    for i in range(1, 11):
        mover(x0 + (x1 - x0) * i // 10, y0 + (y1 - y0) * i // 10)
        time.sleep(0.05)
    time.sleep(0.2)
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}})


def G(g):
    x, y, w, h = [v.strip() for v in g.split(",")]
    return f"Object.assign({{}}, w.frameGeometry, {{x: {x}, y: {y}, width: {w}, height: {h}}})"


def brilho(v):
    ui(f"busctl --user call org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display SetBrightness iu {v} 1", mostra=False)
    time.sleep(1)


def script_kwin(corpo):
    ui("f=$(mktemp); cat > $f.js <<'J'\n" + corpo + "\nJ\n"
       "n=$(busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript s $f.js | awk '{print $2}'); "
       "busctl --user call org.kde.KWin /Scripting/Script$n org.kde.kwin.Script run >/dev/null", mostra=False)
    time.sleep(1)


def janela(filtro, acao):
    script_kwin('for (const w of workspace.windowList()) { if (w.normalWindow && (w.caption + w.resourceClass).indexOf("' + filtro + '") >= 0) { ' + acao + " } }")


def leitura():
    """o que o sistema diz, por fora do painel"""
    return ui("busctl --user get-property org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display Brightness; "
              "wpctl get-volume @DEFAULT_AUDIO_SINK@; busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited; "
              "loginctl show-session $XDG_SESSION_ID -p LockedHint -p Active; cut -d. -f1 /proc/uptime | wc -l; cat /proc/sys/kernel/random/boot_id", mostra=False)[1]


def painel_diz():
    d = [x for x in diario() if "sinal de" in x]
    return d[-1] if d else ""


def nao_perturbe():
    """o mesmo que o atalho global do Plasma (controle nativo)"""
    ui("busctl --user call org.kde.kglobalaccel /component/plasmashell org.kde.kglobalaccel.Component invokeShortcut s 'toggle do not disturb'", mostra=False)
    time.sleep(3.5)


def abrir_img(n):
    return Image.open(f"previa/r07-2-{n}.png").convert("RGB")


def igual(a, b, cx, tol=12):
    d = ImageChops.difference(abrir_img(a).crop(cx), abrir_img(b).crop(cx)).convert("L")
    n = sum(d.histogram()[tol + 1:])
    return n, f"maior diferença {d.getextrema()[1]}, pixels acima de {tol}: {n}"


def fixar():
    for k, v in (("Hora", "20:14"), ("Temperatura", "29")):
        ui(f"kwriteconfig6 --file serraos-topo-livrerc --group Teste --key {k} --notify -- {v}", mostra=False)
    time.sleep(2)


def custo(rotulo):
    vm("p=$(systemctl --user show -p MainPID --value plasma-plasmashell.service); a=$(awk '{print $14+$15}' /proc/$p/stat); sleep 60; b=$(awk '{print $14+$15}' /proc/$p/stat); "
       f"echo \"{rotulo}: $(( (b-a)*10 )) ms de processador em 60 s · $(awk '/^Pss:/{{print int($2/1024)}}' /proc/$p/smaps_rollup) MB (PSS)\"", 100)


TOPO = (0, 0, L, 40)
HORA = (1200, 0, 1360, 40)

preparar()
# a VM não tem placa de som: uma saída virtual do PipeWire dá uma leitura real de volume
vm("pactl load-module module-null-sink sink_name=serra sink_properties=device.description=Alto-falantes; sleep 1; pactl set-default-sink serra; wpctl get-volume @DEFAULT_AUDIO_SINK@")
papel(MANTIQUEIRA)
fixar()
abrir_grupo()
abrir("konsole")
time.sleep(6)
for n, g in (("Fotos-da-serra", "200, 200, 900, 600"), ("Projetos", "260, 260, 900, 600"), ("konsole", "1200, 500, 900, 600")):
    janela(n, f"w.frameGeometry = {G(g)};")
janela("Fotos-da-serra", "workspace.activeWindow = w;")
parado()
foto("00-antes")
vm(f"cp {APP} ~/antes-appletsrc; cp ~/.config/plasmashellrc ~/antes-plasmashellrc; ls -A ~/.config ~/.local/share > ~/antes-ls")
custo("sem a prova")

# ================================================================ 1. ativar
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 5", 300)
r = prova("ativar")[1]
time.sleep(15)
confere("prova ativada", "Prova 0.7 ativa" in r, r)
parado()
foto("01-com-o-botao", 1)
confere("relógio no mesmo lugar com o botão novo", igual("00-antes", "01-com-o-botao", HORA)[0] == 0, igual("00-antes", "01-com-o-botao", HORA)[1])
vm("journalctl --user -b --no-pager -o cat | grep -E 'serraos-controle|org.serraos.controle' | tail -n 20")
janela("Fotos-da-serra", "workspace.activeWindow = w;")
antes_foco = ativa("antes de abrir")
confere("abre com um clique", abrir_painel(), ultima())
foto("02-vm-escuro-real", 1)
ativa("aberta")
leit0 = leitura()
log("leitura do sistema:\n" + leit0)
log("o painel leu:", painel_diz())

# ================================================================ 2. teclado, Esc, foco
fechar_painel()
depois = ativa("depois de fechar com Esc")
confere("Esc fecha e o foco volta ao aplicativo de antes", not aberta() and depois.split("|")[0] == antes_foco.split("|")[0], f"{antes_foco} → {depois}")
a0, f0, _ = conta()
for _ in range(20):
    clicar(*BOTAO); time.sleep(0.45)
    clicar(*BOTAO); time.sleep(0.45)
a1, f1, _ = conta()
confere("20 aberturas e 20 fechamentos pelo botão", (a1 - a0, f1 - f0) == (20, 20), f"{a1 - a0} e {f1 - f0}")
for _ in range(3):
    clicar(*BOTAO)
time.sleep(1)
script_kwin("print('CONTAGEM: ' + workspace.windowList().filter(w => w.caption.indexOf('Central de Controle') >= 0).length);")
r = vm("journalctl --user -b --no-pager -o cat | grep CONTAGEM: | tail -n 1")[1]
confere("nunca mais de uma janela", r.endswith((" 0", " 1")), r)
fechar_painel()

abrir_painel()
for i in range(11):
    teclas("tab")
    if i in (1, 4, 8):
        foto(f"03-foco-tab-{i + 1}", 0.4)
for _ in range(2):
    teclas("shift+tab")
foto("03-foco-shift-tab", 0.4)
fechar_painel()

# Energia: Enter segurado abre a página e não escolhe nada
abrir_painel()
teclas("shift+tab")   # do título para trás: o último item é Energia
foto("04-energia-foco", 0.5)
_, _, c0 = conta()
segurar("ret", 2.0)
time.sleep(0.5)
foto("04-energia", 0.5)
teclas("ret", "spc")
time.sleep(0.5)
_, _, c1 = conta()
confere("Energia: Enter segurado e repetido não escolhe ação", c1 == c0 and aberta(), f"acionamentos {c1 - c0}")
teclas("tab", "tab", "tab")
foto("04-energia-primeira-acao", 0.4)
teclas("ret")
time.sleep(0.5)
foto("04-energia-simulada", 0.2)
teclas("esc")
time.sleep(0.6)
confere("Esc na página volta à principal, sem fechar", aberta())
foto("04-depois-do-esc", 0.4)
teclas("esc")
time.sleep(0.8)
confere("segundo Esc fecha", not aberta())

# aberto pelo teclado (Super+Alt+P leva ao topo)
teclas("meta_l+alt+p")
time.sleep(1)
for i in range(21):
    teclas("tab", pausa=0.15)
foto("05-foco-no-topo", 0.4)
teclas("spc")
time.sleep(1.2)
foto("05-aberta-pelo-teclado", 0.2)
confere("abre pelo teclado (Super+Alt+P, Tab, Espaço)", aberta(), ultima())
teclas("tab", "esc")
time.sleep(0.8)
foto("05-depois-do-esc", 0.2)
confere("aberta pelo teclado: Esc fecha", not aberta(), ativa("depois do Esc"))
teclas("esc")
janela("Fotos-da-serra", "workspace.activeWindow = w;")

# ================================================================ 3. clique fora
CENTRAL = "busctl --user call org.serraos.Central /Central org.serraos.Central Aberta"
clicar(1062, 1400)
time.sleep(1.6)
r = ui(CENTRAL, mostra=False)[1]
foto("06-controle-dock", 0.2)
confere("controle: o clique na Dock, sem a Central de Controle, abre a de Aplicativos", "true" in r, r)
teclas("esc")
time.sleep(1)


def cenario_fora(nome, x, y, verificar=None):
    janela("Fotos-da-serra", "workspace.activeWindow = w;")
    fechar_painel()
    if not abrir_painel():
        confere(f"clique {nome}: abriu", False)
        return
    clicar(x, y)
    time.sleep(1.6)
    foto(f"06-fora-{nome}", 0.2)
    u = ultima()
    s = ativa(f"depois do clique {nome}")
    extra = verificar(s) if verificar else True
    confere(f"clique {nome}: fecha e o clique chega ao destino", not aberta() and extra, f"{u} · {s}")

cenario_fora("em outro aplicativo", 1500, 900, lambda s: "konsole" in s.lower())
cenario_fora("na área de trabalho", 2350, 1000)
cenario_fora("no relógio", 1280, 20)
teclas("esc"); time.sleep(0.8)
cenario_fora("na seta da bandeja", 2482, 20)
teclas("esc"); time.sleep(0.8)
cenario_fora("na Dock", 1062, 1400, lambda s: "true" in ui(CENTRAL, mostra=False)[1])
teclas("esc"); time.sleep(1)
cenario_fora("no Konsole da Dock", 1275, 1400, lambda s: "konsole" in s.lower())
# na sobra da sombra (transparente): o clique tem de chegar à janela de baixo
janela("konsole", f"w.frameGeometry = {G("1500, 300, 900, 700")};")
janela("Fotos-da-serra", "workspace.activeWindow = w;")
abrir_painel()
clicar(CARTAO_X - 20, 330)
time.sleep(1.2)
s = ativa("clique na sobra da sombra")
confere("a sombra não segura cliques", "konsole" in s.lower() and not aberta(), s)
janela("konsole", f"w.frameGeometry = {G("1200, 500, 900, 600")};")

# ================================================================ 4. nada manda comando
janela("Fotos-da-serra", "workspace.activeWindow = w;")
fechar_painel()
l0 = leitura()
_, _, c0 = conta()
abrir_painel()
X = CARTAO_X
for (x, y) in ((X + 328, 44 + 96), (X + 42, 44 + 220)):                      # chave do Não perturbe e mudo (sem Bluetooth)
    clicar(x, y); time.sleep(0.4)
arrastar(X + 262, 44 + 187, X + 60, 44 + 187); time.sleep(0.2)               # brilho
foto("07-arraste-brilho", 0)
time.sleep(1)
arrastar(X + 150, 44 + 244, X + 320, 44 + 244); time.sleep(1)               # volume
clicar(X + 65, 44 + 307); time.sleep(0.5)                                    # bloquear
clicar(X + 300, 44 + 307); time.sleep(0.8)                                   # energia
for i in range(4):
    clicar(X + 187, 44 + 86 + 56 * i); time.sleep(0.5)
foto("07-tudo-acionado", 0.2)
time.sleep(1)
_, _, c1 = conta()
l1 = leitura()
confere("todos os controles acionados e o sistema igual", c1 - c0 >= 8 and l0 == l1, f"{c1 - c0} acionamentos\n{l0}\n---\n{l1}")
vm("journalctl --user -b --no-pager -o cat | grep 'acionado' | tail -n 12")
fechar_painel()

# ================================================================ 5. mudanças de fora, por sinal
abrir_painel()
ui("wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.65; busctl --user call org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display SetBrightness iu 6000 1", mostra=False)
time.sleep(1.5)
p = painel_diz()
confere("volume e brilho mudados por fora aparecem com o painel aberto", "brilho 60" in p and "volume 65" in p, p)
foto("08-mudou-por-fora")
ui("wpctl set-volume @DEFAULT_AUDIO_SINK@ 1.25", mostra=False); time.sleep(1)
foto("08-volume-125")
confere("volume real de 125%", "volume 125" in painel_diz(), painel_diz())
ui("wpctl set-mute @DEFAULT_AUDIO_SINK@ 1; wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.40", mostra=False); time.sleep(1)
foto("08-mudo")
confere("mudo não muda o nível", "volume 40 mudo" in painel_diz(), painel_diz())
ui("wpctl set-mute @DEFAULT_AUDIO_SINK@ 0; busctl --user call org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display SetBrightness iu 10000 1; wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.40", mostra=False)
time.sleep(1)
fechar_painel()

# ================================================================ 6. Não perturbe no topo
parado()
for t in ("escuro", "claro"):
    tema(t)
    parado()
    foto(f"09-np-{t}-1-desligado", 1)
    nao_perturbe()
    log("sistema:", ui("busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited", mostra=False)[1], "·", painel_diz())
    foto(f"09-np-{t}-2-ligado", 1)
    abrir_painel(); foto(f"09-np-{t}-3-ligado-aberta", 1); fechar_painel()
    parado()
    foto(f"09-np-{t}-4-ligado-fechada", 1)
    nao_perturbe()
    foto(f"09-np-{t}-5-desligado", 1)
    n, x = igual(f"09-np-{t}-1-desligado", f"09-np-{t}-5-desligado", TOPO)
    confere(f"Não perturbe {t}: ao desligar, o topo volta exatamente como era", n == 0, x)
    n, x = igual(f"09-np-{t}-1-desligado", f"09-np-{t}-2-ligado", HORA)
    confere(f"Não perturbe {t}: o relógio não se move", n == 0, x)
# a dica do símbolo e os outros estados do sino (aviso não lido), que continuam os do Plasma
tema("escuro")
nao_perturbe()
mover(2275, 20)
foto("09-np-dica", 2.5)
parado()
ui("notify-send -a Teste 'Aviso de teste' 'Chegou com o Não perturbe ligado'", mostra=False)
time.sleep(2)
foto("09-np-aviso-novo-ligado", 1)
nao_perturbe()
time.sleep(8)
foto("09-np-aviso-novo-desligado", 1)
nao_perturbe()
foto("09-np-aviso-novo-religado", 1)
nao_perturbe()
# pedido por um programa (automático), com o painel aberto
tema("escuro")
abrir("kde-inhibit --notifications sleep 14")
time.sleep(3)
abrir_painel(); foto("09-np-automatico", 1)
log("automático:", painel_diz())
time.sleep(13)
confere("Não perturbe pedido por programa: aparece e some", "não perturbe não" in painel_diz(), painel_diz())
foto("09-np-automatico-fim", 0.5)
fechar_painel()

# ================================================================ 7. tela cheia
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow && w.resourceClass.indexOf('konsole') >= 0) { workspace.activeWindow = w; w.fullScreen = true; } }")
time.sleep(2)
foto("10-tela-cheia", 1)
n0 = conta()
clicar(*BOTAO); time.sleep(1)
digitar("teste")
time.sleep(0.5)
foto("10-tela-cheia-clique", 0.5)
confere("tela cheia: o clique no canto não abre a Central e o teclado fica no aplicativo", conta()[0] == n0[0] and not aberta(), ativa("tela cheia"))
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow && w.resourceClass.indexOf('konsole') >= 0) { w.fullScreen = false; } }")
time.sleep(1.5)
abrir_painel()
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow && w.resourceClass.indexOf('konsole') >= 0) { workspace.activeWindow = w; w.fullScreen = true; } }")
time.sleep(2)
foto("10-tela-cheia-com-a-central-aberta", 0.5)
confere("tela cheia com a Central aberta: ela fecha", not aberta(), ultima())
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow && w.resourceClass.indexOf('konsole') >= 0) { w.fullScreen = false; } }")
time.sleep(1.5)

# ================================================================ 8. temas, níveis, sólido e cenários de teste
janela("Fotos-da-serra", "workspace.activeWindow = w;")
abrir_painel()
tema("claro")
foto("11-tema-trocado-com-a-janela-aberta", 0.5)
confere("troca de tema com a Central aberta: continua aberta", aberta(), ultima())
fechar_painel()
abrir_painel(); foto("11-vm-claro-real", 1); fechar_painel()
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow) w.minimized = true; }")
for t in ("escuro", "claro"):
    tema(t)
    for c in ("pc", "sem-bluetooth", "minimo", "volume-125", "nao-perturbe", "wifi", "sem-notificacoes"):
        if t == "claro" and c not in ("pc", "nao-perturbe", "minimo"):
            continue
        prova("cenario", c); time.sleep(0.8)
        abrir_painel(); parado(); foto(f"sim-{t}-{c}", 0.8); fechar_painel()
    prova("cenario", "pc")
    abrir_painel()
    clicar(X + 300, 44 + 367); parado(); foto(f"sim-{t}-energia", 0.8)
    teclas("esc"); time.sleep(0.5)
    clicar(X + 270, 44 + 96); parado(); foto(f"sim-{t}-bluetooth", 0.8)
    teclas("esc"); time.sleep(0.5)
    clicar(X + 90, 44 + 96); parado(); foto(f"sim-{t}-rede", 0.8)
    fechar_painel()
    for n in ("off", "low", "high"):
        nivel(n)
        abrir_painel(); parado(); foto(f"sim-{t}-nivel-{n}", 0.8); fechar_painel()
    nivel("medium")
    abrir_painel()
    ui(DESF.format("unloadEffect")); time.sleep(1.5); parado()
    foto(f"sim-{t}-sem-desfoque", 0.5)
    ui(DESF.format("loadEffect")); time.sleep(1.5)
    foto(f"sim-{t}-desfoque-de-volta", 0.5)
    fechar_painel()

# ================================================================ 9. escala e texto maior
ui("kscreen-doctor output.1.scale.1.25", mostra=False); time.sleep(6)
clicar(2560 - 62, 25); time.sleep(1); parado()
foto("sim-escala-125", 1)
confere("escala 125%: abre", aberta(), ultima())
fechar_painel()
if aberta():
    teclas("esc", "esc")
ui("kscreen-doctor output.1.scale.1", mostra=False); time.sleep(6)
fonte = vm("kreadconfig6 --file kdeglobals --group General --key font", mostra=False)[1]
ui('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; systemctl --user restart plasma-plasmashell.service', mostra=False)
time.sleep(16)
parado()
foto("texto-150-topo", 0.5)
clicar(2560 - 63, 20); time.sleep(1.2); parado()
foto("sim-texto-150", 1)
confere("texto a 150%: abre", aberta(), ultima())
fechar_painel()
ui((f'kwriteconfig6 --file kdeglobals --group General --key font --notify "{fonte}"' if fonte else "kwriteconfig6 --file kdeglobals --group General --key font --notify --delete")
   + "; systemctl --user restart plasma-plasmashell.service", mostra=False)
time.sleep(16)
prova("cenario", "real")
prova("estado")

# ================================================================ 10. repouso, erros e volta
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow) w.minimized = false; }")
tema("escuro")
parado()
custo("com a prova, Central fechada")
s = vm("journalctl --user -b --no-pager -o cat | grep -i -E 'serraos' | grep -i -E 'error|TypeError|ReferenceError|Binding loop|Cannot|Unable|unavailable|not a type' | sort | uniq -c | sort -rn | head -20")[1]
confere("sem erros no diário", s == "", s)
r = prova("desativar")[1]
time.sleep(15)
confere("prova desativada", "como antes" in r)
r = vm(f"grep -v -E {FORA} ~/antes-appletsrc > /tmp/a; grep -v -E {FORA} {APP} | diff /tmp/a -; diff ~/antes-plasmashellrc ~/.config/plasmashellrc")[1]
confere("volta: painéis e preferências iguais", r == "", r)
r = vm("ls -A ~/.config ~/.local/share | diff ~/antes-ls -")[1]
confere("volta: nenhum arquivo deixado", "serraos-prova-07" not in r, r)
vm("sudo pacman -R --noconfirm serraos-prova-07 2>&1 | tail -n 2; pacman -Qkk serraos-pure-glass serraos-visual 2>&1 | tail -n 2")
ui("wpctl set-volume @DEFAULT_AUDIO_SINK@ 1.0", mostra=False)
janela("Fotos-da-serra", "workspace.activeWindow = w;")
parado()
foto("12-depois-de-desativar", 1)
n, x = igual("00-antes", "12-depois-de-desativar", TOPO)
confere("volta: topo igual ao de antes", n == 0, x)
fim()
