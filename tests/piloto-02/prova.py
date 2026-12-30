#!/usr/bin/env python3
"""Piloto 02, rodada 3: os indicadores temporários dentro da candidata 0.7.9-1, atualizada sobre a 0.7.8-1 publicada. Só na VM.
PARTES escolhe os trechos; cada VM parte da mesma base do PC (Central, miniaturas e bandeja ativas, vidro Médio, destaque dourado)."""
import os, sys, traceback, re, glob
AQ = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQ, "..", "min-08", "candidata.py"); FP = open(C).read()
exec(compile(FP[:FP.index("\npreparar(com_prova=False)")], C, "exec"))
R4 = open(os.path.join(AQ, "..", "piloto-01", "r4.py")).read(); exec(compile(R4[:R4.index("def cor_nova")], "r4", "exec"))
APPL = "~/.config/plasma-org.kde.plasma.desktop-appletsrc"
CX = (1040, 850, 1520, 1010)                    # em volta do indicador, que o KWin centraliza em (1280, 930)
MEIO = (1280, 930)
OSD = "busctl --user call org.kde.plasmashell /org/kde/osdService org.kde.osdService "
SH = "/home/teste/seq.sh"
def tiro(nome): qmp({"execute": "screendump", "arguments": {"filename": f"{os.getcwd()}/{nome}.ppm", "format": "ppm"}})
def P(nome, e=0.35, cx=None): foto(nome, e); recortar(nome, cx or CX)
def tecla(q): teclas(q, pausa=0.02)
def atalho(a, comp="kmix"): ui(f"busctl --user call org.kde.kglobalaccel /component/{comp} org.kde.kglobalaccel.Component invokeShortcut s '{a}'", mostra=False)
def osd(m): ui(OSD + m, mostra=False)
def monitor(p, i="DP-1", rotulo="Dell S2721DGF", prio=0): osd(f"screenBrightnessChanged 'issi(iiii)' {p} {i} '{rotulo}' {prio} 0 0 0 0")
def diario_i(): return [x.split("serraos-indicadores: ", 1)[1] for x in vm("journalctl --user -b --no-pager -o cat | grep 'serraos-indicadores: '", mostra=False)[1].splitlines() if "serraos-indicadores: " in x]
LIDO = [0]
def novas(): l = diario_i(); r = l[LIDO[0]:]; LIDO[0] = len(l); return r
def mostra(r=None): l = [x[7:] for x in (r if r is not None else novas()) if x.startswith("mostra ")]; return [x for i, x in enumerate(l) if i == 0 or l[i - 1] != x]
def so(r=None): return [x for x in mostra(r) if x != "nada"]
def sumir(): time.sleep(2.2)
def vol_(p, mudo=None, alvo="sink"): vm(f"pactl set-{alvo}-volume @DEFAULT_{alvo.upper()}@ {p}%" + (f"; pactl set-{alvo}-mute @DEFAULT_{alvo.upper()}@ {int(mudo)}" if mudo is not None else ""), mostra=False)
def mic(): vm("pactl list short sources | grep -qw mic1 || for n in mic1 mic2; do pactl load-module module-null-sink media.class=Audio/Source/Virtual sink_name=$n channel_map=mono sink_properties=device.description=$n; done; sleep 1; pactl set-default-source mic1; pactl set-source-volume mic1 80%; LC_ALL=C pactl info | grep Default")
def janelas_osd(): return consulta('for (const w of workspace.windowList()) if (w.onScreenDisplay) { const g = w.frameGeometry; SAI([g.x, g.y, g.width, g.height].map(Math.round).join(",") + " ativa=" + w.active + " oculta=" + w.hidden + " foco=" + w.wantsInput + " camada=" + w.layer); }')
def onde(faz):
    """a geometria da janela; a consulta às vezes chega depois de o indicador sumir, então tenta de novo"""
    for _ in range(5):
        sumir(); faz(); g = janelas_osd()
        if g: sumir(); return g
    return []
def quedas(rot):
    r = vm("coredumpctl list --no-pager --no-legend 2>/dev/null | grep -i plasmashell; for p in $(coredumpctl list --no-pager --no-legend 2>/dev/null | grep -i plasmashell | awk '{print $5}'); do coredumpctl info $p --no-pager 2>/dev/null | grep -E 'Timestamp|Signal|#[0-9]+ ' | head -14; done", 60, False)[1].strip(); log(f"quedas · {rot}:", r or "nenhuma"); return r
