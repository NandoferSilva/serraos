#!/usr/bin/env python3
"""Miniaturas da Dock · rodada 3: com duas janelas do mesmo Firefox, o seletor compacto, sem comandos; os controles
voltam quando o destino volta a ser conhecido. Só dados de teste."""
import os, sys
AQUI3 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI3, "..", "min-02"))
s = open(os.path.join(AQUI3, "..", "min-02", "prova.py")).read()
exec(compile(s[s.index("from base2 import *"):s.index("preparar(com_prova=False)")], "min-02", "exec"))
import traceback

def claro(img, p, r=7): return max(min(img.getpixel((p[0] + dx, p[1] + dy))) for dx in range(-r, r + 1) for dy in range(-r, r + 1))
def comandos(nome, c, n):
    """os botões que estão à vista embaixo de cada janela: pelo brilho no lugar deles (tema escuro)"""
    foto(nome, 0.3); im = abrir_img(nome)
    return [[o for o in ("ant", "toca", "prox", "mudo") if pt(c, i, o)[1] < c[1] + c[3] - 4 and claro(im, pt(c, i, o)) > 150] for i in range(n)] if c else None
def est(): return {k: (round(pagina(k)["t"], 1), pagina(k)["parado"], pagina(k)["vol"]) for k in ("A", "B") if pagina(k)}
def meio(p):
    mover(*p); time.sleep(0.5)
    for x in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": x, "button": "middle"}}]}}); time.sleep(0.05)
    time.sleep(2)
