"""0.7.7: a forma larga das miniaturas com controles (302 × 249, imagem 272 × 153, controles numa linha). Só dados de teste."""
R1 = (900, 1080, 1660, 1440)
def marca(): return vm("ls /run/user/$(id -u)/serraos-espiada 2>/dev/null | wc -l", mostra=False)[1].strip()
def medidas(c, w, h): return bool(c) and abs(c[2] - w) < 1 and abs(c[3] - h) < 1
def a_100(): vm("for i in $(pactl list short sink-inputs | cut -f1); do pactl set-sink-input-volume $i 100%; pactl set-sink-input-mute $i 0; done", mostra=False); time.sleep(0.8)
def cinza_(im, cx): q = im.crop(tuple(round(v) for v in cx)).convert("L"); return q.getextrema()
def vazio_embaixo(c, i):
    """embaixo da imagem de uma janela sem mídia: nada desenhado (o vidro desfocado varia pouco)"""
    foto("cmd", 0.2); x, y = c[0] + 6 + 293 * i, c[1] + 6; a, b = cinza_(abrir_img("cmd"), (x + 14, y + 198, x + 276, y + 232)); return b - a
def linhas_iguais(c, n):
    """as imagens começam e acabam na mesma altura em todas as janelas do grupo"""
    foto("cmd", 0.2); im = abrir_img("cmd").convert("L"); R = []
    for i in range(n):
        x, y = round(c[0] + 6 + 293 * i), round(c[1] + 6); L = [abs(im.getpixel((x + 60, y + k)) - im.getpixel((x + 60, y + k - 1))) for k in range(30, 200)]; R.append(L)
    return R
def espia(s=3.0):
    """anota no próprio sistema, a cada 15 ms, se há espiada; devolve quando começar"""
    vm(f"rm -f ~/esp.txt; (timeout {s} bash -c 'while :; do [ -e /run/user/$(id -u)/serraos-espiada ] && echo 1 || echo 0; sleep 0.015; done' > ~/esp.txt 2>/dev/null &) ; sleep 0.1", mostra=False)
def espiou():
    r = vm("tr -d '\\n' < ~/esp.txt", mostra=False)[1].strip(); return re_.sub(r"(.)\1*", lambda m: f"{m[1]}×{len(m[0])} ", r)
import re as re_
def reto(p, q, n=16, e=0.02):
    for k in range(n + 1): mover(round(p[0] + (q[0] - p[0]) * k / n), round(p[1] + (q[1] - p[1]) * k / n)); time.sleep(e)

def l1():
    """uma janela com vídeo"""
    # o Plasma às vezes não fica sabendo de anterior e próximo quando o Firefox abre (já era assim antes): abre de novo até ver
    for v_ in range(5):
        fx(pag(*A), 18); a_100(); pairar(W, 2); c = card(1); k = comandos("cmd", c, 1); log("abertura", v_ + 1, k)
        if k and "prox" in k[0]: break
        F("L1-uma-sem-faixas", R1); longe(); fx_fim()
    F("L1-uma-100", R1); z = (sessao(tudo("uma janela"), "firefox") or [{}])[0]; quer = ["ant"] * bool(z.get("CanGoPrevious")) + ["toca"] + ["prox"] * bool(z.get("CanGoNext")) + ["som"]; confere("uma janela com controles: 302 × 249, tudo numa linha, com o que o Firefox oferece", medidas(c, 302, 249) and e_larga(c) and k == [quer], f"{c} {k} quer {quer}")
    T = pt(c, 0, "toca"); S = []; mover(*T); time.sleep(0.4)
    for z in range(4): clicar(*T); time.sleep(1.3); S.append(anda("A", 1.2)[0]); 
    confere("pausar e retomar quatro vezes no mesmo ponto: o botão não anda", S == [False, True, False, True] and medidas(card(1), 302, 249) and pt(card(1), 0, "toca") == T, f"{S} {card(1)}")
    clicar(*T); time.sleep(2.5); F("L1-uma-pausada", R1); k = comandos("cmd", card(1), 1); confere("em pausa: mesmo tamanho e mesmos botões", medidas(card(1), 302, 249) and "toca" in k[0], f"{card(1)} {k}"); clicar(*T); time.sleep(1)
    m = [marca()]
    for o in ("ant", "toca", "prox", "som"): mover(*pt(c, 0, o)); time.sleep(0.5); m.append(marca())
    mover(*pt(c, 0, "vol", 50)); time.sleep(0.5); m.append(marca()); confere("nos controles não há espiada", set(m) == {"0"}, m)
    i = pt(c, 0, "img"); reto((i[0] - 40, i[1]), i); time.sleep(0.6); x = marca(); reto(i, pt(c, 0, "vol", 50)); time.sleep(0.6); y = marca(); confere("na imagem há; ao descer aos controles ela acaba", x == "1" and y == "0", f"{x} {y}")
    ap(pt(c, 0, "vol", 30)); a = fl("Oceano")["vol"]; arrasta(pt(c, 0, "vol", 30), pt(c, 0, "vol", 110)); b = fl("Oceano")["vol"]; F("L1-uma-volta-a-100", R1); confere("volume: clicar em 30, arrastar até 100", abs(int(a[:-1]) - 30) <= 1 and b == "100%", f"{a} {b}")
    longe(); pairar(W, 2); c = card(1); ap(pt(c, 0, "prox")); p = pagina("A"); ap(pt(c, 0, "ant")); q = pagina("A"); confere("próximo e anterior: um pedido cada", (p["prox"], q["ant"]) == (1, 1), f"{p} {q}")