def prova2(a): r = ui("serraos-pure-glass indicadores " + a, 60)[1]; time.sleep(2.5); return r
def assentar(): fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5); longe()
def reabrir(e=20): ui(PLASMA, mostra=False); time.sleep(e); assentar()
def pag_(n): return abrir_img(n)
def lum(c): return lum4(c)
def dentro(im, x0, y0, x1, y1): return [im.getpixel((x, y)) for x in range(x0, x1) for y in range(y0, y1)]
def meio(l): l = sorted(l, key=lum); return l[len(l) // 2]
def extremo(l, fundo): return max(l, key=lambda c: razao(c, fundo))
def mede(nome, e=1.0, larg=296, texto=False):
    """contraste na tela: texto e símbolo contra o vidro ao lado; barra contra o trilho e contra o vidro. A foto já vem recortada em CX"""
    im = abrir_img(nome); w, h = round(larg * e), round(46 * e); x0, y0 = 1280 - w // 2 - CX[0], MEIO[1] - h // 2 - CX[1]; q = lambda v: round(v * e)
    fundo = meio(dentro(im, x0 + q(52), y0 + q(8), x0 + w - q(66), y0 + q(14)))
    s = extremo(dentro(im, x0 + q(18), y0 + q(12), x0 + q(38), y0 + h - q(12)), fundo)
    r = {"símbolo": razao(s, fundo)}
    if texto: r["texto"] = razao(extremo(dentro(im, x0 + q(49), y0 + q(14), x0 + w - q(20), y0 + h - q(14)), fundo), fundo)
    else:
        t = extremo(dentro(im, x0 + w - q(56), y0 + q(14), x0 + w - q(14), y0 + h - q(14)), fundo); b = im.getpixel((x0 + q(60), y0 + h // 2)); tr = im.getpixel((x0 + w - q(80), y0 + h // 2))
        r.update({"valor": razao(t, fundo), "barra × trilho": razao(b, tr), "barra × vidro": razao(b, fundo)})
    return {k: round(v, 2) for k, v in r.items()}
QUEDAS_ = ["0"]
def parte(nome, f):
    log("########", nome, "·", f.__doc__)
    try: f()
    except Exception: log("QUEBROU", traceback.format_exc()[-1500:]); confere(f"trecho: {nome}", False)
    q = vm("coredumpctl list --no-pager --no-legend 2>/dev/null | grep -c -i plasmashell", mostra=False)[1].split()[:1]
    if q and q != QUEDAS_: QUEDAS_[:] = q; open(f"previa/r07-7-queda-{nome}.txt", "w").write(vm("coredumpctl info --no-pager 2>&1 | head -400; echo ======; journalctl --user -b --no-pager -o short-precise | tail -n 600", 120, False)[1]); confere(f"nenhuma queda do Plasma em: {nome}", False, "pilha e diário guardados")

preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar(); mic()
for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
vm("printf '[Rules]\\nserraos.indicadores.debug=true\\nqt.core.library.debug=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
novo_login(); som(); mic(); assentar(); vol_(40, False); vol_(80, False, "source"); sumir()
confere("a base é a 0.7.8-1 publicada, como no PC", "serraos-pure-glass 0.7.8-1" in vm("pacman -Q serraos-pure-glass", mostra=False)[1] and "Painéis da bandeja: do SerraOS" in ui("serraos-pure-glass estado", mostra=False)[1])
# ---- o nativo, para comparar
NATIVO = {}
def nativo_(pre):
    """o indicador do Plasma, sem a prova, nos mesmos casos"""
    vol_(45, False); sumir(); tecla("volumeup"); P(f"{pre}-volume"); sumir(); NATIVO["geo"] = onde(lambda: osd("volumeChanged i 50")); tecla("audiomute"); P(f"{pre}-mudo"); sumir(); tecla("audiomute"); P(f"{pre}-reativado"); sumir()
def localizar():
    """onde a janela está de verdade, antes de fotografar ou medir qualquer pixel"""
    global MEIO, CX
    vol_(45, False); g = onde(lambda: osd("volumeChanged i 50")); x, y, w, h = [int(v) for v in g[0].split(" ")[0].split(",")]
    MEIO = (x + w // 2, y + h // 2); CX = (MEIO[0] - 240, MEIO[1] - 80, MEIO[0] + 240, MEIO[1] + 80); log("janela do indicador:", g, "· centro", MEIO)
localizar(); nativo_("0-nativo"); guardar("antes"); T0 = no_topo()
NOVO_, ANTIGO_ = "serraos-pure-glass 0.7.11-1", "serraos-pure-glass 0.7.8-1"
if "ATUALIZA" not in os.environ.get("PARTES", "").upper():      # o trecho da atualização faz a dele, passo a passo
    r = candidata(); confere("a candidata entra como atualização, sem a prova", NOVO_ in r and "prova" not in r.split("serraos-", 1)[1], r[-400:]); reabrir(); novas()
    vol_(45, False); sumir(); novas(); tecla("volumeup"); P("0-primeira"); l = novas(); confere("sem ligar nada: o indicador do SerraOS já vem na atualização", "som som1 50/100 “50%”" in so(l), l); sumir()

def estados():
    """volume, brilho e microfone de verdade, pelas teclas e pelos atalhos do Plasma"""
    vol_(45, False); sumir(); novas(); tecla("volumeup"); P("1-vol-50"); l = novas(); m = so(l); g = onde(lambda: osd("volumeChanged i 50")); confere("tecla de volume: só 50%, desde a primeira mensagem", m == ["som som1 50/100 “50%”"], l)
    confere("uma janela, 296 × 46, no centro a dois terços da altura, como a nativa", len(g) == 1 and g[0].startswith("1132,907,296,46") and "ativa=false" in g[0], f"{g} · nativa {NATIVO['geo']}")
    sumir(); novas(); tecla("audiomute"); P("1-mudo"); m = so(); confere("Mudo: nível guardado", m[-1:] == ["som mudo 50/100 “Mudo”"] and not any("%”" in x for x in m), m); sumir(); novas(); tecla("audiomute"); P("1-reativado"); m = so(); confere("reativar: volta aos 50%", m[-1:] == ["som som1 50/100 “50%”"] and len(m) <= 2, m); sumir()
    novas(); tecla("audiomute"); sumir(); novas(); tecla("volumeup"); time.sleep(0.5); m = so(); confere("aumentar estando mudo reativa e mostra 55%", m[-1:] == ["som som1 55/100 “55%”"], m); sumir()
    vol_(5, False); sumir(); novas(); vol_(0); P("1-zero"); m = so(); confere("zero sem mudo: 0%", m[-1:] == ["som som0 0/100 “0%”"], m); sumir()
    vol_(5, False); sumir(); novas(); tecla("volumedown"); P("1-zero-tecla"); time.sleep(0.3); m = so(); e = vm("pactl get-sink-mute @DEFAULT_SINK@; pactl get-sink-volume @DEFAULT_SINK@", mostra=False)[1]; confere("tecla até zero: o Plasma também silencia, e aparece Mudo", m[-1:] == ["som mudo 0/100 “Mudo”"], f"{m} {e}"); sumir()
    vol_(95, False); sumir(); tecla("volumeup"); P("1-vol-100"); confere("100% cabe", "som som2 100/100 “100%”" in mostra()); sumir()
    vol_(40, True); sumir(); novas(); vol_(60); time.sleep(0.6); m = so(); confere("ajuste por fora estando mudo: continua Mudo, com o nível novo", m[-1:] == ["som mudo 60/100 “Mudo”"], m); vol_(60, False); sumir()
    vol_(75, False, "source"); sumir(); novas(); atalho("increase_microphone_volume"); P("1-mic-80"); m = so(); confere("microfone: nível real", "mic mic 80/100 “80%”" in m, m); sumir()
    novas(); atalho("mic_mute"); P("1-mic-silenciado"); m = so(); confere("Microfone silenciado", m == ["mic micMudo “Microfone silenciado”"], m); sumir(); novas(); atalho("mic_mute"); P("1-mic-ativado"); m = so(); confere("Microfone ativado", m == ["mic mic “Microfone ativado”"], m); sumir()
    novas(); tecla("meta_l+audiomute"); time.sleep(0.4); m = so(); confere("o atalho Meta + Mudo também", any("silenciado" in x for x in m), m); sumir(); tecla("meta_l+audiomute"); sumir()
    b0 = bri(); novas(); atalho("Decrease Screen Brightness", "org_kde_powerdevil"); P("1-brilho", 0.7); l = novas(); m = so(l); log("brilho pelo atalho do Plasma:", b0, "→", bri(), l); confere("brilho pelo atalho: sol, barra e percentual", any(x.startswith("brilho brilho ") for x in m), l); sumir(); atalho("Increase Screen Brightness", "org_kde_powerdevil"); sumir()
def simulados():
    """mensagens que a VM não tem como provocar: vão direto ao serviço do Plasma"""
    novas(); monitor(70, i="Virtual-1"); P("2-brilho-1"); log(novas()); sumir(); monitor(70); P("2-brilho-nome"); m = so(); confere("um monitor com nome: nome, barra e percentual", "brilho brilho 70/100 “70%” · Dell S2721DGF" in m, m); sumir()
    vm(f"cat > {SH} <<'S'\n{OSD} screenBrightnessChanged 'issi(iiii)' 70 DP-1 'Dell S2721DGF' 0 0 0 0 0\n{OSD} screenBrightnessChanged 'issi(iiii)' 35 DP-2 'LG UltraGear' 1 0 0 0 0\nS", mostra=False); ui(f"bash {SH}", mostra=False); P("2-brilho-dois"); g = janelas_osd(); m = so(); confere("dois monitores: um valor para cada, sem percentual único", any("Dell S2721DGF: 70%" in x for x in m) and not [x for x in m if x.startswith("brilho") and "/100" in x][1:], f"{m} {g}"); sumir()
    for n, c, q in (("teclado", "kbdLayoutChanged s 'Português (Brasil)'", "Português (Brasil)"), ("energia", "powerProfileChanged s performance", "esempenho"), ("bluetooth", "bluetoothEnabledChanged b true", "luetooth"), ("suspensao", "powerManagementInhibitedChanged b true", ""), ("tocador", "mediaPlayerVolumeChanged iss 35 Elisa elisa", "35%”"), ("area", "virtualDesktopChanged s 'Área de trabalho 2'", "Área de trabalho 2"), ("luz-teclado", "keyboardBrightnessChanged i 50", "50%”")):
        novas(); osd(c); P(f"2-{n}"); l = novas(); m = so(l); confere(f"outros · {n}: mensagem e ícone nativos", m[-1:] and q in m[-1] and m[-1].startswith("outro"), l); sumir()
    novas(); vm("pactl set-default-sink serra2", mostra=False); P("2-troca-saida"); m = so(); confere("troca da saída de som: o nome do aparelho", any("serra2" in x for x in m), m); sumir(); vol_(30, False); sumir(); novas(); tecla("volumeup"); time.sleep(0.4); m = so(); confere("depois da troca, o nível é o da saída nova", any("35/100" in x for x in m), m)
    sumir(); vol_(20, True); sumir(); vm("pactl set-default-sink serra", mostra=False); sumir(); vol_(65, False); sumir(); novas(); tecla("audiomute"); time.sleep(0.4); m = so(); confere("de volta: Mudo guarda o nível desta saída, e não o da outra", any("mudo 65/100" in x for x in m) and not any("mudo 20/" in x for x in m), m); sumir(); tecla("audiomute"); sumir()
    vm("pactl set-default-source mic2; pactl set-source-volume mic2 35%", mostra=False); sumir(); novas(); atalho("mic_mute"); time.sleep(0.4); a = so(); sumir(); atalho("mic_mute"); time.sleep(0.4); b = so(); confere("outro microfone: silenciado e ativado", any("silenciado" in x for x in a) and any("ativado" in x for x in b), f"{a} {b}"); vm("pactl set-default-source mic1", mostra=False); sumir()
def acima():
    """acima de 100%, com a opção do Plasma ligada só neste perfil e desligada no fim"""
    ui("kwriteconfig6 --file plasmaparc --group General --key RaiseMaximumVolume --notify --type bool true", mostra=False); time.sleep(1.5); vm("systemctl --user restart plasma-kded6.service", mostra=False); time.sleep(5)
    for p, q in ((95, "100/150 “100%”"), (110, "115/150 “115%”"), (130, "135/150 “135%”")): vol_(p, False); sumir(); novas(); tecla("volumeup"); P(f"3-vol-{p + 5}"); m = so(); confere(f"{p + 5}%: o número real e o limite do Plasma", any(q in x for x in m), m); sumir()
    log("alerta:", mede("3-vol-115"), mede("3-vol-135")); tecla("audiomute"); P("3-mudo-135"); sumir(); tecla("audiomute"); sumir()
    ui("kwriteconfig6 --file plasmaparc --group General --key RaiseMaximumVolume --delete", mostra=False); vm("systemctl --user restart plasma-kded6.service", mostra=False); time.sleep(5); vol_(120, False); time.sleep(0.4); P("3-120-limite-100"); m = so(); log(m); vol_(45, False); sumir()
RAPIDO = "\n".join(["pactl set-sink-volume @DEFAULT_SINK@ +5%", OSD + "screenBrightnessChanged 'issi(iiii)' 60 Virtual-1 '' 0 0 0 0 0", "k mic_mute", "k increase_volume", OSD + "screenBrightnessChanged 'issi(iiii)' 65 Virtual-1 '' 0 0 0 0 0", "k mic_mute", "k mute", "k decrease_microphone_volume", "k mute", "k increase_volume"])
def rapida():
    """trocas rápidas entre volume, brilho e microfone: uma janela só, e cada quadro é um estado inteiro"""
    vm(f"cat > {SH} <<'S'\nk() {{ busctl --user call org.kde.kglobalaccel /component/kmix org.kde.kglobalaccel.Component invokeShortcut s \"$1\"; }}\nfor v in 1 2 3; do\n{RAPIDO}\ndone\nS", mostra=False)
    script_kwin('workspace.windowAdded.connect((w) => { if (w.onScreenDisplay) print("OSDMAIS " + w.frameGeometry.width); }); workspace.windowActivated.connect((w) => print("OSDATIVA " + (w ? w.caption : "")));'); conta = lambda k: int(vm(f"journalctl --user -b --no-pager -o cat | grep -c '^{k}\\|: {k}'", mostra=False)[1].split()[0])
    vol_(30, False); vol_(80, False, "source"); sumir(); a0, f0 = conta("OSDMAIS"), conta("OSDATIVA"); novas(); abrir(f"bash {SH}"); t0 = time.time(); n = 0
    while time.time() - t0 < 2.6: tiro(f"q{n}"); n += 1
    S = [Image.open(f"q{k}.ppm").convert("RGB").crop(CX) for k in range(n)]; un = [k for k in range(n) if k == 0 or ImageChops.difference(S[k], S[k - 1]).getbbox()]; log("quadros:", n, "diferentes:", len(un)); [S[k].save(f"previa/r07-7-4-rapida-{k:02d}.png") for k in un[:24]]
    time.sleep(1); g = janelas_osd(); a1, f1 = conta("OSDMAIS"), conta("OSDATIVA"); l = novas(); ch = len([x for x in l if x.startswith("chegou")]); m = so(l); log(ch, "mensagens;", m); confere("30 mensagens seguidas numa janela só", ch >= 28 and a1 - a0 <= 1 and len(g) <= 1, f"{ch} mensagens, {a1 - a0} aparições, {g}"); confere("a janela ativa não mudou", f1 == f0, f"{f0} {f1}")
    esperado = vm("pactl get-sink-volume @DEFAULT_SINK@ | grep -o '[0-9]*%' | head -1", mostra=False)[1]; esperado = f"mudo {esperado[:-1]}/100 “Mudo”" if "yes" in vm("LC_ALL=C pactl get-sink-mute @DEFAULT_SINK@", mostra=False)[1] else f"“{esperado}”"; sv = m; confere("o último estado mostrado é o último evento", sv[-1].startswith("som ") and esperado in sv[-1], f"{sv[-1]} {esperado}")
    sumir(); vol_(20, False); sumir(); novas()
    qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "key", "data": {"down": True, "key": {"type": "qcode", "data": "volumeup"}}}]}}); time.sleep(1.6); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "key", "data": {"down": False, "key": {"type": "qcode", "data": "volumeup"}}}]}}); time.sleep(0.5)
    v = [int(x.split("“")[1].split("%")[0]) for x in mostra() if "%”" in x]; confere("segurar a tecla: o número nunca volta atrás", len(v) > 5 and v == sorted(v), v); sumir()