def botao(x): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": x, "button": "left"}}]}})
def dbus(m): n = sessao(tudo(), "firefox"); return ui(f"busctl --user call org.mpris.MediaPlayer2.{n[0]['nome']} /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player {m}", mostra=False) if n else None
OUVIR = r'''
import re, sys
dono = sys.argv[1]; B = re.split(r"\n(?=\S)", open(sys.argv[2], errors="replace").read()); t0 = None; R = []
for b in B:
    m = re.search(r"time=([\d.]+)", b.split("\n")[0])
    if not m: continue
    t = float(m[1]); v = re.search(r'"CanGoNext"\s*\n?\s*variant\s+boolean (\w+)', b); a = re.search(r'"CanGoPrevious"\s*\n?\s*variant\s+boolean (\w+)', b); l = b.split("\n")[0]
    if not v and not a: continue
    if l.startswith("method return"):
        if dono not in l: continue
        q = "resposta ao Plasma"
    elif "PropertiesChanged" in l: q = "aviso do Firefox"
    else: continue
    t0 = t0 or t; R.append(f"+{(t - t0) * 1000:.0f} ms {q}: anterior {a[1] if a else '-'} próximo {v[1] if v else '-'}")
print(" | ".join(R) or "nada")
'''
def aberturas(rot, n, nativo):
    """abre o Firefox de novo n vezes, com uma página que oferece anterior e próximo, e anota se o seletor os mostra"""
    vm("cat > ~/ouvir.py <<'P'\n" + OUVIR + "\nP", mostra=False); R = []; tira = []
    for k in range(n):
        vm(f"rm -f ~/dm.txt; (timeout 30 dbus-monitor --session \"path='/org/mpris/MediaPlayer2'\" \"type='method_return'\" > ~/dm.txt 2>&1 &) ; sleep 0.5", mostra=False)
        fx(pag(*A), 14)
        if not lista_j(): log(rot, k, "o Firefox não abriu:", vm("pgrep -a firefox | head -3; ls -la ~/ff | grep -i lock; df -h /tmp /home | tail -2; journalctl --user -b --no-pager -o cat | tail -n 6", mostra=False)[1]); fx_fim(); vm("rm -f ~/ff/lock ~/ff/.parentlock", mostra=False); fx(pag(*A), 16)
        pairar((1204, 1400), 2); s1 = (sessao(tudo(), "firefox") or [{}])[0]; g = dica(); foto(f"ab-{k}", 0.2); im = abrir_img(f"ab-{k}")
        if not g: log(rot, k, "sem seletor"); fx_fim(); continue
        if nativo: P = [(round(g[0] + x), round(g[1] + 200)) for x in (209, 277)]
        else: c = card(1); P = [pt(c, 0, "ant"), pt(c, 0, "prox")]
        b = [claro(im, p) for p in P]; ve = [x > 200 for x in b]; tira.append(im.crop((1040, 1100, 1370, 1360)))
        d = vm("D=$(busctl --user call org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus GetNameOwner s org.kde.plasmashell | cut -d'\"' -f2); sleep 1; python3 ~/ouvir.py $D ~/dm.txt", mostra=False)[1]
        ok = ve == [s1.get("CanGoPrevious"), s1.get("CanGoNext")]; R.append(ok); log(rot, f"abertura {k + 1}: Firefox oferece", s1.get("CanGoPrevious"), s1.get("CanGoNext"), "· o seletor mostra", ve, b, "· igual" if ok else "· DIFERENTE", "·", d)
        if not ok:
            dbus("Pause"); time.sleep(1); dbus("Play"); time.sleep(1.5); longe(); pairar((1204, 1400), 2); g = dica(); foto("ab-dep", 0.2); im = abrir_img("ab-dep"); log(rot, "   depois de pausar, tocar e reabrir o seletor:", [claro(im, p) > 200 for p in P])
        longe(); fx_fim()
    o = Image.new("RGB", (5 * 335, 2 * 265)); [o.paste(t, (335 * (i % 5), 265 * (i // 5))) for i, t in enumerate(tira[:10])]; o.save(f"previa/r07-7-aberturas-{rot}.png")
    log(f"######## {rot}: {R.count(False)} de {len(R)} aberturas sem um comando que o Firefox oferece"); return R
from PIL import Image

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas.debug=true\\n' > ~/.config/QtProject/qtlogging.ini; pacman -Q plasma-desktop plasma-workspace plasma-pa libplasma kwin kpipewire qt6-base serraos-pure-glass firefox haruna; which dbus-monitor")
vm("mkdir -p ~/oceano ~/poente; cd ~; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o oceano/1-Oceano.webm; cp oceano/1-Oceano.webm oceano/2-Oceano.webm; curl -fsS http://10.0.2.2:8099/B-Poente.webm -o poente/1-Poente.webm; cp poente/1-Poente.webm poente/2-Poente.webm")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); haruna_fim(); fx_preparar(); novo_login(); som(); vm("pkill dolphin; pkill konsole; pkill haruna", mostra=False); time.sleep(3); guardar("antes")
longe(); foto("0-dock", 0.4); recortar("0-dock", (980, 1350, 1580, 1440)); t0 = no_topo()

log("######## 1. a base 0.7.2")
abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F("1-nativo-dolphin"); longe(); gasto("base, em repouso:", 15); vm("pkill dolphin", mostra=False)
RB = aberturas("base", int(os.environ.get("ABERTURAS", 10)), True)

log("######## 2. a prova")
vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep miniaturas | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 4; pacman -Q | grep serraos-prova", 300)
r = ui("serraos-prova-miniaturas ativar", 60)[1]; confere("ativar", "Prova ativa" in r, r); time.sleep(18); fixar()
abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); c = card(); F("2-dolphin"); confere("Dolphin sem mídia: 441 × 174", c and abs(c[2] - 441) < 1 and abs(c[3] - 174) < 1 and sit() in ("nenhuma", "?"), f"{c} {sit()}"); longe(); gasto("prova, em repouso:", 15); vm("pkill dolphin", mostra=False)
vm("journalctl --user -b --no-pager -o cat | grep -iE 'serraos-miniaturas|TypeError|ReferenceError' | tail -n 12")

def bloco(f):
    """um trecho que quebra não derruba os outros"""
    log("--------", f.__doc__)
    try: f()
    except Exception: log("QUEBROU", traceback.format_exc()[-900:]); confere(f"trecho completo: {f.__doc__}", False)
    longe(); vm("pkill dolphin", mostra=False); fx_fim(); haruna_fim()
W = (1204, 1400)
def compacto(rot, nome):
    pairar(W, 2); c = card(); k = comandos("cmd", c, 2); F(nome); confere(rot, c and abs(c[2] - 441) < 1 and abs(c[3] - 174) < 1 and sit() == "compacto" and k == [[], []], f"{c} {sit()} {k}"); return c
def com_controles(rot, nome):
    pairar(W, 2); c = card(1); F(nome); s0 = sit(); ap(pt(c, 0, "toca")); a = anda("A"); ap(pt(c, 0, "toca")); b = anda("A"); confere(rot, s0 == "janela" and c and abs(c[3] - 249) < 1 and a[0] is False and b[0] is True, f"{s0} {c} {a} {b}"); longe(); return c

def ida_e_volta(capa):
    x = "com-capa" if capa else "sem-capa"; r = "com capa" if capa else "sem capa"
    fx(pag(*A, capa), 18); com_controles(f"{r}, uma janela: controles, e eles obedecem", f"3-{x}-1-antes")
    fx(pag("P", "Roteiros da serra")); v0 = [z["vol"] for z in tudo(f"{r}: vídeo e página")["fluxos"]]; e0 = est(); compacto(f"{r}, vídeo e página no mesmo Firefox: compacto, sem comandos", f"3-{x}-2-video-e-pagina"); longe(); time.sleep(0.6); pairar(W, 1.2); longe(); a = anda("A"); v1 = [z["vol"] for z in tudo()["fluxos"]]; confere(f"{r}: abrir e fechar o seletor não mexe na reprodução nem no volume", a[0] is True and v0 == v1, f"{e0} {a} {v0} {v1}")
    janela("Roteiros", "w.closeWindow();"); time.sleep(2.5); com_controles(f"{r}, fechada a página: os controles voltam", f"3-{x}-3-depois-da-pagina")
    fx(pag(*B, capa), 14); tudo(f"{r}: duas mídias"); compacto(f"{r}, duas mídias no mesmo Firefox: compacto, sem comandos", f"3-{x}-4-duas-midias"); longe(); a, b = anda("A"), anda("B"); confere(f"{r}: as duas seguem tocando", a[0] and b[0], f"{a} {b}")
def b1():
    """uma janela, duas e de volta, sem capa"""
    ida_e_volta("")
def b2():
    """uma janela, duas e de volta, com capa"""
    ida_e_volta("1")

def b3():
    """duas janelas ambíguas: clique, teclado, topo e ×"""
    fx(pag(*A), 18); fx(pag(*B), 14)
    ativar_j("Oceano"); pairar(W, 2); c = card(); q = qual(c); i = q.index("B"); ap(pt(c, i, "img")); confere("clicar na imagem traz a janela certa e fecha o seletor", "Poente" in quem() and dica() is None, f"{q} {quem()}")
    global dock_ate
    def dock_ate(p):
        for _ in range(2): teclas("meta_l+alt+p"); time.sleep(0.8)
        foto("tab-base")
        for k in range(14):
            teclas("tab"); time.sleep(0.3); foto("tab-agora")
            if igual("tab-base", "tab-agora", (int(p[0]) - 30, 1366, int(p[0]) + 30, 1400), 30)[0] > 30: return k + 1
        return 0
    focos = lambda: [y.split("foco:")[1].strip() for y in min_log() if "foco:" in y]
    ativar_j("Poente"); n0 = len(focos()); n = dock_ate(W); teclas("ret"); time.sleep(1.2); c = card(); teclas("tab"); time.sleep(0.3); teclas("tab"); time.sleep(0.4); F("4-teclado"); f = focos()[n0:]; confere("Tab passa pelas duas janelas, sem parar em botão escondido", n and c and f == ["0", "1"], f"{n} {f}")
    teclas("shift+tab"); time.sleep(0.3); q = qual(c); teclas("ret"); time.sleep(1.2); t = {"A": "Oceano", "B": "Poente"}[q[0]]; confere("Shift+Tab volta e Enter ativa a escolhida", t in quem() and dica() is None, f"{q} {quem()}")
    e0 = est(); n = dock_ate(W); teclas("ret"); time.sleep(1); teclas("tab"); a = dica(); teclas("esc"); time.sleep(0.8); b = dica(); teclas("esc"); time.sleep(0.8); x, y = anda("A"), anda("B"); confere("Esc fecha, o segundo devolve o teclado, e nada muda na reprodução", a and b is None and t in quem() and x[0] and y[0], f"{quem()} {e0} {x} {y}")
    n0 = len(focos()); n = dock_ate(W); teclas("ret"); time.sleep(1); teclas("tab", "tab", "tab"); time.sleep(0.6); F("4-tab-passando-do-fim"); log("Tab além da segunda janela:", focos()[n0:], "seletor", dica()); teclas("esc", "esc"); time.sleep(0.6)
    # o topo: o ícone de mídia
    longe(); foto("t1", 0.3); dbus("Pause"); time.sleep(2); foto("t2", 0.3); d = ImageChops.difference(abrir_img("t1").crop(FAIXA), abrir_img("t2").crop(FAIXA)).convert("L").point(lambda v: 255 * (v > 40)).getbbox(); p = (FAIXA[0] + (d[0] + d[2]) // 2, 20) if d else (2300, 20); x, y = anda("A"), anda("B"); meio(p); longe(); x2, y2 = anda("A"), anda("B"); tudo("pelo topo"); confere("a sessão segue acessível pelo ícone do topo: clique do meio retoma", d and [x[0], y[0]].count(False) == 1 and x2[0] and y2[0], f"{p} {x} {y} → {x2} {y2}")
    clicar(*p); time.sleep(2); foto("5-topo-tocador", 0.3); recortar("5-topo-tocador", (1960, 0, 2560, 620)); teclas("esc"); time.sleep(0.8); longe()
    pairar(W, 2); c = card(); q = qual(c); i = q.index("B"); ap(pt(c, i, "x")); time.sleep(1.5); c1 = card(1); s1 = sit(); F("4-depois-do-x"); l = lista_j(); confere("o × fecha só a janela dele; com uma só, os controles voltam no seletor ainda aberto", not any("Poente" in z for z in l) and any("Oceano" in z for z in l) and s1 == "janela" and c1 and abs(c1[3] - 249) < 1, f"{l} {s1} {c1}"); com_controles("e comandam a janela que ficou", "4-depois-do-x-reaberto")
from PIL import ImageChops

def b4():
    """a segunda janela abre e fecha com o seletor aberto"""
    fx(pag(*A), 18); pairar(W, 2); c = card(1); s0 = sit(); F("6-aberto-1-antes")
    fx(pag("P", "Roteiros da serra"), 9); d = dica(); c2 = card(); s1 = sit(); k = comandos("cmd", c2, 2) if d else None; F("6-aberto-2-durante"); a = anda("A"); log("com o seletor aberto:", s0, "→", s1, d, k); confere("abrir a segunda com o seletor aberto: vira compacto e nada toca nem para", s1 == "compacto" and a[0] and (d is None or (abs(c2[3] - 174) < 1 and k == [[], []])), f"{s1} {d} {c2} {k} {a}")
    janela("Roteiros", "w.closeWindow();"); time.sleep(3); d = dica(); s2 = sit(); c3 = card(1); F("6-aberto-3-depois"); log("fechada a segunda:", s2, d, c3)
    if d is None: pairar(W, 2); c3 = card(1); s2 = sit()
    ap(pt(c3, 0, "toca")); a = anda("A"); ap(pt(c3, 0, "toca")); b = anda("A"); confere("fechar a segunda: os controles voltam e obedecem", s2 == "janela" and a[0] is False and b[0] is True, f"{s2} {a} {b}")
def b5():
    """um gesto pela metade quando o vínculo se perde"""
    fx(pag(*A), 18); pairar(W, 2); c = card(1); ap(pt(c, 0, "vol", 80)); mover(*pt(c, 0, "vol", 80)); time.sleep(0.2); botao(True); mover(*pt(c, 0, "vol", 60)); time.sleep(0.6); v0 = fl("Oceano")["vol"]
    fx(pag(*B), 10); s1 = sit(); mover(*pt(c, 0, "vol", 20)); time.sleep(0.3); mover(*pt(c, 0, "vol", 10)); time.sleep(0.6); botao(False); time.sleep(1); x, y = fl("Oceano"), fl("Poente"); confere("arraste do volume no meio: para no valor de antes e não atinge a outra janela", s1 == "compacto" and x["vol"] == v0 and y["vol"] not in ("10%", "20%") and not x["mudo"] and not y["mudo"], f"{v0} → {x['vol']} · Poente {y['vol']} · {s1}")
    longe(); janela("Poente", "w.closeWindow();"); time.sleep(2.5); pairar(W, 2); c = card(1); s0 = sit(); mover(*pt(c, 0, "toca")); time.sleep(0.4); botao(True); time.sleep(0.2); fx(pag(*B), 10); s1 = sit(); botao(False); time.sleep(1); a, b = anda("A"), anda("B"); confere("botão de pausa apertado no meio: soltar não pausa ninguém", s0 == "janela" and s1 == "compacto" and a[0] and b[0], f"{s0} {s1} {a} {b}")
def b6():
    """como o Plasma conta: outra área de trabalho e vídeo flutuante"""
    vm("cp ~/.config/kwinrc ~/kwinrc.guardado"); fx(pag(*A), 18); fx(pag("P", "Roteiros da serra")); ui("busctl --user call org.kde.KWin /VirtualDesktopManager org.kde.KWin.VirtualDesktopManager createDesktop us 1 Ensaio"); time.sleep(2)
    script_kwin('for (const w of workspace.windowList()) if (w.caption.indexOf("Roteiros") == 0) w.desktops = [workspace.desktops[1]];'); time.sleep(2); log("áreas:", consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("firefox") >= 0) SAI(w.caption + " · " + w.desktops.map(d => d.name).join(","));'), vm("grep -i showOnlyCurrentDesktop " + APP, mostra=False)[1])
    pairar(W, 2); d = dica(); c = card(1); s1 = sit(); k = comandos("cmd", c, 1); F("7-outra-area"); confere("a outra janela em outra área de trabalho ainda conta: sem comandos", s1 == "compacto" and d and (k == [[]]), f"{s1} {d} {c} {k}"); longe()
    janela("Roteiros", "w.closeWindow();"); time.sleep(2); i = consulta('SAI(workspace.desktops[1].id);'); ui(f"busctl --user call org.kde.KWin /VirtualDesktopManager org.kde.KWin.VirtualDesktopManager removeDesktop s {i[-1]}"); time.sleep(1.5); com_controles("fechada a de lá, os controles voltam", "7-outra-area-depois")
    ativar_j("Oceano"); clicar(1280, 500); time.sleep(0.5); clicar(1280, 500); time.sleep(0.5); q0 = lista_j()
    for t in ("ctrl+shift+bracket_right", "ctrl+shift+backslash", "ctrl+shift+bracket_left"):
        teclas(t); time.sleep(2.5); q1 = lista_j(); log("vídeo flutuante com", t, ":", q1)
        if len(q1) > len(q0): break
    if len(q1) > len(q0): tudo("vídeo flutuante"); pairar(W, 2); d = dica(); s1 = sit(); c = card(1) if d and d[2] < 400 else card(); F("7-flutuante"); log("com o vídeo flutuante:", s1, d, c, consulta('for (const w of workspace.windowList()) if (w.resourceClass.indexOf("firefox") >= 0) SAI([w.caption, w.normalWindow, w.skipTaskbar, w.pid].join(" | "));'))
    else: log("o vídeo flutuante não abriu na VM")
def b7():
    """destino conhecido: Haruna, dois perfis, grupo misto"""
    abrir_haruna("/home/teste/oceano/1-Oceano.webm", 12); H = icone("Haruna"); pairar(H, 2); c = card(1); F("8-haruna"); ap(pt(c, 0, "toca")); u = sessao(tudo(), "haruna"); ap(pt(c, 0, "toca")); confere("Haruna: controles na janela", sit() == "janela" and abs(c[3] - 249) < 1 and u[0]["PlaybackStatus"] == "Paused", f"{sit()} {c}"); longe()
    abrir_haruna("/home/teste/poente/1-Poente.webm", 12); pairar(H, 2); c = card(); q = qual(c); k = comandos("cmd", c, 2); F("8-duas-haruna"); ap(pt(c, q.index("B"), "mudo", som_so=True)); x, y = fl("Oceano"), fl("Poente"); confere("duas do Haruna: a segunda só com som, e só ele muda", sit() == "janela" and y["mudo"] and not x["mudo"] and "toca" in k[q.index("A")], f"{sit()} {k} {x['mudo']} {y['mudo']}"); longe(); haruna_fim()
    fx(pag("P", "Roteiros da serra"), 16); fx(pag(*A), 22, "ff2"); pairar(W, 2); c = card(); q = qual(c); k = comandos("cmd", c, 2); F("9-dois-perfis-assimetrico"); i = q.index("A"); ap(pt(c, i, "toca")); a = anda("A"); ap(pt(c, i, "toca")); confere("dois perfis: controles só sob a janela do vídeo", sit() == "janela" and "toca" in k[i] and k[1 - i] == [] and a[0] is False, f"{q} {k} {a}"); longe()
    fx(pag(*B), 14); E[1] = 3; pairar(W, 2); c = card(3); q = qual(c, 3); k = comandos("cmd", c, 3); F("9-grupo-misto"); tudo("grupo misto"); i = q.index("A"); ap(pt(c, i, "toca")); a, b = anda("A"), anda("B"); ap(pt(c, i, "toca")); confere("duas ambíguas e uma conhecida no mesmo grupo: controles só na conhecida", sit() == "janela" and "toca" in k[i] and all(k[z] == [] for z in range(3) if z != i) and a[0] is False and b[0], f"{q} {k} {a} {b}"); E[1] = 2; longe()
def b8():
    """claro, sólido, 125%, tela cheia"""
    fx(pag(*A), 18); fx(pag(*B), 14); tema("claro"); pairar(W, 2); F("10-claro"); longe(); tema("escuro"); nivel("off"); pairar(W, 2); F("10-solido"); longe(); nivel("medium")
    f1 = "o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale."
    ui(f1 + "1.25"); time.sleep(8); J = icone("Oceano"); mover(1280, 700); time.sleep(0.5); mover(round(J[0] * 1.25), round(J[1] * 1.25)); time.sleep(2); foto("10-escala-125", 0.4); recortar("10-escala-125", (820, 1000, 1740, 1440)); c = card(); confere("a 125%: compacto e centralizado", c and abs(c[0] + c[2] / 2 - J[0]) <= 1 and abs(c[3] - 174) < 1, f"{c} {J}"); longe(); ui(f1 + "1"); time.sleep(8)
    pairar(W, 2); n = fluxos(); longe(); time.sleep(1.5); a, b = anda("A"), anda("B"); confere("aberto há duas imagens ao vivo; fechado, nenhuma, e o som continua", n == "2" and fluxos() == "0" and a[0] and b[0], f"{n} {fluxos()} {a} {b}")
    script_kwin('for (const w of workspace.windowList()) if (w.caption.indexOf("Oceano") == 0) { workspace.activeWindow = w; w.fullScreen = true; }'); time.sleep(3); mover(*W); time.sleep(2); a = dica(); clicar(*W); time.sleep(0.8); confere("em tela cheia nada aparece por cima", a is None and dica() is None and "Oceano" in quem(), f"{a} {quem()}"); script_kwin('for (const w of workspace.windowList()) w.fullScreen = false;'); time.sleep(1.5)
def b9():
    """falta de uma peça de B, e falta só dos módulos de mídia"""
    def falta(n): ui(f"kwriteconfig6 --file serraos-prova-miniaturasrc --group Prova --key Faltando '{n}'", mostra=False); PL()
    for n in ("windows", "janela"):
        falta(n); abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D, 2.2); F(f"11-falta-{n}"); d = dica(); longe(); q0, x = igual("1-nativo-dolphin", f"11-falta-{n}", (0, 0, 920, 300), 40); clicar(*D); time.sleep(0.9); a1 = dica(); k = consulta('let n = 0; for (const w of workspace.windowList()) if (w.tooltip) n++; SAI(n);'); clicar(*D); time.sleep(0.9); confere(f"sem '{n}': o seletor nativo completo assume sozinho", q0 < 3000 and a1 is not None and dica() is None and k and k[-1] == "1", f"{x} {d} {k}"); longe(); vm("pkill dolphin", mostra=False); time.sleep(2)
    falta("midia"); fx(pag(*A), 18); pairar(W, 2); c = card(1); k = comandos("cmd", c, 1); F("11-falta-midia"); confere("sem os módulos de mídia: B continua, sem comandos", c and abs(c[3] - 174) < 1 and k == [[]], f"{c} {k}"); longe(); falta("")
for f in (b1, b2, b3, b4, b5, b6, b7, b8, b9): bloco(f)
RP = aberturas("prova", int(os.environ.get("ABERTURAS", 10)), False)
vm("journalctl --user -b --no-pager -o cat | grep -E 'org/serraos/miniaturas|(TypeError|ReferenceError)' | sort | uniq -c | sort -rn | head -20"); erros("prova")

log("######## 3. volta")
r = ui("serraos-prova-miniaturas desativar", 60)[1]; confere("desativar", "Prova desativada" in r, r); time.sleep(18); fixar(); abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F("12-volta"); longe(); q, x = igual("1-nativo-dolphin", "12-volta", (0, 0, 920, 300), 40); confere("o seletor do Plasma voltou", q < 3000, x)
vm("cp ~/kwinrc.guardado ~/.config/kwinrc; pkill dolphin; sudo pacman -R --noconfirm serraos-prova-miniaturas 2>&1 | tail -n 1; ls ~/.local/share/plasma/plasmoids /usr/lib/qt6/qml/org/serraos ~/.config/serraos-prova-miniaturasrc 2>&1"); novo_login(); guardar("volta"); d = compara("antes", "volta"); longe(); foto("12-dock", 0.4); recortar("12-dock", (980, 1350, 1580, 1440)); confere("configuração, fixados e Dock iguais aos do começo", d == "" and no_topo() == t0 and igual("0-dock", "12-dock", (0, 0, 600, 90))[0] == 0, d + igual("0-dock", "12-dock", (0, 0, 600, 90))[1])
fim()
