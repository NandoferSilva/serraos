#!/usr/bin/env python3
"""Pedido do Fernando no teste do PC: com o mouse na miniatura, ver aquela janela na frente; sair devolve; clicar ativa.
Mede o recurso nativo do Plasma (highlightWindows + efeito do KWin), que a Dock hoje deixa desligado. Só dados de teste."""
import os, sys
AQUI4 = os.path.dirname(os.path.abspath(__file__)); FONTE = open(os.path.join(AQUI4, "..", "min-03", "prova.py")).read()
exec(compile(FONTE[:FONTE.index("\npreparar(com_prova=False)")], os.path.join(AQUI4, "..", "min-03", "prova.py"), "exec"))
CORES = {"Um": (179, 38, 30), "Dois": (30, 88, 179), "Tres": (30, 158, 74)}; G4 = "x: 800, y: 300, width: 900, height: 600"
def opcao(v, qual="highlightWindows"):
    vm("cat > ~/o.js <<'J'\nfor (const p of panels()) for (const w of p.widgets()) if (w.type === 'org.kde.plasma.icontasks') { w.currentConfigGroup = ['General']; w.writeConfig('" + qual + "', " + str(v).lower() + "); print(w.readConfig('" + qual + "')); }\nJ", mostra=False)
    log("opção:", qual, ui('busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s "$(cat ~/o.js)"', mostra=False)[1]); time.sleep(1)
def frente(nome="agora", espera=0.6):
    """que janela se vê no meio da tela: pela cor"""
    time.sleep(espera); foto(nome, 0.1); p = abrir_img(nome).getpixel((850, 780))
    for k, c in CORES.items():
        if max(abs(p[i] - c[i]) for i in range(3)) < 12: return k
    return "outra" if ORIG and max(abs(p[i] - ORIG[0][i]) for i in range(3)) < 6 else f"? {p}"
ORIG = []
def pilha(): return consulta('for (const w of workspace.stackingOrder) if (w.normalWindow && w.resourceClass.indexOf("plasmashell") < 0) SAI(w.caption + (w.minimized ? " (min)" : ""));')
def arrumar():
    script_kwin('for (const w of workspace.windowList()) { if (["Um", "Dois", "Tres"].indexOf(w.caption) >= 0) { w.minimized = false; w.frameGeometry = {' + G4 + '}; } else if (w.resourceClass.indexOf("konsole") >= 0) { w.frameGeometry = {x: 700, y: 200, width: 1100, height: 800}; workspace.activeWindow = w; } }'); time.sleep(1.5)
def volta(rot, ref="inicio"):
    longe(); time.sleep(0.6); foto("volta", 0.2); d = igual(ref, "volta", (600, 150, 1900, 1050), 14); return d[0] < 4000, f"{rot}: {d}"
def abre(n=3): pairar(J, 1.4); return card(n)

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.miniaturas.debug=true\\n' > ~/.config/QtProject/qtlogging.ini; curl -fsS http://10.0.2.2:8099/janelas.qml -o ~/janelas.qml")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); fx_preparar()
vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep miniaturas | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 4", 300)
r = ui("serraos-prova-miniaturas ativar", 60)[1]; confere("ativar", "Prova ativa" in r, r); time.sleep(18); fixar(); vm("pkill dolphin; pkill konsole", mostra=False)
log("efeito do KWin:", ui("busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s highlightwindow")[1])
abrir_j("Um", "Dois", "Tres"); abrir("konsole"); time.sleep(6); arrumar(); PL(); arrumar(); J = icone("Tres")
longe(); foto("inicio", 0.5); ORIG.append(abrir_img("inicio").getpixel((850, 780))); log("no meio, no começo:", ORIG); p0, q0 = pilha(), quem(); log("pilha:", p0, "ativa:", q0)

log("######## desligada (como hoje)"); opcao(False); c = abre(); confere("o seletor abre", c is not None, c); mover(*mini(c, 0, 3)); confere("desligada: passar na miniatura não mexe nas janelas", frente() == "outra", frente())
log("######## ligada"); longe(); opcao(True); c = abre(); a = frente(); confere("só o ícone da Dock: nada muda", a == "outra", a)
V = []
for i in (0, 1, 2): mover(*mini(c, i, 3)); V.append(frente(f"olhar-{i}")); log(i, V[-1], "seletor", dica() is not None)
confere("cada miniatura mostra a sua janela", sorted(V) == ["Dois", "Tres", "Um"], V)
confere("a janela ativa e a ordem não mudam enquanto se olha", pilha() == p0 and quem() == q0, f"{pilha()} {quem()}")
ok, d = volta("ao sair"); confere("ao sair, tudo volta", ok and pilha() == p0 and quem() == q0, d); longe()