def foco():
    """sem foco e sem tomar cliques, na área de trabalho e em tela cheia"""
    abrir_j("Alvo"); janela("Alvo", "w.frameGeometry = {x: 800, y: 600, width: 960, height: 640};"); ativar_j("Alvo"); time.sleep(1); cl = lambda: len([x for x in vm("journalctl --user -b --no-pager -o cat | grep -o 'JANELA clique Alvo.*'", mostra=False)[1].splitlines()]); tx = lambda: (diz("texto Alvo") or [""])[-1]
    for rot, liga in (("numa janela", False), ("em tela cheia", True)):
        janela("Alvo", f"w.fullScreen = {str(liga).lower()};"); time.sleep(1.5); c0 = cl(); mover(*MEIO); time.sleep(0.3); novas(); tecla("volumeup"); time.sleep(0.25); foto("5-" + ("cheia" if liga else "janela"), 0.02); clicar(*MEIO); q = quem(); c1 = cl(); viu = any("som" in x for x in mostra()); sumir(); tecla("volumedown"); teclas("s", "e", "r", pausa=0.08); t = tx(); sumir()
        cheia = consulta('for (const w of workspace.windowList()) if (w.caption.indexOf("Alvo") >= 0) SAI(w.fullScreen + " " + w.active);'); confere(f"{rot}: o clique passa para a janela de baixo", viu and c1 == c0 + 1, f"{c0} {c1} {viu}"); confere(f"{rot}: o teclado continua na janela, que segue ativa", t.endswith("ser") and "Alvo" in q and cheia == [f"{str(liga).lower()} true"], f"{t} {q} {cheia}")
        im = abrir_img("5-" + ("cheia" if liga else "janela")).crop((1100, 870, 1460, 990)); im.save("previa/r07-7-5-" + ("cheia" if liga else "janela") + ".png"); confere(f"{rot}: o indicador aparece por cima", len(set(im.getdata())) > 60, len(set(im.getdata())))
    fechar_j(); longe()
