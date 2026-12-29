"""0.7.8: o volume sob demanda. O alto-falante abre uma coluna sobre a imagem, dentro do cartão. Só dados de teste."""
def aperta(x, b="left"): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": x, "button": b}}]}})
def roda_(p, n):
    """n estalos da roda sobre p; n > 0 é para cima"""
    mover(*p); time.sleep(0.3)
    for _ in range(abs(n)): aperta(True, "wheel-up" if n > 0 else "wheel-down"); aperta(False, "wheel-up" if n > 0 else "wheel-down"); time.sleep(0.08)
    time.sleep(1.1)
def do_meio(p): mover(*p); time.sleep(0.3); aperta(True, "middle"); aperta(False, "middle"); time.sleep(1.1)
def niv(t="Oceano"): return int(fl(t)["vol"][:-1])
def por_fora(v): vm(f"for i in $(pactl list short sink-inputs | cut -f1); do pactl set-sink-input-volume $i {v}%; done", mostra=False); time.sleep(1.2)
def perto(a, b, d=1): return abs(a - b) <= d
def firme(t="Oceano"):
    """os ícones fixados estão no lugar? Uma vez a VM subiu sem dois deles, e tudo o que mira a Dock errava"""
    J = icone(t)
    if not J or abs(J[0] - W[0]) > 20: log("ícones fora do lugar:", J, W); fixar(); time.sleep(8); log("agora:", icone(t))