log("######## no meio da troca, quadro a quadro"); c = abre(); mover(*mini(c, 0, 3)); time.sleep(0.8); mover(*mini(c, 1, 3)); T = [frente(f"troca-{k}", 0) for k in range(6)]; log("da primeira para a segunda:", T); longe()
log("######## vaivém rápido")
c = abre()
for k in range(24): mover(*mini(c, k % 3, 3)); time.sleep(0.05 + (k % 4) * 0.03)
ok, d = volta("depois do vaivém"); confere("vaivém rápido: tudo volta", ok, d)
c = abre()
for k in range(3):
    c = c or abre(); mover(*mini(c, k, 3)); time.sleep(0.12); mover(1280, 500); time.sleep(0.4)
    c = abre()
ok, d = volta("entradas curtas"); confere("entradas curtas: tudo volta", ok, d)

log("######## Esc, menu e minimizada")
c = abre(); mover(*mini(c, 0, 3)); a = frente(); teclas("esc"); time.sleep(1); foto("esc", 0.2); log("depois de Esc, mouse parado: seletor", dica(), "frente", frente()); ok, d = volta("Esc"); confere("Esc com o mouse na miniatura: volta", ok, d)
c = abre(); mover(*mini(c, 0, 3)); time.sleep(0.5); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "right"}}]}}); time.sleep(0.05); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "right"}}]}}); time.sleep(1); foto("menu", 0.2); log("com o menu aberto:", frente()); teclas("esc"); time.sleep(0.6); ok, d = volta("menu"); teclas("esc"); ok, d = volta("menu"); confere("menu do botão direito, cancelado: volta", ok, d)
minimizar_j("Um"); time.sleep(1); longe(); foto("inicio-min", 0.3); p1 = pilha(); c = abre(); V = []
for i in (0, 1, 2): mover(*mini(c, i, 3)); V.append(frente(f"min-{i}"))
confere("janela minimizada também aparece", sorted(V) == ["Dois", "Tres", "Um"], V); ok, d = volta("minimizada", "inicio-min"); confere("e continua minimizada depois", ok and pilha() == p1, f"{d} {pilha()}"); minimizar_j("Um", False); arrumar()

log("######## outra área de trabalho virtual")
r = consulta('workspace.createDesktop(1, "Outra"); const o = workspace.desktops[1]; for (const w of workspace.windowList()) if (w.caption === "Um") { w.desktops = [o]; } SAI(workspace.desktops.length);'); time.sleep(1.5); c = abre(); log("áreas", r, "seletor", c, dica()); log("miniaturas:", [(mover(*mini(c, i, 3)), frente(f"area-{i}"))[1] for i in range(3)]); longe(); time.sleep(0.5)
script_kwin('for (const w of workspace.windowList()) if (w.caption === "Um") w.desktops = [workspace.desktops[0]]; workspace.removeDesktop(workspace.desktops[1]);'); time.sleep(1.5); arrumar()

log("######## clicar e fechar")
c = abre(); mover(*mini(c, 1, 3)); a = frente(); clicar(*mini(c, 1, 3)); time.sleep(1.2); b = frente("clique"); q = quem(); confere("clicar: a janela vista vira a ativa e fica", a == b == q and dica() is None, f"{a} {b} {q}"); longe(); confere("e continua na frente ao tirar o mouse", frente() == a, frente())
arrumar(); longe(); foto("inicio-2", 0.3); c = abre(); mover(*mini(c, 0, 3)); a = frente(); clicar(*xis(c, 0)); time.sleep(1.2); foto("fechou", 0.2); log("fechou", a, "resta", lista_j(), "vê-se", frente(), "seletor", dica()); ok, d = volta("fechar", "inicio-2"); confere("fechar pelo ×: volta e só aquela janela saiu", ok and a not in lista_j() and len(lista_j()) == 3, f"{d} {lista_j()}")
c = abre(2); mover(*mini(c, 0, 2)); time.sleep(0.4); clicar(*xis(c, 0)); time.sleep(1.2); c = card(1); clicar(*xis(c, 0)) if c else None; time.sleep(1.5); ok, d = volta("fechar todas", "inicio-2"); confere("fechar todas em seguida: as outras janelas voltam", ok, f"{d} {lista_j()}")