focos = lambda: [y.split("foco:")[1].strip() for y in min_log() if "foco:" in y]
def dock_ate(p):
    for _ in range(2): teclas("meta_l+alt+p"); time.sleep(0.8)
    foto("tab-base")
    for k in range(16):
        teclas("tab"); time.sleep(0.3); foto("tab-agora")
        if igual("tab-base", "tab-agora", (int(p[0]) - 30, 1366, int(p[0]) + 30, 1400), 30)[0] > 30: return k + 1
    return 0
def l2():
    """grupo misto: uma janela com vídeo e outra sem mídia, de processos diferentes"""
    fx(pag("P", "Roteiros da serra"), 16); pairar(W, 2); confere("uma janela sem mídia: a forma compacta", medidas(card(1), 225, 174), card(1)); longe()
    fx(pag(*A), 22, "ff2"); a_100(); pairar(W, 2); c = card(); q = qual(c); i = q.index("A") if "A" in q else 0; k = comandos("cmd", c, 2); F("L2-misto", R1); confere("grupo misto: as duas crescem juntas, controles só na do vídeo", medidas(c, 595, 249) and "toca" in k[i] and k[1 - i] == [], f"{c} {q} {k}")
    v = vazio_embaixo(c, 1 - i); confere("embaixo da outra imagem não há nada desenhado", v <= 24, v)
    T = pt(c, i, "toca"); clicar(*T); time.sleep(1.2); a = anda("A"); d = card(); clicar(*T); time.sleep(1.2); b = anda("A"); confere("pausar e retomar: nada muda de lugar", a[0] is False and b[0] is True and d == c, f"{a} {b} {c} {d}")
    p0 = [x for x in lista_j()]; m0 = marca(); mover(*pt(c, i, "vol", 50)); time.sleep(0.6); confere("no volume, as outras janelas seguem à vista", m0 == marca() == "0")
    # atravessar as miniaturas com o ponteiro, de uma imagem à outra
    P, Q = pt(c, 0, "img"), pt(c, 1, "img"); reto((P[0] - 40, P[1]), P); time.sleep(0.5); espia(); t0 = time.time(); reto(P, Q, 24, 0.03); reto(Q, P, 24, 0.03); time.sleep(max(0, 3.4 - (time.time() - t0))); s = espiou(); confere("ir e voltar entre as imagens: o seletor fica no lugar e a espiada não pisca", card() == c and s.count("0×") <= 2, f"{s} {card()}")
    foto("L2-espiando", 0.2)
    ap(pt(c, 1 - i, "x")); time.sleep(1.5); c1 = card(1); confere("× da janela sem mídia: só ela fecha, e a outra fica com os controles", medidas(c1, 302, 249) and any("Oceano" in x for x in lista_j()) and not any("Roteiros" in x for x in lista_j()), f"{c1} {lista_j()}")