def v1():
    """uma janela: abrir, ajustar, silenciar e fechar"""
    for v_ in range(5):       # a intermitência conhecida de anterior e próximo: abre de novo até ver
        fx(pag(*A), 18); a_100(); firme(); pairar(W, 2); c = card(1); k = comandos("cmd", c, 1)
        if k and "prox" in k[0]: break
        longe(); fx_fim()
    q0, l0 = quem(), lista_j(); som_, img, x_, toca = (pt(c, 0, o) for o in ("som", "img", "x", "toca")); mover(round(c[0] + 40), toca[1]); time.sleep(0.6); F("V1-fechada", R1); foto("v-a", 0.1)
    espia(3.5); t0 = time.time(); reto((toca[0], toca[1]), som_, 8, 0.02); clicar(*som_); time.sleep(0.5); VOL_[0] = 0; col = pt(c, 0, "vol", 100); reto(som_, col, 14, 0.03); time.sleep(max(0, 4 - (time.time() - t0))); s = espiou()
    confere("clique no alto-falante abre a coluna, sem mexer no som", volume_aberto() and niv() == 100 and not fl("Oceano")["mudo"], fl("Oceano")); confere("do alto-falante até a coluna, nenhuma espiada", "1×" not in s, s)
    F("V1-aberta-100", R1); foto("v-b", 0.1); confere("abrir não move nada: mesmo cartão e mesma linha de botões", card(1) == c and igual("v-a", "v-b", (round(c[0] + 90), round(c[1] + 206), round(c[0] + 210), round(c[1] + 240)), 40)[0] < 12, f"{card(1)} {c}")
    V = {z: pt(c, 0, "vol", z) for z in (0, 25, 30, 50, 62, 100)}; M = pt(c, 0, "mudo"); ap(V[62]); F("V1-aberta-62", R1); a = niv(); ap(V[30]); b = niv(); confere("clicar na trilha leva ao ponto", perto(a, 62, 2) and perto(b, 30, 2), f"{a} {b}")
    espia(3.0); dentro = arrasta(V[30], (V[100][0], V[100][1] - 8), (V[100][0] - 260, round(c[1] - 120))); g = niv(); time.sleep(1.5); s = espiou(); confere("arrastar para cima aumenta, e sair do cartão no arraste não vaza", g == 100 and dentro and quem() == q0 and "1×" not in s, f"{g} {quem()} {s}")
    if not dica(): pairar(W, 2); c = card(1); clicar(*som_); time.sleep(0.7)      # soltar fora do cartão deixa o seletor ir embora
    ap(V[30]); por_ = niv(); mover(*V[30]); time.sleep(0.2); aperta(True); mover(V[30][0], V[30][1] - 4); time.sleep(0.4); aperta(False); time.sleep(1); g = niv(); confere("precisão: 4 px são poucos pontos", 3 <= g - por_ <= 8, f"{por_} → {g}")
    n = niv(); ap(M); e = fl("Oceano"); F("V1-mudo", R1); confere("Mudo silencia e guarda o nível", e["mudo"] and perto(int(e["vol"][:-1]), n), e); ap(V[50]); e = fl("Oceano"); confere("ajustar mudo continua mudo", e["mudo"] and perto(int(e["vol"][:-1]), 50, 2), e); ap(M); e = fl("Oceano"); confere("Ativar devolve o som, no nível novo", not e["mudo"] and perto(int(e["vol"][:-1]), 50, 2), e)
    ap(V[0]); e = fl("Oceano"); F("V1-zero", R1); confere("volume zero não é mudo", e["vol"] == "0%" and not e["mudo"], e); ap(V[50]); confere("e sai do zero", perto(niv(), 50, 2), niv())
    por_fora(25); mover(*M); time.sleep(0.5); foto("v-c", 0.2); p = abrir_img("v-c").getpixel(V[25]); F("V1-de-fora-25", R1); confere("mudança feita fora aparece na coluna", min(p[:3]) > 225, p); por_fora(130); F("V1-de-fora-130", R1); a = niv(); roda_(V[50], 2); b = niv(); roda_(V[50], -2); d = niv(); confere("acima de 100%: daqui não sobe, só desce", a == b == 130 and perto(d, 126), f"{a} {b} {d}"); por_fora(50)
    roda_(V[50], 3); a = niv(); roda_(som_, -5); b = niv(); confere("a roda ajusta 2% por estalo, na coluna e no alto-falante", perto(a, 56) and perto(b, 46) and volume_aberto(), f"{a} {b}")
    clicar(*som_); time.sleep(0.6); a = volume_aberto(); roda_(som_, 2); b = volume_aberto(); confere("o alto-falante fecha; a roda nele abre e ajusta", not a and b and perto(niv(), 50), f"{a} {b} {niv()}")
    do_meio(som_); e = fl("Oceano"); a = volume_aberto(); do_meio(V[50]); e2 = fl("Oceano"); clicar(*som_); time.sleep(0.6); do_meio(som_); e3 = fl("Oceano"); b = volume_aberto(); do_meio(som_); e4 = fl("Oceano"); confere("o botão do meio silencia direto, e a janela fica", [z["mudo"] for z in (e, e2, e3, e4)] == [True, False, True, False] and a and not b and lista_j() == l0, f"{[z['mudo'] for z in (e, e2, e3, e4)]} {a} {b} {lista_j()}")
    R = {}
    for nome, p in (("imagem", img), ("×", x_), ("pausa", toca), ("título", (x_[0] - 120, x_[1])), ("rodapé", (round(c[0] + 40), toca[1]))):
        clicar(*som_); time.sleep(0.6); a = volume_aberto(); clicar(*p); time.sleep(0.9); R[nome] = (a, volume_aberto(), dica() is not None, quem() == q0, lista_j() == l0, anda("A")[0], marca())
    confere("clique fora só recolhe: nem ativa, nem fecha, nem pausa, nem espia", all(v == (True, False, True, True, True, True, "0") for v in R.values()), R)
    clicar(*som_); time.sleep(0.6); clicar(*img); time.sleep(0.5); a = marca(); reto(img, (img[0] - 50, img[1])); time.sleep(0.6); b = marca(); confere("a espiada volta quando o ponteiro anda de novo na imagem", a == "0" and b == "1", f"{a} {b}")
    pairar(W, 2); c = card(1); clicar(*pt(c, 0, "som")); time.sleep(0.6); a = volume_aberto(); longe(); b = volume_aberto(); pairar(W, 2); F("V1-reaberta", R1); confere("sair do seletor fecha a coluna, e ela não volta sozinha", a and not b and not volume_aberto(), f"{a} {b}"); VOL_[0] = None