def preferencia():
    """a preferência do Plasma de ocultar o indicador, e a do volume"""
    vol_(40, False); sumir(); foto("6-base", 0.1); novas(); ui("kwriteconfig6 --file plasmarc --group OSD --key Enabled --notify --type bool false", mostra=False); time.sleep(1); tecla("volumeup"); time.sleep(0.2); foto("6-oculto", 0.02); l = novas(); n, x = igual("6-base", "6-oculto", CX, 8); confere("indicador desligado no Plasma: nada aparece", n == 0 and not l, f"{x} {l}")
    ui("kwriteconfig6 --file plasmarc --group OSD --key Enabled --notify --delete", mostra=False); time.sleep(1); tecla("volumeup"); time.sleep(0.4); m = so(); confere("ligado de novo: volta com o desenho do SerraOS", any("som" in x for x in m), m); sumir()
    ui("kwriteconfig6 --file plasmaparc --group General --key VolumeOsd --type bool false", mostra=False); vm("systemctl --user restart plasma-kded6.service", mostra=False); time.sleep(5); novas(); tecla("volumeup"); time.sleep(0.4); l = novas(); confere("só o do volume desligado: a tecla não mostra nada", not l, l); tecla("audiomute"); time.sleep(0.4); m = so(); confere("e o do mudo continua", any("Mudo" in x for x in m), m); sumir(); tecla("audiomute")
    ui("kwriteconfig6 --file plasmaparc --group General --key VolumeOsd --delete", mostra=False); vm("systemctl --user restart plasma-kded6.service", mostra=False); time.sleep(5); [os.remove(f"previa/r07-7-6-{k}.png") for k in ("base", "oculto")]
def repouso():
    """nada roda com o indicador fora da tela"""
    acorda = lambda: int(vm("P=$(pgrep -xo plasmashell); s() { cat /proc/$P/task/*/status | awk '/^voluntary/{n+=$2} END{print n}'; }; a=$(s); sleep 30; echo $(( $(s) - a ))", 60, False)[1].split()[-1]); sumir(); time.sleep(6); R = []
    for rot, a in (("com a prova", None), ("sem a prova", "voltar"), ("com a prova, outra vez", "ativar")):
        if a: prova2(a); vol_(45, False); sumir(); time.sleep(12)
        n = acorda(); R.append(n); gasto(rot, 30); log(rot, "·", n, "despertares do plasmashell em 30 s")
    confere("em repouso, a prova não acrescenta trabalho", max(R[0], R[2]) <= R[1] + 60, R)
def leitura_():
    """claro e escuro, nos níveis e sobre fundos opostos, com desfoque e sem"""
    LIN = []
    def um(rot, esc=1.0, w=296):
        vol_(45, False); sumir(); vol_(50); P(f"7-{rot}-volume"); a = mede(f"7-{rot}-volume", esc, w); sumir(); atalho("mic_mute"); P(f"7-{rot}-mic"); b = mede(f"7-{rot}-mic", esc, w, True); sumir(); atalho("mic_mute"); sumir(); LIN.append((rot, a, b)); log(rot, a, b)
        pior = min(a["símbolo"], a["valor"], b["símbolo"], b["texto"]); confere(f"{rot}: texto e símbolo ≥ 4,5 e barra ≥ 3", pior >= 4.5 and a["barra × trilho"] >= 3, f"{a} {b}")
    for t, oposto in (("escuro", "branco"), ("claro", "preto")):
        tema(t); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); acento(CORES4["dourado"]); papel(MANTIQUEIRA); nivel("medium"); um(f"{t}-medio"); papel(f"{W_}/{oposto}.png"); nivel("high"); um(f"{t}-alto-oposto"); nivel("medium"); um(f"{t}-medio-oposto"); papel(MANTIQUEIRA); nivel("low"); um(f"{t}-baixo"); nivel("off"); um(f"{t}-desativado"); nivel("medium")
        ui(DESF.format("unloadEffect"), mostra=False); time.sleep(1.5); um(f"{t}-sem-desfoque"); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5)
        papel(f"{W_}/listras.png"); vol_(45, False); sumir(); vol_(50); P(f"7-{t}-listras"); sumir(); papel(MANTIQUEIRA); acento(CORES4["azul"]); vol_(45, False); sumir(); vol_(50); P(f"7-{t}-azul"); log("azul:", mede(f"7-{t}-azul")); acento(CORES4["dourado"]); sumir(); vol_(55, True); sumir(); vol_(60); P(f"7-{t}-mudo"); log("mudo:", mede(f"7-{t}-mudo")); vol_(60, False); sumir()