def l3():
    """duas fontes independentes, uma por janela"""
    fx(pag(*A), 18); fx(pag(*B), 22, "ff2"); a_100(); pairar(W, 2); c = card(); q = qual(c); k = comandos("cmd", c, 2); F("L3-duas-fontes", R1); confere("duas fontes: a mesma medida, uma linha em cada", medidas(c, 595, 249) and all("toca" in x for x in k) and sorted(q) == ["A", "B"], f"{c} {q} {k}"); a, b = q.index("A"), q.index("B")
    ap(pt(c, a, "toca")); x, y = anda("A"), anda("B"); confere("pausar A não mexe em B", x[0] is False and y[0] is True, f"{x} {y}"); ap(pt(c, b, "vol", 40)); u, v = fl("Oceano"), fl("Poente"); confere("volume de B não mexe em A", abs(int(v["vol"][:-1]) - 40) <= 1 and u["vol"] in ("100%", "-1%"), f"{u['vol']} {v['vol']}")
    ap(pt(c, a, "toca")); ap(pt(c, b, "mudo")); u, v = fl("Oceano"), fl("Poente"); F("L3-uma-muda", R1); confere("silenciar B não mexe em A", v["mudo"] is True and u["mudo"] is False, f"{u['mudo']} {v['mudo']}"); ap(pt(c, b, "mudo"))
    k = comandos("cmd", card(), 2); ordem_t = [f"{i} {z}".strip() for i in (0, 1) for z in [""] + k[i]]; n_t = ordem_t.index("1 toca") + 1      # com ou sem anterior e próximo, conforme o Plasma os viu
    longe(); dock_ate(W); teclas("ret"); time.sleep(1.2); f0 = len(focos()); [(teclas("tab"), time.sleep(0.3)) for _ in range(n_t)]; f = focos()[f0:]; teclas("ret"); time.sleep(1.2); D = {"A": anda("A")[0], "B": anda("B")[0]}; confere("pelo teclado: os controles de cada janela na vez dela; Enter pausa só a segunda", f == ordem_t[:n_t] and D == {q[0]: True, q[1]: False}, f"{f} {D} {q}"); teclas("ret"); teclas("esc", "esc"); time.sleep(0.6); longe()
    tema("claro"); pairar(W, 2); F("L3-claro", R1); longe(); nivel("high"); pairar(W, 2); F("L3-claro-alto", R1); longe(); tema("escuro"); pairar(W, 2); F("L3-escuro-alto", R1); longe(); nivel("off"); pairar(W, 2); F("L3-solido", R1); longe(); nivel("medium")
    pairar(W, 2); c = card(); ap(pt(c, a, "x")); time.sleep(1.5); c1 = card(1); y = anda("B"); confere("× em A: some só A; B segue tocando, com os controles dela", medidas(c1, 302, 249) and y[0] and not any("Oceano — Moz" in x for x in lista_j()), f"{c1} {y} {lista_j()}")
def l4():
    """grupo grande: um vídeo entre muitas janelas"""
    # o vídeo num perfil; as outras são páginas sem mídia de outro processo, como no uso comum
    fx(pag(*A), 22, "ff2"); a_100(); ja = 1
    def mais(n):
        nonlocal ja
        while ja < n: fx(pag(f"P{ja}", f"Página {ja}"), 14 if ja == 1 else 4); ja += 1
        time.sleep(4)
    for n, largo in ((8, True), (9, False)):
        mais(n); H = W; pairar(H, 2.4); c = card(n); F(f"L4-{n}", (0, 1060, 2560, 1440)); w = 12 + n * 290 + (n - 1) * 3 if largo else min(2536, 12 + n * 213 + (n - 1) * 3); h = 249 if largo else 214; k = comandos("cmd", c, min(n, 11)); i = next((z for z, x in enumerate(k or []) if "toca" in x), None)
        confere(f"{n} janelas: " + ("a forma larga ainda cabe" if largo else "sem espaço para a larga, a estreita, com os mesmos controles"), medidas(c, w, h) and e_larga(c) == largo and i is not None and "som" in k[i], f"{c} quer {w}×{h} {k}")
        if i is None: longe(); continue
        ap(pt(c, i, "toca")); b = anda("A"); ap(pt(c, i, "toca")); d = anda("A"); ap(pt(c, i, "vol", 50)); v = fl("Oceano")["vol"]; confere(f"{n} janelas: pausa, retoma e volume obedecem", b[0] is False and d[0] is True and v in ("49%", "50%", "51%"), f"{b} {d} {v}")
        longe(); dock_ate(H); teclas("ret"); time.sleep(1.4); teclas("shift+tab"); time.sleep(0.5); teclas("ret"); time.sleep(1.4); confere(f"{n} janelas: pelo teclado se chega à última", f"Página {n - 1}" in quem(), quem()); teclas("esc"); longe()
