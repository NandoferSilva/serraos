#!/usr/bin/env python3
"""Miniaturas da Dock · rodada 5: a candidata 0.7.3 sobre a 0.7.2, só na VM. A espiada e como ela se recupera, o ícone
de som fora da Dock, a integração e a volta à 0.7.2. Só dados de teste."""
import os, sys
AQUI5 = os.path.dirname(os.path.abspath(__file__)); FONTE = open(os.path.join(AQUI5, "..", "min-03", "prova.py")).read()
exec(compile(FONTE[:FONTE.index("\npreparar(com_prova=False)")], os.path.join(AQUI5, "..", "min-03", "prova.py"), "exec"))
CORES = {"Um": (179, 38, 30), "Dois": (30, 88, 179), "Tres": (30, 158, 74)}; G4 = "x: 800, y: 300, width: 900, height: 600"
ORIG, W, NEUTRO = [], (1204, 1400), (400, 700)
def frente(nome="agora", espera=0.6):
    """que janela se vê no meio da tela, pela cor. Não mexe no ponteiro"""
    time.sleep(espera); foto(nome, 0.05); p = abrir_img(nome).getpixel((850, 780))
    for k, c in CORES.items():
        if max(abs(p[i] - c[i]) for i in range(3)) < 12: return k
    return "outra" if ORIG and max(abs(p[i] - ORIG[0][i]) for i in range(3)) < 6 else f"? {p}"
def pilha(): return consulta('for (const w of workspace.stackingOrder) if (w.normalWindow && w.resourceClass.indexOf("plasmashell") < 0) SAI(w.caption + (w.minimized ? " (min)" : "") + (w.active ? " *" : ""));')
def arrumar():
    script_kwin('for (const w of workspace.windowList()) { if (["Um", "Dois", "Tres"].indexOf(w.caption) >= 0) { w.minimized = false; w.frameGeometry = {' + G4 + '}; } else if (w.resourceClass.indexOf("konsole") >= 0) { w.frameGeometry = {x: 700, y: 200, width: 1100, height: 800}; workspace.activeWindow = w; } }'); time.sleep(1.5)
def anda_ate(p, de=(-24, 0)):
    """chega à imagem andando, como a mão: a espiada pede movimento"""
    for k in range(7): mover(round(p[0] + de[0] * (6 - k) / 6), round(p[1] + de[1] * (6 - k) / 6)); time.sleep(0.02)
def botao_dir(p): clicar(*p, botao="right"); time.sleep(1)
def abre(n=3): pairar(J, 1.4); return card(n)
def marca(): return vm("ls /run/user/$(id -u)/serraos-espiada 2>/dev/null | wc -l", mostra=False)[1].strip()
def avisos_volta(): return len([x for x in min_log() if "espiada interrompida" in x])
def bloco(f):
    log("--------", f.__doc__)
    try: f()
    except Exception: log("QUEBROU", traceback.format_exc()[-1200:]); confere(f"trecho completo: {f.__doc__}", False)
    longe()
def chaves(): return vm("awk '/^\\[/{g=$0} /^(highlightWindows|indicateAudioStreams|groupedTaskVisualization)=/{print g, $0}' " + APP, mostra=False)[1]
def cena(t=("Um", "Dois", "Tres")):
    """as janelas de cor e, na frente e ativa, o Konsole"""
    global J
    vm("pkill konsole", mostra=False); fechar_j(); abrir_j(*t); abrir("konsole"); time.sleep(6); arrumar(); PL(); arrumar(); J = icone(t[-1]); longe(); foto("cena", 0.5)
    ORIG[:] = [abrir_img("cena").getpixel((850, 780))]; log("cena:", pilha(), "ícone", J)
focos = lambda: [y.split("foco:")[1].strip() for y in min_log() if "foco:" in y]
def dock_ate(p):
    for _ in range(2): teclas("meta_l+alt+p"); time.sleep(0.8)
    foto("tab-base")
    for k in range(16):
        teclas("tab"); time.sleep(0.3); foto("tab-agora")
        if igual("tab-base", "tab-agora", (int(p[0]) - 30, 1366, int(p[0]) + 30, 1400), 30)[0] > 30: return k + 1
    return 0