W_ = "/home/teste/papeis"
def grande():
    """texto a 150%, três dígitos e mensagens"""
    for t in ("escuro", "claro"):
        tema(t); ui('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"', mostra=False); reabrir(); vol_(95, False); sumir(); novas(); tecla("volumeup"); P(f"8-{t}-vol-100"); g = janelas_osd(); m = so(); confere(f"{t} a 150%: 100% inteiro", any("“100%”" in x for x in m) and g[:1] and re.search(r",44[45],69 ", g[0]), f"{g} {m}"); log(mede(f"8-{t}-vol-100", 1.5)); sumir()
        atalho("mic_mute"); P(f"8-{t}-mic"); sumir(); atalho("mic_mute"); P(f"8-{t}-mic-ativado"); sumir(); tecla("audiomute"); P(f"8-{t}-mudo"); sumir(); tecla("audiomute"); sumir(); monitor(100); P(f"8-{t}-brilho-nome"); sumir()
    osd("showText ss network-wireless-on 'Uma mensagem comprida de um aplicativo qualquer, para ver até onde a janela cresce sem cortar o texto'"); P("8-comprida", cx=(640, 830, 1920, 1030)); log(janelas_osd()); sumir()
    ui("kwriteconfig6 --file kdeglobals --group General --key font --notify --delete", mostra=False); tema("escuro"); reabrir()
def primeira():
    """a primeira mensagem depois de iniciar o Plasma, quadro a quadro: nunca o desenho nativo"""
    for v in range(2):
        reabrir(); vol_(40, False); sumir(); reabrir(); novas(); longe(); t0 = time.time(); Q = 0; tecla("volumeup")
        while time.time() - t0 < 1.4: tiro(f"q{Q}"); Q += 1
        S = [Image.open(f"q{k}.ppm").convert("RGB").crop(CX) for k in range(Q)]; un = [k for k in range(Q) if k == 0 or ImageChops.difference(S[k], S[k - 1]).getbbox()]; [S[k].save(f"previa/r07-7-9-primeira{v}-{k:02d}.png") for k in un[:12]]; l = novas(); log(Q, "quadros, diferentes:", un, l); confere("vestida antes de aparecer", "janela vestida" in l[:3], l)
def som_do_kde(rot):
    """o serviço das teclas de som é outro processo (kded). Na VM ele às vezes não se liga ao PipeWire logo depois de entrar"""
    k = lambda: "true" in ui("busctl --user get-property org.kde.kded6 /modules/audioshortcutsservice org.kde.plasma.audioshortcuts contextConnected", mostra=False)[1]
    chegou = lambda: (vm("journalctl --user -b --no-pager -o cat | grep -c 'serraos-indicadores: chegou'", mostra=False)[1])
    a = k(); osd("volumeChanged i 45"); time.sleep(0.4); P(f"13-direto-{rot}"); sumir(); log(rot, "· serviço de som do KDE ligado ao servidor:", a, "· mensagem mandada direto ao Plasma:", so())
    if not a: vm("systemctl --user restart plasma-kded6.service", mostra=False); time.sleep(6); log("reiniciado:", k())
    return a
DESDE = [""]
def esperados(nome):
    """os avisos provocados de propósito ficam aqui, à parte; o que vier depois conta como inesperado"""
    r = avisos_da_prova(); log(f"avisos esperados · {nome}:", r); DESDE[0] = vm("sleep 1; date '+%Y-%m-%d %H:%M:%S'", mostra=False)[1].strip(); return r
def avisos_da_prova(): return vm("journalctl --user -b --no-pager -o cat " + (f"--since '{DESDE[0]}' " if DESDE[0] else "") + "| grep -E 'serraos-indicadores:|org.serraos.indicadores|Indicadores.qml|sem os indicadores|serraos/indicadores' | grep -v -E 'chegou|: mostra|janela vestida|leitura do som carregada|loaded library|Started|COMMAND|systemd' | sort | uniq -c | head -20", mostra=False)[1].strip()
D_ = "/usr/lib/qt6/qml/org/serraos/indicadores"
def variante(n):
    """só com o Plasma parado: nunca troca uma biblioteca em uso"""
    vm(f"systemctl --user stop plasma-plasmashell.service; cd ~ && rm -rf variante && mkdir variante && curl -fsS http://10.0.2.2:8099/faltas/{n}.tar | tar -x -C variante && sudo rm -rf {D_} && sudo cp -r variante/indicadores {D_}", mostra=False)
def pacote_de_volta(): vm("systemctl --user stop plasma-plasmashell.service; sudo pacman -U --noconfirm ~/r7/serraos-pure-glass-0.7.11*.zst 2>&1 | tail -n 1")
PL_ = lambda js: ui("dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:" + js + "'", mostra=False)[1]
TIRA = 'panels().forEach(function (p) { p.widgets("org.serraos.bandeja").forEach(function (w) { w.remove(); }); });'
POE = 'panels().forEach(function (p) { if (p.location === "top" && p.widgets("org.kde.plasma.systemtray").length) p.addWidget("org.serraos.bandeja"); });'
def ordem():
    """em que ordem as bibliotecas entraram neste processo do Plasma"""
    return vm("P=$(pgrep -xo plasmashell); journalctl --user -b --no-pager -o short-precise _PID=$P | grep -E 'loaded library|leitura do som carregada|GlobalConfig|sem o módulo' | grep -E 'mediacontroller|volume-declarative|private/volume|serraos/indicadores|indicadoresplugin|leitura do som|GlobalConfig|sem o módulo' | cut -c1-260", mostra=False)[1].strip()
def antes_do(l, a, b): L = l.splitlines(); ia = [i for i, x in enumerate(L) if a in x]; ib = [i for i, x in enumerate(L) if b in x]; return bool(ia and ib and ia[0] < ib[0])
BOM = ["som mudo 50/100 “Mudo”", "som som1 50/100 “50%”", "som som0 0/100 “0%”", "mic micMudo “Microfone silenciado”", "mic mic “Microfone ativado”"]
def cena_mudos(foto_=None):
    """mudo com nível guardado, volta do som, zero sem mudo, e o microfone, cada um contra o estado real"""
    e = lambda: vm("LC_ALL=C; export LC_ALL; for t in sink source; do pactl get-$t-volume @DEFAULT_${t^^}@ | grep -o '[0-9]*%' | head -1; pactl get-$t-mute @DEFAULT_${t^^}@; done", mostra=False)[1].split()
    vol_(50, False); vol_(80, False, "source"); sumir(); R, V = [], []
    for k, f in (("mudo", lambda: tecla("audiomute")), ("volta", lambda: tecla("audiomute")), ("zero", lambda: vol_(0)), ("mic-silenciado", lambda: atalho("mic_mute")), ("mic-ativado", lambda: atalho("mic_mute"))):
        novas(); f()
        if foto_: P(f"{foto_}-{k}"); time.sleep(0.2)
        else: time.sleep(0.6)
        R += so()[-1:]; V.append(e())
        sumir()
        if k == "volta": vol_(5, False); sumir()
        if k == "zero": vol_(50, False); sumir()
    certo = [v[2] for v in V[:3]] == ["yes", "no", "no"] and [v[0] for v in V[:3]] == ["50%", "50%", "0%"] and [v[5] for v in V[3:]] == ["yes", "no"]
    return R, certo, V