def l7():
    """treze janelas: o seletor enche a tela e rola"""
    fx(pag(*A), 22, "ff2"); a_100(); fx(pag("P1", "Página 1"), 14); [fx(pag(f"P{k}", f"Página {k}"), 4) for k in range(2, 13)]; time.sleep(4); pairar(W, 2.4); c = card(13); F("L7-13-aberto", (0, 1060, 2560, 1440)); confere("13 janelas: enche a tela sem passar dela, com a barra de rolagem", medidas(c, 2536, 222), c)
    def roda(b): mover(1280, round(c[1] + 80)); time.sleep(0.3); [(qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": b}}, {"type": "btn", "data": {"down": False, "button": b}}]}}), time.sleep(0.05)) for _ in range(12)]; time.sleep(0.8)
    roda("wheel-up"); F("L7-13-comeco", (0, 1060, 2560, 1440)); k = comandos("cmd", c, 1); ap(pt(c, 0, "toca")); a = anda("A"); ap(pt(c, 0, "toca")); b = anda("A"); ap(pt(c, 0, "vol", 50)); v = fl("Oceano")["vol"]; confere("rolando até o começo: a janela do vídeo tem todos os controles, e eles obedecem", k and "toca" in k[0] and "som" in k[0] and a[0] is False and b[0] is True and v in ("49%", "50%", "51%"), f"{k} {a} {b} {v}")
    roda("wheel-down"); F("L7-13-fim", (0, 1060, 2560, 1440)); longe(); dock_ate(W); teclas("ret"); time.sleep(1.4); teclas("shift+tab"); time.sleep(0.5); teclas("ret"); time.sleep(1.4); confere("pelo teclado se chega à última", "Página 12" in quem(), quem()); teclas("esc")
def l5():
    """a página oferece anterior e próximo só depois, com o ponteiro no botão"""
    fx(pag(*A) + "&tarde=26", 14); pairar(W, 2); c = card(1); T = pt(c, 0, "toca"); F("L5-antes", R1); k0 = comandos("cmd", c, 1); mover(*T); time.sleep(18); c = card(1); s = (sessao(tudo(), "firefox") or [{}])[0]; k1 = comandos("cmd", c, 1); F("L5-durante", R1); clicar(*T); time.sleep(1.2); a = anda("A"); clicar(*T); time.sleep(1.2); b = anda("A")
    confere("os botões novos entram ao lado, e o de pausa não anda sob o ponteiro", k0 == [["toca", "som"]] and s.get("CanGoNext") is True and k1 == [["ant", "toca", "prox", "som"]] and a[0] is False and b[0] is True, f"{k0} {k1} {s.get('CanGoNext')} {a} {b}")
def l6():
    """escala da tela e tamanho do texto"""
    fx(pag("P", "Roteiros da serra"), 16); fx(pag(*A), 22, "ff2"); a_100(); f1 = "o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale."
    ui(f1 + "1.25"); time.sleep(8); J = icone("Oceano"); mover(1280, 700); time.sleep(0.5); mover(round(J[0] * 1.25), round(J[1] * 1.25)); time.sleep(2); foto("L6-escala-125", 0.4); recortar("L6-escala-125", (700, 1000, 1860, 1440)); c = card(); confere("a 125%: a mesma forma, centralizada", medidas(c, 595, 249) and abs(c[0] + c[2] / 2 - J[0]) <= 1, f"{c} {J}"); longe(); ui(f1 + "1"); time.sleep(8)
    ui('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; ' + PLASMA, mostra=False); time.sleep(20); fixar(); pairar(icone("Oceano"), 2.4); F("L6-texto-150", (700, 960, 1860, 1440)); log("texto a 150%:", dica()); longe(); ui("kwriteconfig6 --file kdeglobals --group General --key font --notify --delete; sed -i '/^font\\[/d' ~/.config/kdeglobals; " + PLASMA, mostra=False); time.sleep(18); fixar()