def tabs_no_firefox():
    """quantas paradas do Tab entre o Firefox e o vizinho da direita"""
    a = dock_ate(W); teclas("esc", "esc"); time.sleep(0.6); b = dock_ate((W[0] + 72, W[1])); teclas("esc", "esc"); time.sleep(0.6); return b - a if a and b else f"{a} {b}"
CAL = lambda: [x for x in vm("journalctl --user -b --no-pager -o cat | grep 'serraos-calendario:'", mostra=False)[1].splitlines() if "aberta" in x or "fechada" in x]

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.calendario.debug=true\\nserraos.miniaturas=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
vm("mkdir -p ~/oceano; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o ~/oceano/1-Oceano.webm")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); haruna_fim(); fx_preparar(); nivel("low"); novo_login(); som(); vm("pkill dolphin; pkill konsole; pkill haruna", mostra=False); time.sleep(3); guardar("antes")
longe(); foto("0-dock", 0.4); recortar("0-dock", (980, 1350, 1580, 1440)); t0 = no_topo(); k0 = chaves(); log("chaves na 0.7.2:", k0)
abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F("0-nativo-dolphin"); longe(); vm("pkill dolphin", mostra=False)
fx(pag(*A), 18); longe(); foto("som-antes", 0.4); recortar("som-antes", (980, 1350, 1580, 1440)); n0 = tabs_no_firefox(); log("paradas do Tab na 0.7.2, com som:", n0); fx_fim()

log("######## 1. a atualização")
r = candidata(); confere("a candidata entra como atualização", "serraos-pure-glass 0.7.6-1" in r, r[-500:])
r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; confere("as duas preferências da Dock", "Pronto" in r, r); time.sleep(18); fixar(); k1 = chaves(); log(k1, vm("cat ~/.local/share/serraos-pure-glass/dock-antes-0.7.3; serraos-pure-glass estado | grep Dock")[1])
guardar("depois"); d = compara("antes", "depois").splitlines(); confere("só essas três chaves mudaram", sorted(x.split(": ", 1)[1] for x in d) == ["< groupedTaskVisualization=1", "< highlightWindows=false", "> groupedTaskVisualization=0", "> highlightWindows=true", "> indicateAudioStreams=false"], d)
r = ui("serraos-pure-glass miniaturas ativar", 60)[1]; confere("aplicar de novo não faz nada", "já foram aplicadas" in r and chaves() == k1, r)

def usar():
    """uso da espiada"""
    cena(); p0 = pilha(); c = abre(); confere("só o ícone da Dock: nada muda", frente() == "outra" and marca() == "0", c)
    V = []
    for i in (0, 1, 2): anda_ate(mini(c, i, 3)); V.append(frente(f"1-ver-{i}"))
    confere("cada imagem mostra a sua janela; ordem e janela ativa não mudam", sorted(V) == ["Dois", "Tres", "Um"] and pilha() == p0, f"{V} {pilha()}")
    longe(); confere("sair: tudo volta", frente() == "outra" and pilha() == p0 and marca() == "0", f"{pilha()} {marca()}")
    c = abre(); x = xis(c, 0); mover(x[0], x[1] - 12); time.sleep(0.2); mover(*x); a = frente(); t = (round(c[0] + 60), round(c[1] + 6 + 18)); mover(*t); b = frente(); confere("chegar ao × ou ao título não mostra a janela", a == b == "outra", f"{a} {b}")
    anda_ate(mini(c, 1, 3)); a = frente(); clicar(*xis(c, 0)); time.sleep(1.5); l = lista_j(); b = frente(); confere("espiar uma e fechar outra pelo ×: só ela fecha, e as outras janelas à vista", a in CORES and a in l and len(l) == 3 and b == "outra", f"{a} {b} {l}")
    longe(); cena(); c = abre(); anda_ate(mini(c, 1, 3)); a = frente(); janela(a, "w.closeWindow();"); time.sleep(1.5); b = frente("1-alvo-fechou"); m = marca(); d2 = dica(); c = card(2) if d2 else c; anda_ate(mini(c, 0, 2)); b2 = frente(); confere("a janela espiada fecha sozinha: as outras voltam, e a miniatura vizinha espera o mouse andar", a in CORES and b == "outra" and m == "0" and b2 in CORES, f"{a} {b} {b2} {lista_j()}")
    longe(); cena(); c = abre(); p = mini(c, 0, 3); anda_ate(p); a = frente(); mover(*p); botao_dir(p); b = frente("1-menu"); teclas("esc"); time.sleep(0.8); d1 = frente(); confere("o menu encerra a espiada", a in CORES and b == "outra" and d1 == "outra", f"{a} {b} {d1}"); teclas("esc"); longe()
    c = abre(); p = mini(c, 1, 3); anda_ate(p); a = frente(); clicar(*p); time.sleep(1.2); confere("clicar na imagem ativa a janela vista", a == frente() == quem() and dica() is None, f"{a} {quem()}"); arrumar()
    p0 = pilha(); c = abre()
    for k in range(30): mover(*mini(c, k % 3, 3)); time.sleep(0.03 + (k % 4) * 0.03)
    longe(); confere("vaivém rápido: tudo volta", frente() == "outra" and pilha() == p0 and marca() == "0", pilha())