def tocador():
    """o Firefox tocando um vídeo, e as duas ordens de carregamento. A versão com a falha do PC entra só como controle"""
    fx_preparar(); video = lambda: (fx(pag(*A), 18), longe())
    ligar_ = lambda poe=False: (vm("systemctl --user start plasma-plasmashell.service", mostra=False), time.sleep(20), assentar(), poe and (PL_(POE), time.sleep(4)))
    def cena(rot, quer, foto_=None):
        o = ordem(); r, certo, v = cena_mudos(foto_); log(rot, "· ordem de carga:"); log(o); log("o Plasma vê o tocador:", vm("busctl --user list --no-legend | grep -o 'org.mpris[^ ]*' | tr '\\n' ' '", mostra=False)[1])
        a, b = ("mediacontroller", "serraos/indicadores") if quer == "tocador antes" else ("serraos/indicadores", "mediacontroller"); confere(f"{rot}: carregou o {quer}, como pedido", antes_do(o, a, b) if quer != "tocador depois" or "mediacontroller" in o else True, o)
        confere(f"{rot}: Mudo com o nível, volta do som, 0% sem mudo e microfone, iguais ao estado real", r == BOM and certo, f"{r} {v}"); confere(f"{rot}: leitura do som carregada, sem conflito", "leitura do som carregada" in o and "GlobalConfig" not in o and "sem o módulo" not in o, o); quedas(rot)
    # 1. a cena crítica: o vídeo já toca, o reprodutor do Plasma já está carregado, e só então os indicadores entram
    video(); PL_(TIRA); time.sleep(2); reabrir(); PL_(POE); time.sleep(4); foto("15-inteira", 0.2); cena("Firefox antes dos indicadores", "tocador antes", "15-antes")
    vol_(50, False); sumir(); tecla("audiomute"); time.sleep(0.35); foto("15-cena", 0.02); recortar("15-cena", (700, 200, 1860, 1040)); sumir(); tecla("audiomute"); sumir()
    # 2. o Plasma começa com o vídeo tocando
    reabrir(); o = ordem(); r, certo, v = cena_mudos(); log("Plasma iniciado com o Firefox tocando · ordem:"); log(o); confere("Plasma iniciado com o Firefox tocando: tudo certo e sem conflito", r == BOM and certo and "leitura do som carregada" in o and "GlobalConfig" not in o, f"{r} {v} {o}"); quedas("início com vídeo")
    # 3. controle: a mesma ordem com a forma antiga da leitura
    PL_(TIRA); time.sleep(2); variante("antigo"); ligar_(True); o = ordem(); r, certo, v = cena_mudos(); log(o); confere("controle: a forma antiga, na mesma ordem, repete a falha do PC", r != BOM and "GlobalConfig" in o, f"{r} {o}"); esperados("forma antiga, de propósito"); pacote_de_volta(); ligar_()
    # 4. ao contrário: indicadores primeiro, Firefox depois
    fx_fim(); reabrir(); cena("indicadores antes, sem tocador", "tocador depois"); video(); cena("Firefox aberto depois dos indicadores", "indicador antes"); fx_fim()
    # 5. sessão nova
    novo_login(); som(); mic(); assentar(); video(); o = ordem(); r, certo, v = cena_mudos(); log(o); confere("sessão nova, com o Firefox tocando", r == BOM and certo and "GlobalConfig" not in o, f"{r} {v} {o}"); quedas("sessão nova"); fx_fim()
def eventos(liga): return vm("systemctl --user stop vigia-som 2>/dev/null; rm -f ~/vigia; systemd-run --user --collect -q --unit=vigia-som bash -c 'LC_ALL=C pactl subscribe > ~/vigia'" if liga else "systemctl --user stop vigia-som; cat ~/vigia | sort | uniq -c | tr -s ' ' | tr '\\n' ';'; true", mostra=False)[1].strip()
def microfone():
    """com o Firefox tocando: silenciar e reativar, e as sequências curtas com ajuste"""
    fx_preparar(); fx(pag(*A), 18); reabrir(); K = f'k() {{ busctl --user call org.kde.kglobalaccel /component/kmix org.kde.kglobalaccel.Component invokeShortcut s "$1"; }}'
    real = lambda: vm("LC_ALL=C pactl get-source-volume @DEFAULT_SOURCE@ | grep -o '[0-9]*%' | head -1; LC_ALL=C pactl get-source-mute @DEFAULT_SOURCE@", mostra=False)[1].split()
    for rot, mudo, seq, p in (("ajustar e reativar, com 0,1 s", True, "k decrease_microphone_volume; sleep 0.1; k mic_mute", 0.1), ("ajustar e reativar, com 0,4 s", True, "k decrease_microphone_volume; sleep 0.4; k mic_mute", 0.4), ("silenciar, ajustar e reativar", False, "k mic_mute; sleep 0.3; k decrease_microphone_volume; sleep 0.1; k mic_mute", 0.1), ("silenciar e reativar, com 0,1 s", False, "k mic_mute; sleep 0.1; k mic_mute", 0.1), ("silenciar e reativar, com 1 s", False, "k mic_mute; sleep 1; k mic_mute", 1)):
        for v in range(3):
            vol_(80, mudo, "source"); sumir(); novas(); vm(f"cat > {SH} <<'S'\n{K}\n{seq}\nS", mostra=False); ui(f"bash {SH}", mostra=False); time.sleep(0.9); m = so(); e = real(); sumir(); depois = novas()
            fim_ = m[-1] if m else ""; coerente = ("silenciado" in fim_) == (e[-1] == "yes") and ("%”" not in fim_ or f"“{e[0]}”" in fim_)
            log(f"{rot} · {v + 1}:", m, "· estado real:", e, "· termina na", "confirmação" if "Microfone" in fim_ else "porcentagem"); confere(f"{rot} · {v + 1}: o texto final confere com o estado real", coerente, f"{m} {e}")
    # No KDE a tecla do microfone silencia todas as entradas de uma vez, e mexer no nível já desfaz isso. Com cada passo conferido no servidor
    PASSO = "(LC_ALL=C pactl get-source-volume @DEFAULT_SOURCE@ | grep -o '[0-9]*%' | head -1; LC_ALL=C pactl get-source-mute @DEFAULT_SOURCE@) | tr '\\n' ' ' >> ~/passos; echo >> ~/passos"
    for rot, mudo, seq in [(f"ajustar, silenciar e reativar, {p} s entre cada", False, f"k decrease_microphone_volume; sleep {p}; {PASSO}; k mic_mute; sleep {p}; {PASSO}; k mic_mute") for p in (0.1, 0.2, 0.3, 0.6)] + [(f"silenciado pela tecla, ajuste por fora e tecla {p} s depois", False, f"k mic_mute; sleep 0.8; {PASSO}; pactl set-source-volume @DEFAULT_SOURCE@ 70%; sleep {p}; {PASSO}; k mic_mute") for p in (0.1, 0.6)] + [("silenciado pelas Configurações, uma tecla", True, f"{PASSO}; k mic_mute"), ("silenciado pelas Configurações, duas teclas", True, f"{PASSO}; k mic_mute; sleep 0.8; {PASSO}; k mic_mute")]:
        for v in range(3):
            vol_(80, mudo, "source"); sumir(); novas(); vm(f"rm -f ~/passos; cat > {SH} <<'S'\n{K}\n{seq}\nS", mostra=False); ui(f"bash {SH}", mostra=False); time.sleep(0.9); m = so(); e = real(); sumir(); novas(); fim_ = m[-1] if m else ""
            log(f"{rot} · {v + 1}:", m, "· passos:", vm("cat ~/passos", mostra=False)[1].replace("\n", " | "), "· no fim:", e, "· termina na", "confirmação" if "Microfone" in fim_ else "porcentagem"); confere(f"{rot} · {v + 1}: o texto final confere com o estado real", ("silenciado" in fim_) == (e[-1] == "yes") and ("%”" not in fim_ or f"“{e[0]}”" in fim_), f"{m} {e}")
    # abrir o Plasma, com o som parado há tempo, não gera nenhuma mudança na saída nem na entrada
    vol_(37, False); fx_fim(); time.sleep(10); a = volumes(); eventos(True); reabrir(); n = eventos(False); log("abrindo o Plasma com a candidata, som parado:", n); confere("abrir o Plasma com os indicadores: nenhuma mudança na saída nem na entrada", volumes() == a and "change' on sink #" not in n and "change' on source #" not in n, n)
    fx_fim()