def v2():
    """duas fontes: uma coluna por vez, cada uma no seu som; teclado"""
    fx(pag(*A), 18); fx(pag(*B), 22, "ff2"); a_100(); firme(); pairar(W, 2); c = card(); q = qual(c); a, b = q.index("A"), q.index("B"); SA, SB = pt(c, a, "som"), pt(c, b, "som")
    arrasta(pt(c, a, "vol", 100), pt(c, a, "vol", 40)); u, v = fl("Oceano"), fl("Poente"); F("V2-uma-aberta", R1); confere("arrastar o volume de uma fonte não altera a outra", perto(int(u["vol"][:-1]), 40, 2) and v["vol"] == "100%" and not u["mudo"] and not v["mudo"], f"{u['vol']} {v['vol']}")
    clicar(*SB); time.sleep(0.7); n = [x.split("volume:")[1].strip() for x in min_log() if "volume:" in x][-3:]; VOL_[0] = b; F("V2-a-outra", R1); confere("abrir a outra fecha a primeira, num clique só", volume_aberto() and "fechado" not in n[-2:] and n[-1] != n[-2], n)
    ap(pt(c, b, "vol", 70)); ap(pt(c, b, "mudo")); u, v = fl("Oceano"), fl("Poente"); confere("e o ajuste e o mudo são os dela", perto(int(u["vol"][:-1]), 40, 2) and not u["mudo"] and perto(int(v["vol"][:-1]), 70, 2) and v["mudo"], f"{u} {v}"); ap(pt(c, b, "mudo"))
    for t_, n_ in (("claro", "medium"), ("claro", "high"), ("escuro", "high"), ("escuro", "off")):
        longe(); tema(t_); nivel(n_); pairar(W, 2); c = card(); clicar(*pt(c, a, "som")); time.sleep(0.7); F(f"V2-{t_}-{n_}", R1)
    longe(); nivel("medium"); VOL_[0] = None
    # teclado: Enter abre e leva ao nível; setas ajustam; Tab vai ao Mudo; Esc recolhe e devolve ao alto-falante
    t = {"A": "Oceano", "B": "Poente"}; por_fora(50); pairar(W, 2); c = card(); k = comandos("cmd", c, 2); longe(); q0 = quem(); dock_ate(W); teclas("ret"); time.sleep(1.2); f0 = len(focos()); [(teclas("tab"), time.sleep(0.3)) for _ in range(1 + len(k[0]))]; teclas("ret"); time.sleep(0.6); f = focos()[f0:]; F("V2-teclado-nivel", R1); g = volume_aberto(); teclas("up", "up"); time.sleep(1.1); x, y = niv(t[q[0]]), niv(t[q[1]]); confere("teclado: Enter no alto-falante abre no nível, e as setas ajustam só aquela fonte", f == ["0"] + ["0 " + z for z in k[0]] + ["0 vol"] and g and perto(x, 60) and perto(y, 50), f"{f} {g} {x} {y}")
    teclas("tab"); time.sleep(0.4); F("V2-teclado-mudo", R1); teclas("ret"); time.sleep(1.1); m1 = fl(t[q[0]])["mudo"]; teclas("ret"); time.sleep(1.1); m2 = fl(t[q[0]])["mudo"]; teclas("esc"); time.sleep(0.7); f = focos()[-1]; a1, d1 = volume_aberto(), dica(); F("V2-teclado-esc", R1); teclas("ret"); time.sleep(0.6); a2 = volume_aberto(); teclas("tab", "tab", "tab"); time.sleep(0.6); a3, f3 = volume_aberto(), focos()[-1]; confere("Tab chega ao Mudo e Enter alterna; o primeiro Esc fecha só a coluna", m1 and not m2 and f == "0 som" and not a1 and d1 is not None, f"{m1} {m2} {f} {a1} {d1}"); confere("sair da coluna pelo Tab a fecha e segue para a outra janela", a2 and not a3 and f3.startswith("1"), f"{a2} {a3} {f3}")
    teclas("esc"); time.sleep(0.8); d2 = dica(); teclas("esc"); time.sleep(0.8); confere("o segundo Esc fecha o seletor, e o terceiro devolve o teclado", d2 is None and quem() == q0, f"{d2} {quem()} {q0}"); longe()