def teclado():
    """do mouse para o teclado"""
    n = dock_ate(J); f0 = len(focos()); teclas("ret"); time.sleep(1.2); c = card(3); p = mini(c, 0, 3); anda_ate(p); a = frente(); teclas("tab"); time.sleep(0.5); b = frente("2-tab"); mover(p[0] + 2, p[1]); b2 = frente(); f1 = focos()[f0:]
    confere("Tab encerra a espiada e só navega; um tremor do mouse não a traz de volta", n and a in CORES and b == b2 == "outra" and f1 == ["0"], f"{n} {a} {b} {b2} {f1}")
    anda_ate(mini(c, 1, 3), (-40, 0)); a = frente(); teclas("tab"); time.sleep(0.4); b = frente(); confere("andar com o mouse de novo a traz; outro Tab a encerra", a in CORES and b == "outra", f"{a} {b}")
    teclas("ret"); time.sleep(1.2); confere("Enter ativa a escolhida", quem() in CORES and dica() is None, quem()); arrumar()
    mover(*mini(c, 1, 3)); n = dock_ate(J); teclas("ret"); time.sleep(1.4); a, b = dica(), frente("2-parado"); confere("aberto pelo teclado com o mouse parado no lugar da imagem: não espia", n and a and b == "outra", f"{n} {a} {b}")
    q = quem(); anda_ate(mini(c, 1, 3)); a = frente(); teclas("esc"); time.sleep(1); b = frente(); confere("Esc fecha o seletor e a espiada", a in CORES and dica() is None and b == "outra" and marca() == "0", f"{a} {b} {dica()}"); teclas("esc"); longe()
def recuperar():
    """o Plasma sai no meio da espiada"""
    cena(); minimizar_j("Dois"); time.sleep(1); longe(); foto("cena", 0.3); p0 = pilha(); log("começo:", p0)
    def rodada(rot, alvo, como, parado_, nome):
        c = abre(); i = None
        for k in range(3):
            anda_ate(mini(c, k, 3))
            if frente(f"3-{nome}-durante") == alvo: i = k; break
        m = marca(); n = avisos_volta(); pos = NEUTRO if not parado_ else None
        ui(como, mostra=False)
        if pos: mover(*pos)
        t = time.time(); L = []
        while time.time() - t < 32:
            L.append((round(time.time() - t, 1), frente(f"3-{nome}-reinicio" if not L else f"3-{nome}-depois", 0)))
            if L[-1][1] == "outra" and len(L) > 4 and time.time() - t > 14: break
            time.sleep(0.4)
        v = next((x for x, y in L if y == "outra"), None); time.sleep(3); foto(f"3-{nome}-depois", 0.2); g = pilha(); viva = vm("systemctl --user is-active plasma-plasmashell.service", mostra=False)[1].strip()
        log(rot, "· de volta em", v, "s ·", L[:8], "· marca antes", m, "· avisos ao nascer", avisos_volta() - n)
        confere(f"{rot}: as janelas voltam sozinhas, com foco e minimização", i is not None and m == "1" and v is not None and g == p0 and viva == "active" and marca() == "0" and L[-1][1] == "outra", f"{alvo} {i} {m} {v} {g} {viva}")
        time.sleep(6); fixar(); longe()
    R = "systemctl --user restart --no-block plasma-plasmashell.service"; K = "systemctl --user kill -s KILL plasma-plasmashell.service"
    rodada("reinício, janela normal, mouse em área neutra", "Um", R, False, "normal"); rodada("reinício, janela minimizada, mouse em área neutra", "Dois", R, False, "minimizada"); rodada("reinício, mouse parado", "Um", R, True, "parado")
    rodada("queda do Plasma, janela normal", "Um", K, False, "queda"); rodada("queda do Plasma, minimizada, mouse parado", "Dois", K, True, "queda-min")
    log("Plasma depois das quedas:", vm("systemctl --user show plasma-plasmashell.service -p NRestarts -p Result; coredumpctl list --no-legend 2>/dev/null | tail -3", mostra=False)[1])