log("######## tela cheia, vídeo de uma janela e queda do Plasma")
abrir_j("Um", "Dois"); arrumar(); PL(); arrumar(); J = icone("Dois"); longe(); foto("inicio-3", 0.3)
c = abre(2); mover(*mini(c, 0, 2)); time.sleep(0.6); a = frente(); ui(PLASMA, mostra=False); time.sleep(3); log("Plasma reiniciado enquanto se olhava", a, "· vê-se:", frente("queda")); time.sleep(16); fixar(); ok, d = volta("queda do Plasma", "inicio-3"); confere("Plasma reiniciado no meio: as janelas voltam sozinhas", ok, d)
J = icone("Dois"); c = abre(2); mover(*mini(c, 0, 2)); time.sleep(0.5); ok, d = volta("depois da queda", "inicio-3"); confere("passar e sair de novo: normal", ok, d); fechar_j()
fx(pag(*A), 16); script_kwin('for (const w of workspace.windowList()) if (w.resourceClass.indexOf("firefox") >= 0) w.frameGeometry = {x: 800, y: 300, width: 900, height: 600}; else if (w.resourceClass.indexOf("konsole") >= 0) { workspace.activeWindow = w; w.frameGeometry = {x: 700, y: 200, width: 1100, height: 800}; }'); time.sleep(1.5); W = (1204, 1400); pairar(W, 2); c = card(1); foto("video-0", 0.2)
mover(*pt(c, 0, "img")); time.sleep(0.8); foto("video-1", 0.2); ap(pt(c, 0, "toca")); foto("video-2", 0.2); confere("vídeo: pausar enquanto se olha, sem trazer a janela", pagina("A") and pagina("A")["parado"] and "Oceano" not in quem(), f"{pagina('A')} {quem()}")
arrasta(pt(c, 0, "vol", 100), pt(c, 0, "vol", 40), (1280, 700)); time.sleep(0.8); longe(); foto("video-3", 0.3); q, x = igual("video-0", "video-3", (600, 150, 1900, 1050), 14); confere("arrastar o volume e sair do cartão: volta", q < 4000, x)
log("######## o ícone de som sobre o aplicativo")
dbus("Play"); time.sleep(3); longe(); foto("som-com", 0.3); recortar("som-com", (980, 1350, 1580, 1440))
opcao(False, "indicateAudioStreams"); time.sleep(1.5); longe(); foto("som-sem", 0.3); recortar("som-sem", (980, 1350, 1580, 1440)); log("na Dock, com e sem:", ImageChops.difference(Image.open("previa/r07-7-som-com.png").convert("RGB"), Image.open("previa/r07-7-som-sem.png").convert("RGB")).convert("L").getbbox())
pairar(W, 2); c = card(1); F("som-sem-cartao"); confere("sem o ícone: pausa e volume continuam na miniatura", c is not None and dica()[3] > 230, f"{dica()} {sit()}"); clicar(*pt(c, 0, "mudo")); time.sleep(1.5); F("som-mudo"); confere("sem o ícone: silenciar pela miniatura funciona", bool([x for x in tudo()["fluxos"] if x["mudo"]]), tudo()["fluxos"]); clicar(*pt(c, 0, "mudo")); time.sleep(1)
longe(); mover(*W); time.sleep(0.3)
for x in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": x, "button": "right"}}]}}); time.sleep(0.05)
time.sleep(1.5); foto("som-menu", 0.2); recortar("som-menu", (900, 700, 1700, 1440)); teclas("esc"); time.sleep(0.5); teclas("esc"); opcao(True, "indicateAudioStreams")
longe(); script_kwin('for (const w of workspace.windowList()) if (w.resourceClass.indexOf("firefox") >= 0) { workspace.activeWindow = w; w.fullScreen = true; }'); time.sleep(3); mover(*W); time.sleep(2); confere("tela cheia: nada aparece", dica() is None, dica()); fx_fim()
opcao(False); ui("serraos-prova-miniaturas desativar", 60); time.sleep(18)
import glob
for f in glob.glob("previa/r07-7-*.png"):
    if any(k in f for k in ("agora", "volta", "qual", "tab-agora")): os.remove(f)
fim()