def v3():
    """a fonte some ou muda no meio"""
    fx(pag(*A), 18); fx(pag(*B), 22, "ff2"); a_100(); firme(); pairar(W, 2); c = card(); q = qual(c); a = q.index("A"); P = {z: pt(c, a, "vol", z) for z in (100, 80, 40, 10)}; mover(*P[100]); time.sleep(0.2); aperta(True); mover(*P[80]); time.sleep(0.8); x = niv(); janela("Oceano", "w.closeWindow();"); time.sleep(2.5); c1 = card(1); mover(*P[40]); time.sleep(0.2); mover(*P[10]); time.sleep(0.5); aperta(False); time.sleep(1.2); y = fl("Poente"); F("V3-fechou-no-arraste", R1)
    confere("a janela fecha no arraste: a coluna some, e a que toma o lugar não muda", perto(x, 80) and y["vol"] == "100%" and not y["mudo"] and anda("B")[0] and not volume_aberto() and medidas(c1, 302, 249), f"{x} {y} {c1} {volume_aberto()}"); VOL_[0] = None; longe(); fx_fim()
    fx(pag(*A), 18); a_100(); pairar(W, 2); c = card(1); pt(c, 0, "vol", 50); g = volume_aberto(); fx(pag("P", "Roteiros da serra"), 9); s1 = sit(); d = dica(); c2 = card(); F("V3-ficou-ambigua", R1); confere("abre a segunda janela: a coluna fecha, e o seletor vira compacto", g and not volume_aberto() and s1 == "compacto" and (d is None or c2 is None or medidas(c2, 441, 174)), f"{g} {s1} {c2}"); VOL_[0] = None; longe()
    # o mesmo com a coluna fechada e o ponteiro no mesmo lugar: o seletor fica ou sai igual?
    janela("Roteiros", "w.closeWindow();"); time.sleep(2.5); pairar(W, 2); c = card(1); mover(*pt(c, 0, "som")); time.sleep(0.6); fx(pag("P", "Roteiros da serra"), 9); d2 = dica(); c3 = card(); log("a segunda abre com o ponteiro no alto-falante · com a coluna:", d, c2, "· sem a coluna:", d2, c3); confere("a permanência do seletor é a mesma com e sem a coluna", (c2 is None) == (c3 is None), f"{c2} {c3}"); longe()
    janela("Roteiros", "w.closeWindow();"); time.sleep(2.5); pairar(W, 2); c = card(1); pt(c, 0, "vol", 50); g = volume_aberto(); dbus("Pause"); n = None
    for k in range(40):
        time.sleep(1)
        if not [z for z in tudo()["fluxos"]]: n = k; break
    time.sleep(0.6); F("V3-som-acabou", R1); log("depois de pausar, o Firefox soltou o som em", n, "s"); confere("se o som acaba, a coluna fecha; se só pausa, ela fica", g and (volume_aberto() if n is None else not volume_aberto()), f"{n} {volume_aberto()}"); VOL_[0] = None
def v4():
    """só som, sem reprodução"""
    fx(pag(*A), 14); firme(); fx_fim(); time.sleep(2)
    abrir_haruna("/home/teste/oceano/1-Oceano.webm", 12); H = icone("Haruna"); abrir_haruna("/home/teste/poente/1-Poente.webm", 12); a_100(); pairar(H, 2); c = card(); q = qual(c); k = comandos("cmd", c, 2); b = q.index("B"); confere("a que só tem som mostra só o alto-falante", k[b] == ["som"] and "toca" in k[1 - b], k); P = pt(c, b, "vol", 35); F("V4-so-som", R1); ap(P); u, v = fl("Oceano"), fl("Poente"); confere("e o ajuste é só dela", perto(int(v["vol"][:-1]), 35, 2) and u["vol"] == "100%", f"{u['vol']} {v['vol']}"); longe(); VOL_[0] = None