def alheio():
    """nascer sem espiada pendente não toca no realce dos outros"""
    n = avisos_volta(); PL(); confere("início sem realce: nada é pedido, nada muda", avisos_volta() == n and frente() == "outra", f"{n} {avisos_volta()}")
    i = consulta('for (const w of workspace.windowList()) if (w.caption === "Um") SAI(w.internalId);')[-1]
    ped = lambda l: ui(f"busctl --user call org.kde.KWin.HighlightWindow /org/kde/KWin/HighlightWindow org.kde.KWin.HighlightWindow highlightWindows as {l}", mostra=False)
    ped(f"1 '{i}'"); a = frente(); PL(); b = frente(); ped("0"); c = frente(); confere("o realce pedido por outro componente continua depois do reinício", a == b == "Um" and c == "outra", f"{a} {b} {c}")
def reverter_espiando():
    """a volta das preferências com a espiada ativa"""
    p0 = pilha(); c = abre(); anda_ate(mini(c, 0, 3)); a = frente("4-antes"); r = ui("serraos-pure-glass miniaturas voltar", 60)[1]; b = frente("4-depois", 1); time.sleep(17); fixar(); g = frente(); confere("voltar com a espiada ativa: as janelas reaparecem", a in CORES and g == "outra" and pilha() == p0 and marca() == "0", f"{a} {b} {g} {pilha()} {r}")
    confere("e as chaves voltam como eram, a que não existia some", chaves() == k0, f"{k0} → {chaves()}")
    c = abre(); anda_ate(mini(c, 0, 3)); confere("com a preferência desligada não há espiada", c and frente() == "outra" and marca() == "0", c); longe()
    # quem tinha outros valores
    vm("systemctl --user stop plasma-plasmashell.service", mostra=False); G = vm("awk '/^\\[/{g=$0} /^highlightWindows=/{print g}' " + APP + " | head -1", mostra=False)[1].strip()
    g = " ".join(f"--group {x}" for x in G.strip("[]").split("][")); vm(f"kwriteconfig6 --file ~/.config/plasma-org.kde.plasma.desktop-appletsrc {g} --key indicateAudioStreams true; kwriteconfig6 --file ~/.config/plasma-org.kde.plasma.desktop-appletsrc {g} --key highlightWindows --delete; systemctl --user start plasma-plasmashell.service", mostra=False); time.sleep(16); k = chaves()
    ui("serraos-pure-glass miniaturas ativar", 60); time.sleep(12); k2 = chaves(); ui("serraos-pure-glass miniaturas voltar", 60); time.sleep(12); confere("com outros valores de antes: voltam os de antes", k2.count("=") == 3 and "highlightWindows=true" in k2 and chaves() == k and "indicateAudioStreams=true" in k and "highlight" not in k, f"{k} → {k2} → {chaves()}")
    vm(f"systemctl --user stop plasma-plasmashell.service; kwriteconfig6 --file ~/.config/plasma-org.kde.plasma.desktop-appletsrc {g} --key indicateAudioStreams --delete; kwriteconfig6 --file ~/.config/plasma-org.kde.plasma.desktop-appletsrc {g} --key highlightWindows false; systemctl --user start plasma-plasmashell.service", mostra=False); time.sleep(16)
    ui("serraos-pure-glass miniaturas ativar", 60); time.sleep(16); fixar(); log(chaves())