def reiniciar_vm(pausa=20):
    vm("sudo systemctl reboot", mostra=False); time.sleep(25); log("volta:", espera_vm()); time.sleep(pausa); entrar(); LIDO[0] = 0
SAIDAS = "for n in serra serra2; do pactl list short sinks | grep -qw $n || pactl load-module module-null-sink sink_name=$n sink_properties=device.description=$n; done; sleep 1; pactl set-default-sink serra"
def volumes(): return vm("LC_ALL=C; export LC_ALL; for n in serra serra2; do echo $n $(pactl get-sink-volume $n | grep -o '[0-9]*%' | head -1) $(pactl get-sink-mute $n); done; echo mic $(pactl get-source-volume mic1 | grep -o '[0-9]*%' | head -1) $(pactl get-source-mute mic1)", mostra=False)[1].strip()
def atualiza():
    """0.7.8-1 → candidata → 0.7.8-1 pelo pacman, com a VM reiniciada em cada passo, sem escrever volume nenhum pelo caminho"""
    def mudo_agora(nome):
        """só tecla, sem escrever nível: mudo e volta"""
        novas(); tecla("audiomute"); P(f"16-{nome}-mudo"); a = so(); sumir(); tecla("audiomute"); time.sleep(0.5); b = so(); sumir(); return a[-1:] + b[-1:]
    def reiniciada(rot, pac, nosso, foto_):
        reiniciar_vm(); som_do_kde_(); vm(SAIDAS); mic_(); time.sleep(2); ficou = volumes(); assentar(); log(rot, "· volumes depois de reiniciar, antes de qualquer ajuste:", ficou.replace("\n", " · "))
        m = mudo_agora(foto_); e = ui("serraos-pure-glass estado", mostra=False)[1]; g = guardar(foto_) or compara("p0", foto_)
        confere(f"{rot}: pacote e indicador esperados", pac in vm("pacman -Q serraos-pure-glass", mostra=False)[1] and (bool(m) and "Mudo" in m[0] if nosso else not m) and ("na tela: do SerraOS" in e) == nosso, f"{m} {e}")
        confere(f"{rot}: bandeja, miniaturas, topo e preferências iguais", g == "" and no_topo() == T0 and "Painéis da bandeja: do SerraOS" in e and "clique: última janela usada" in e and "Central de Controle: ativa" in e, f"{g} {e}"); quedas(rot); return ficou
    som_do_kde_ = lambda: time.sleep(4)
    mic_ = lambda: vm("for n in mic1 mic2; do pactl list short sources | grep -qw $n || pactl load-module module-null-sink media.class=Audio/Source/Virtual sink_name=$n channel_map=mono sink_properties=device.description=$n; done; sleep 1; pactl set-default-source mic1", mostra=False)
    vol_(37, False); vol_(63, False, "source"); time.sleep(6); guardar("p0"); log("começo:", volumes().replace("\n", " · "))
    v0 = reiniciada("controle, na 0.7.8-1", ANTIGO_, False, "p1"); vol_(37, False); vol_(63, False, "source"); time.sleep(6)
    # a atualização, com o Plasma antigo ainda aberto
    a = volumes(); eventos(True); reabrir(); nc = eventos(False); log("controle, só abrir o Plasma na 0.7.8-1 · avisos do servidor de som:", nc, "·", volumes() == a)
    eventos(True); r = candidata(); confere("0.7.8-1 → candidata pelo pacman", NOVO_ in r, r[-300:]); b = volumes(); tecla("volumeup"); time.sleep(0.4); tecla("volumedown"); sumir(); confere("entre atualizar e reiniciar: o Plasma aberto segue bem", "active" in vm("systemctl --user is-active plasma-plasmashell.service", mostra=False)[1] and volumes() == a, volumes())
    n0 = eventos(False); eventos(True); reabrir(); n1 = eventos(False); confere("instalar e abrir o Plasma com os indicadores não mexe no volume", a == b == volumes(), f"{a} | {b} | {volumes()}"); log("avisos do servidor de som, instalando e com as duas teclas:", n0); log("abrindo o Plasma com a candidata:", n1)
    v1 = reiniciada("candidata, depois de reiniciar", NOVO_, True, "p2"); confere("candidata: o volume depois de reiniciar é o mesmo que a 0.7.8-1 deixaria", v1 == v0, f"{v0} | {v1}"); vol_(37, False); vol_(63, False, "source"); time.sleep(6)
    # a escolha de quem prefere o do Plasma atravessa reinício e versões
    r = prova2("voltar"); m = mudo_agora("doplasma"); confere("indicadores voltar: os do Plasma, na hora", "do Plasma" in r and not m, f"{r} {m}"); reabrir(); m = mudo_agora("doplasma2"); confere("e continua assim com o Plasma reaberto", not m, m); r = prova2("ativar"); m = mudo_agora("denovo"); g = guardar("p3") or compara("p0", "p3"); confere("indicadores ativar: os do SerraOS, na hora, sem deixar rastro", m and "Mudo" in m[0] and g == "", f"{m} {g}")
    # a volta
    a = volumes(); r = vm("sudo pacman -U --noconfirm http://10.0.2.2:8099/serraos-pure-glass-0.7.8-1-x86_64.pkg.tar.zst 2>&1 | tail -n 3; pacman -Q serraos-pure-glass; ls /usr/lib/qt6/qml/org/serraos | tr '\\n' ' '; LC_ALL=C pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", 200)[1]; confere("candidata → 0.7.8-1 pelo pacman, sem sobra e íntegra", ANTIGO_ in r and "indicadores" not in r and "0 altered files" in r, r)
    tecla("volumeup"); time.sleep(0.4); tecla("volumedown"); sumir(); confere("entre voltar e reiniciar: o Plasma aberto segue bem", "active" in vm("systemctl --user is-active plasma-plasmashell.service", mostra=False)[1] and volumes() == a, volumes())
    v2 = reiniciada("0.7.8-1 de volta, depois de reiniciar", ANTIGO_, False, "p4"); confere("0.7.8-1 de volta: o volume também é o mesmo", v2 == v0, f"{v0} | {v2}"); 
    for k in range(4):
        vol_(45, False); sumir(); foto("16-antes", 0.05); v = volumes(); tecla("volumeup"); P("16-final"); n_ = janelas_osd(); time.sleep(0.4); P(f"16-final-{k}-depois", 0.02); log("volta · tentativa", k + 1, v.splitlines()[0], "→", volumes().splitlines()[0], "· janela:", n_, "· kded ligado ao som:", ui("busctl --user get-property org.kde.kded6 /modules/audioshortcutsservice org.kde.plasma.audioshortcuts contextConnected", mostra=False)[1])
        if igual("0-nativo-volume", "16-final", (0, 0, 480, 160), 24)[0] < 120: break
        sumir()
    os.path.exists("previa/r07-7-16-antes.png") and os.remove("previa/r07-7-16-antes.png"); q, x = igual("0-nativo-volume", "16-final", (0, 0, 480, 160), 24); confere("o indicador é o nativo, igual ao do começo", q < 120, x)
    # sem os painéis da bandeja, os indicadores também não entram
    sumir(); candidata(); ui("serraos-pure-glass bandeja voltar", 90); time.sleep(16); assentar(); m = mudo_agora("semb"); e = ui("serraos-pure-glass estado", mostra=False)[1]; r = ui("serraos-pure-glass indicadores ativar", mostra=False)[1]; confere("bandeja nativa: o indicador também é o do Plasma, e o comando explica", not m and "na tela: do Plasma" in e and "bandeja ativar" in r, f"{m} {r}"); quedas("fim da atualização")