def v5():
    """a forma estreita e a rolagem"""
    fx(pag(*A), 22, "ff2"); a_100(); fx(pag("P1", "Página 1"), 14); [fx(pag(f"P{k}", f"Página {k}"), 4) for k in range(2, 9)]; time.sleep(4); firme(); pairar(W, 2.4); c = card(9); P = pt(c, 0, "vol", 40); F("V5-9-aberta", (0, 1060, 1400, 1440)); im = abrir_img("V5-9-aberta"); q_ = [im.getpixel((round(c[0] + 6 + 203 + z), round(c[1] - 1060 + 24 + y_))) for z in range(6) for y_ in range(-5, 6)]; confere("ao lado da coluna não sobra nada do ×", max(max(p[:3]) for p in q_) < 110, max(q_)); arrasta(pt(c, 0, "vol", 100), P); a = niv(); confere("9 janelas: a coluna inteira no cartão, com o mesmo curso", medidas(c, 12 + 9 * 213 + 8 * 3, 214) and perto(a, 40, 2), f"{c} {a}")
    [fx(pag(f"P{k}", f"Página {k}"), 4) for k in range(9, 13)]; time.sleep(4); longe(); VOL_[0] = None; pairar(W, 2.4); c = card(13); roda_((1280, round(c[1] + 80)), 12); foto("v-a", 0.3); s = pt(c, 0, "som"); roda_(s, -5); VOL_[0] = 0; F("V5-13-roda", (0, 1060, 1400, 1440)); foto("v-b", 0.1); a = niv(); d = igual("v-a", "v-b", (1300, round(c[1] + 4), 2400, round(c[1] + 160)), 60)[0]; confere("13 janelas: a roda no alto-falante ajusta o som e não rola a lista", volume_aberto() and perto(a, 30) and d < 200, f"{a} {d}")
    roda_((1280, round(c[1] + 80)), -3); foto("v-c", 0.3); d = igual("v-b", "v-c", (1300, round(c[1] + 4), 2400, round(c[1] + 160)), 60)[0]; confere("a roda fora dele recolhe a coluna e rola", not volume_aberto() and d > 200, d); VOL_[0] = None; longe()
def v6():
    """escala da tela e tamanho do texto"""
    fx(pag("P", "Roteiros da serra"), 16); fx(pag(*A), 22, "ff2"); a_100(); f1 = "o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale."
    ui(f1 + "1.25"); time.sleep(8); J = icone("Oceano"); mover(1280, 700); time.sleep(0.5); mover(round(J[0] * 1.25), round(J[1] * 1.25)); time.sleep(2); c = card(); q = [i for i in (0, 1)]; som_ = [(round((c[0] + 6 + 293 * i + 252) * 1.25), round((c[1] + 6 + 215.5) * 1.25)) for i in q]; [clicar(*s) or time.sleep(0.7) for s in som_ if not volume_aberto()]; foto("V6-escala-125", 0.4); recortar("V6-escala-125", (700, 1000, 1860, 1440)); confere("a 125%: a coluna abre no lugar", volume_aberto() and medidas(c, 595, 249), c); longe(); ui(f1 + "1"); time.sleep(8)
    vm("cp ~/.config/kdeglobals ~/kdeglobals.antes", mostra=False); ui('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; ' + PLASMA, mostra=False); time.sleep(20); fixar(); pairar(icone("Oceano"), 2.4); d = dica(); e = 1.5; x0 = d[0] + (d[2] - 595 * e) / 2; y1 = d[1] + d[3] - 52 - (d[3] - 72 - 249 * e) / 2; log("texto a 150%:", d)
    for i in (0, 1):
        if not volume_aberto(): clicar(round(x0 + (6 + 293 * i + 252) * e), round(y1 - (249 - 221.5) * e)); time.sleep(0.7)
    F("V6-texto-150", (700, 960, 1860, 1440)); confere("texto a 150%: a coluna abre", volume_aberto(), d); longe(); ui("cp ~/kdeglobals.antes ~/.config/kdeglobals; " + PLASMA, mostra=False); time.sleep(18); fixar()