def video_():
    """vídeo: os comandos não espiam"""
    fechar_j(); vm("pkill konsole", mostra=False); fx(pag(*A), 18); abrir("konsole"); time.sleep(5)
    script_kwin('for (const w of workspace.windowList()) if (w.resourceClass.indexOf("firefox") >= 0) w.frameGeometry = {x: 800, y: 300, width: 900, height: 600}; else if (w.resourceClass.indexOf("konsole") >= 0) { workspace.activeWindow = w; w.frameGeometry = {x: 700, y: 200, width: 1100, height: 800}; }'); time.sleep(1.5)
    longe(); foto("som-depois", 0.4); recortar("som-depois", (980, 1350, 1580, 1440)); foto("cena", 0.1); ORIG[:] = [abrir_img("cena").getpixel((850, 780))]; p0 = pilha()
    pairar(W, 2); c = card(1); t = pt(c, 0, "toca")
    for k in range(9): mover(round(W[0] + (t[0] - W[0]) * k / 8), round(W[1] + (t[1] - W[1]) * k / 8)); time.sleep(0.03)
    a = frente("5-no-botao"); clicar(*t); time.sleep(1); x = anda("A"); b = frente(); clicar(*t); time.sleep(1); y = anda("A"); confere("da Dock ao botão de pausa: pausa e retoma sem espiar nem ativar", a == b == "outra" and x[0] is False and y[0] and pilha() == p0, f"{a} {b} {x} {y}")
    v0, v1 = pt(c, 0, "vol", 100), pt(c, 0, "vol", 40); mover(*v0); time.sleep(0.2); botao(True)
    for k in range(1, 13): mover(round(v0[0] + (v1[0] - v0[0]) * k / 12), v0[1]); time.sleep(0.04)
    i = pt(c, 0, "img"); [(mover(v1[0], round(v1[1] + (i[1] - v1[1]) * k / 8)), time.sleep(0.05)) for k in range(9)]; a = frente("5-arraste"); botao(False); time.sleep(0.8); g = fl("Oceano")["vol"]; confere("arrastar o volume por cima da imagem: muda o volume e não espia", a == "outra" and g != "100%" and pilha() == p0, f"{a} {g} {pilha()}"); longe()
    pairar(W, 2); anda_ate(pt(c, 0, "img")); foto("5-espiando", 0.6); confere("a imagem do vídeo mostra a janela do vídeo", marca() == "1" and frente() != "outra"); longe(); confere("e sair devolve", frente() == "outra" and pilha() == p0, pilha())
def som_():
    """sem o ícone de som na Dock"""
    q, x = igual("som-antes", "som-depois", (240, 14, 262, 46), 40); log("lugar do ícone de som, antes e depois:", x)
    v = fl("Oceano"); ativar_j("Konsole"); clicar(1228, 1376); time.sleep(1.5); b = fl("Oceano"); confere("clicar onde ele ficava: é a Dock, e nada fica mudo", b["mudo"] is False and "Oceano" in quem(), f"{v} {b} {quem()}"); ativar_j("Konsole")
    n1 = tabs_no_firefox(); confere("o Tab segue direto para o próximo item", n1 == 1, f"0.7.2: {n0} · agora: {n1}")
    def pelo_menu(nome):
        longe(); clicar(*W, botao="right"); time.sleep(1.5); foto(nome, 0.2); recortar(nome, (900, 700, 1700, 1440)); clicar(1250, 1189); time.sleep(1.2); teclas("esc"); teclas("esc"); return [z["mudo"] for z in tudo()["fluxos"]]
    a = pelo_menu("6-menu-1"); pairar(W, 2); F("6-mudo-na-miniatura"); b = pelo_menu("6-menu-2"); confere("uma janela: Silenciar no menu, e de novo para desfazer", a == [True] and b == [False], f"{a} {b}")
    fx(pag(*B), 14); pairar(W, 2); c = card(); s = sit(); F("6-duas"); confere("duas ambíguas: compacto", s == "compacto" and c and abs(c[3] - 174) < 1, f"{s} {c}"); a = pelo_menu("6-menu-3"); b = pelo_menu("6-menu-4"); confere("duas ambíguas: o menu silencia o aplicativo inteiro, e de novo desfaz", a == [True, True] and b == [False, False], f"{a} {b}")
    janela("Poente", "w.closeWindow();"); time.sleep(2.5); pairar(W, 2); c = card(1); confere("de volta a uma: os controles voltam", sit() == "janela" and abs(c[3] - 249) < 1, f"{sit()} {c}"); longe()