def faltas():
    """sem uma peça interna, o indicador nativo continua funcionando"""
    vol_(45, False)
    for n, diz_ in (("servico", "sem o serviço"), ("janela", "sem a janela do indicador"), ("fundo", "sem o fundo nativo"), ("som", "sem o módulo de som")):
        variante(n); reabrir(28 if n == "servico" else 20); vol_(45, False); sumir(); novas_antes = diario_i(); tecla("volumeup"); P(f"11-sem-{n}"); sumir(); tecla("audiomute"); P(f"11-sem-{n}-mudo"); l = diario_i()[-8:]; sumir(); tecla("audiomute"); sumir()
        q, x = igual("0-nativo-volume", f"11-sem-{n}", (0, 0, 480, 160), 24); confere(f"sem {n}: {'só o texto de zero e mudo fica o do Plasma' if n == 'som' else 'o indicador é o nativo'}, com um aviso no diário", (q < 120) == (n != "som") and any(diz_ in y for y in l + novas_antes[-8:]), f"{x} {l}")
    vm(f"systemctl --user stop plasma-plasmashell.service; sudo rm -rf {D_}", mostra=False); reabrir(); vol_(45, False); sumir(); tecla("volumeup"); P("11-sem-modulo"); q, x = igual("0-nativo-volume", "11-sem-modulo", (0, 0, 480, 160), 24); confere("sem o módulo inteiro: nativo, com um aviso, e a bandeja segue do SerraOS", q < 120 and "sem os indicadores do SerraOS" in avisos_da_prova() and "serraos-dock-" in vm("ls ~/.local/share/plasma/desktoptheme", mostra=False)[1], x + avisos_da_prova()); foto("11-sem-modulo-topo", 0.2); recortar("11-sem-modulo-topo", (1100, 0, 2560, 44)); esperados("peças retiradas"); pacote_de_volta(); reabrir(); LIDO[0] = len(diario_i())
def bloqueio():
    """a tela de bloqueio usa a cópia dela, sem mudança"""
    def tela(n): ui("loginctl lock-session", mostra=False); time.sleep(5); teclas("shift"); time.sleep(1.5); tecla("volumeup"); P(n, 0.3, (900, 500, 1660, 1200)); time.sleep(2); vm("loginctl unlock-sessions || sudo loginctl unlock-sessions", mostra=False); time.sleep(4)
    vol_(45, False); sumir(); tela("12-bloqueio-com"); prova2("voltar"); vol_(45, False); sumir(); tela("12-bloqueio-sem"); q, x = igual("12-bloqueio-com", "12-bloqueio-sem", (0, 0, 760, 700), 24); log("bloqueio com e sem a prova:", x); prova2("ativar"); confere("os arquivos da tela de bloqueio são os do Plasma", "0 altered files" in vm("LC_ALL=C pacman -Qkk plasma-desktop kscreenlocker 2>&1 | tail -n 2", mostra=False)[1])
def prancha():
    """o mesmo conjunto nos dois temas, no Médio, para a prancha em tamanho real"""
    for t in ("escuro", "claro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); acento(CORES4["dourado"])
        for n, antes, faz in (("volume", lambda: vol_(45, False), lambda: tecla("volumeup")), ("zero", lambda: vol_(5, False), lambda: vol_(0)), ("mudo", lambda: vol_(50, False), lambda: tecla("audiomute")), ("som-reativado", lambda: None, lambda: tecla("audiomute")), ("brilho", lambda: None, lambda: monitor(70, i="Virtual-1")),
                              ("mic", lambda: vol_(70, False, "source"), lambda: atalho("increase_microphone_volume")), ("mic-silenciado", lambda: None, lambda: atalho("mic_mute")), ("mic-ativado", lambda: None, lambda: atalho("mic_mute"))): antes(); mover(1200, 700); sumir(); longe(); faz(); P(f"14-{t}-{n}"); sumir()
        prova2("voltar"); vol_(45, False); sumir(); longe(); tecla("volumeup"); P(f"14-{t}-nativo-volume"); sumir(); tecla("audiomute"); P(f"14-{t}-nativo-mudo"); sumir(); tecla("audiomute"); sumir(); atalho("mic_mute"); P(f"14-{t}-nativo-mic"); sumir(); atalho("mic_mute"); sumir(); prova2("ativar")
    log(novas())
def diario_limpo():
    """erros de QML da prova no diário"""
    r = avisos_da_prova(); confere("nenhum aviso inesperado da prova no diário", r == "", r); quedas("no fim"); confere("o Plasma não caiu", vm("coredumpctl list --no-pager 2>/dev/null | grep -c -i plasmashell", mostra=False)[1].split()[:1] == ["0"])
TODAS = dict(estados=estados, simulados=simulados, acima=acima, rapida=rapida, foco=foco, preferencia=preferencia, repouso=repouso, leitura=leitura_, grande=grande, primeira=primeira, atualiza=atualiza, tocador=tocador, microfone=microfone, faltas=faltas, bloqueio=bloqueio, prancha=prancha, diario=diario_limpo)
for n in os.environ.get("PARTES", "").split() or TODAS: parte(n, TODAS[n])
fim()