def integrado():
    """calendário, Central, tela cheia e imagens"""
    central_ok("candidata"); n = len(CAL()); clicar(1280, 20); time.sleep(1.2); a = CAL()[-1:]; foto("7-calendario", 0.2); teclas("esc"); time.sleep(0.8); b = CAL()[-1:]; confere("o calendário abre e fecha", len(CAL()) >= n + 2 and "aberta" in a[0] and "fechada" in b[0], f"{a} {b}")
    longe(); pairar(W, 2); n = fluxos(); longe(); time.sleep(1.5); confere("aberto há uma imagem ao vivo; fechado, nenhuma", n == "1" and fluxos() == "0", f"{n} {fluxos()}"); gasto("candidata, em repouso:", 15)
    script_kwin('for (const w of workspace.windowList()) if (w.caption.indexOf("Oceano") == 0) { workspace.activeWindow = w; w.fullScreen = true; }'); time.sleep(3); mover(*W); time.sleep(2); a = dica(); mover(1204, 1200); time.sleep(0.5); confere("em tela cheia nada aparece nem espia", a is None and dica() is None and marca() == "0", a); fx_fim(); vm("pkill konsole", mostra=False)
for f in (usar, teclado, recuperar, alheio, reverter_espiando, video_, som_, integrado): bloco(f)
vm("journalctl --user -b --no-pager -o cat | grep -E 'org/serraos/miniaturas|(TypeError|ReferenceError)' | sort | uniq -c | sort -rn | head -20"); erros("candidata")

log("######## 9. volta à 0.7.2")
fx_fim(); fechar_j(); r = ui("serraos-pure-glass miniaturas voltar", 60)[1] + antigos("serraos-pure-glass"); confere("os dois passos da volta", "voltaram ao que eram" in r and "serraos-pure-glass 0.7.2-1" in r, r[-400:]); novo_login(); guardar("volta"); d = compara("antes", "volta"); longe(); foto("9-dock", 0.4); recortar("9-dock", (980, 1350, 1580, 1440))
confere("configuração, topo, fixados e Dock como no começo", d == "" and chaves() == k0 and no_topo() == t0 and igual("0-dock", "9-dock", (0, 0, 600, 90))[0] == 0, d + igual("0-dock", "9-dock", (0, 0, 600, 90))[1])
abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F("9-nativo-dolphin"); longe(); q, x = igual("0-nativo-dolphin", "9-nativo-dolphin", (0, 0, 920, 300), 40); confere("o seletor da 0.7.2 voltou", q < 3000 and vm("ls /usr/lib/qt6/qml/org/serraos | grep -c miniaturas; ls ~/.local/share/serraos-pure-glass | grep -c dock-antes", mostra=False)[1].split() == ["0", "0"], x); vm("pkill dolphin", mostra=False)

log("######## 10. perfil que ativa a candidata do zero")
candidata(); ui("serraos-pure-glass desativar", 60); time.sleep(16); r = ui("serraos-pure-glass ativar", 90)[1]; time.sleep(16); confere("ativar do zero já traz as duas preferências", "Pure Glass ativo" in r and "highlightWindows=true" in chaves() and "indicateAudioStreams=false" in chaves() and "groupedTaskVisualization=0" in chaves(), chaves()); ui("serraos-pure-glass miniaturas voltar", 60); time.sleep(12); confere("e voltar sem anotação deixa o que a 0.7.2 escrevia", "highlightWindows=false" in chaves() and "indicateAudioStreams" not in chaves() and "groupedTaskVisualization=1" in chaves(), chaves())
import glob
for f in glob.glob("previa/r07-7-*.png"):
    if any(k in f for k in ("agora", "qual", "tab-", "cena", "cmd")): os.remove(f)
fim()
