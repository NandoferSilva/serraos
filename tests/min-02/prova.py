#!/usr/bin/env python3
"""Miniaturas da Dock · rodada 2: controles por janela só com dono certo; no resto, os do Plasma. Só dados de teste."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base2 import *
PL = lambda: (ui(PLASMA, mostra=False), time.sleep(18), fixar())
def sit(): r = [x for x in min_log() if "mídia:" in x]; return r[-1].split("mídia:")[1].strip() if r else "?"
LUG_ = {}
def card(n=2):
    """cartão da prova com n janelas: x, y, largura, altura (a janela tem 40 px dos lados, 20 em cima, 52 embaixo e uma folga do estilo).
    Desde a 0.7.7, com controles, as janelas do grupo usam a forma larga (290 no lugar de 213), se ela couber na tela"""
    d = dica(); LUG_.clear()
    if not d: return None
    larga = 12 + n * 290 + (n - 1) * 3; w = larga if d[2] - 80 >= larga else min(2536, 12 + n * 213 + (n - 1) * 3); l = 40 if w < 2536 else 8; f = (d[2] - w - 2 * l) / 2      # cheia, a folga dos lados encolhe para caber na tela
    return d[0] + l + f, d[1] + 20 + f, w, d[3] - 72 - 2 * f
def e_larga(c): return bool(c) and round(c[2] - 9) % 293 == 0
def pt(c, i, o, vol=None, som_so=False):
    if not c: return 1280, 700
    if e_larga(c):
        x, y = c[0] + 6 + 293 * i, c[1] + 6; yc = y + 215.5
        if o in ("img", "x", "vazio"): return tuple(round(v) for v in {"x": (x + 273, y + 18), "img": (x + 145, y + 114), "vazio": (x + 145, y + 216)}[o])
        if (c, i) not in LUG_:      # o botão cheio está em 41 (com anterior e próximo) ou em 9: é o que se vê na tela
            foto("lug", 0.05); im = abrir_img("lug"); q = lambda dx: im.getpixel((round(x + dx), round(yc))); dif = lambda a, b: max(abs(a[k] - b[k]) for k in range(3)); fundo = q(3)
            LUG_[c, i] = "faixas" if dif(q(44.5), fundo) > 40 else "so" if dif(q(12.5), fundo) > 40 else "som"
        m = LUG_[c, i]
        if m == "som" and not som_so and o in ("toca", "ant", "prox") or m == "so" and o in ("ant", "prox"): return round(x + 145), round(c[1] + c[3] + 1)     # não há
        t = 57.5 if m == "faixas" else 25.5; s = 9 if som_so or m == "som" else 118 if m == "faixas" else 50; l, r = s + 28 + 6.5, 245 - 6.5
        return tuple(round(v) for v in {"toca": (x + t, yc), "ant": (x + 21, yc), "prox": (x + 94, yc), "mudo": (x + s + 9.5, yc), "vol": (x + l + (vol or 0) / 100 * (r - l), yc)}[o])
    x, y = c[0] + 6 + 216 * i, c[1] + 6; ys = y + 162 + (14 if som_so else 56)
    return tuple(round(v) for v in {"toca": (x + 106.5, y + 181.5), "ant": (x + 66, y + 181.5), "prox": (x + 147, y + 181.5), "mudo": (x + 18.5, ys), "vol": (x + 43.5 + (vol or 0) / 100 * 115, ys), "x": (x + 196, y + 18), "img": (x + 106, y + 95), "vazio": (x + 106, y + 200)}[o])
def ap(p): mover(*p); time.sleep(0.3); clicar(*p); time.sleep(1.1)
def fl(t): r = [x for x in tudo()["fluxos"] if t in (x["midia"] or "")]; return r[0] if r else {"vol": "-1%", "mudo": None, "corked": None, "falta": t}
def arrasta(p0, p1, sai=None):
    mover(*p0); time.sleep(0.2); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}})
    for k in range(1, 13): mover(round(p0[0] + (p1[0] - p0[0]) * k / 12), round(p0[1] + (p1[1] - p0[1]) * k / 12)); time.sleep(0.05)
    if sai: mover(*sai); time.sleep(0.4)
    a = dica(); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}}); time.sleep(1.1); return a
A, B = ("A", "Oceano", "A-Oceano.webm,B-Poente.webm"), ("B", "Poente", "B-Poente.webm,A-Oceano.webm")
def ordem(): return [x.split(" — ")[0] for x in consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("plasmashell") < 0) SAI(w.caption);')]
def qual(c, n=2):
    """em que posição do seletor está cada janela: pela cor da imagem (Oceano azulado, Poente vinho, página quase preta)"""
    if not c: return ["?"] * n
    foto("qual", 0.3); im = abrir_img("qual"); r = []
    for i in range(n):
        x, y = pt(c, i, "img"); P = [im.getpixel((x + dx, y + dy)) for dx in range(-60, 61, 6) for dy in range(-25, 26, 5)]; v = [sum(p[k] for p in P) / len(P) for k in range(3)]
        r.append("A" if v[2] > v[0] + 14 else "B" if v[0] > v[1] + 14 else "-")
    return r

preparar(com_prova=False)
vm("printf '[Rules]\\nserraos.controle.debug=true\\nserraos.miniaturas.debug=true\\n' > ~/.config/QtProject/qtlogging.ini; pacman -Q plasma-desktop plasma-workspace plasma-pa libplasma kwin kpipewire qt6-base serraos-pure-glass")
vm("mkdir -p ~/oceano ~/poente; cd ~; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o oceano/1-Oceano.webm; cp oceano/1-Oceano.webm oceano/2-Oceano.webm; curl -fsS http://10.0.2.2:8099/B-Poente.webm -o poente/1-Poente.webm; cp poente/1-Poente.webm poente/2-Poente.webm")
som(); papel(MANTIQUEIRA); fixar(); ui("serraos-pure-glass central ativar", 60); time.sleep(18); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); haruna_fim(); fx_preparar(); novo_login(); som(); vm("pkill dolphin; pkill konsole; pkill haruna", mostra=False); time.sleep(3); guardar("antes")   # o que a sessão reabriu sozinha
longe(); foto("0-dock", 0.4); recortar("0-dock", (980, 1350, 1580, 1440)); t0 = no_topo()

log("######## 1. a base 0.7.2")
abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F("1-nativo-dolphin"); longe(); gasto("base, em repouso:", 15); vm("pkill dolphin", mostra=False)
fx(pag(*A), 20); W = icone("Oceano"); pairar(W, 2.2); F("1-nativo-uma"); longe()
fx(pag("P", "Roteiros da serra")); pairar(W, 2.2); F("1-nativo-video-e-pagina"); longe(); janela("Roteiros", "w.closeWindow();"); time.sleep(2)
fx(pag(*B)); tudo("base: duas mídias, um Firefox"); pairar(W, 2.2); F("1-nativo-duas-midias"); g = dica(); log("nativo:", g)
longe(); fx_fim()
def nat(g, i, o, moldura=False):
    """os controles do Plasma no seletor nativo (ou dentro da nossa moldura)"""
    if not g: return 1280, 700
    x = g[0] + (54 if moldura else 4) + 306 * i; y = g[1] + g[3] - (66 if moldura else 4); return round(x + {"toca": 239, "vol50": 135}[o]), round(y - {"toca": 46, "vol50": 13}[o])
def com_capa(rot, moldura):
    """vídeos com capa, num Firefox só: onde o Plasma põe os controles e o que eles atingem"""
    r = {}; fx(pag(*A, "1"), 20); fx(pag("P", "Roteiros da serra")); W = icone("Oceano"); pairar(W, 2.6); F(rot + "-capa-e-pagina"); g = dica(); r["sit"] = sit() if moldura else ""; ap(nat(g, 0, "toca", moldura)); a = anda("A"); log(rot, "· capa + página · pausa sob a 1ª janela · A", a, g); r["pausa"] = a[0]; ap(nat(g, 0, "toca", moldura)); longe(); janela("Roteiros", "w.closeWindow();"); time.sleep(2)
    fx(pag(*B, "1"), 14); tudo(rot + ": duas com capa, a sessão é da 2ª"); pairar(W, 2.6); F(rot + "-duas-com-capa"); longe()
    ativar_j("Oceano"); time.sleep(1); clicar(1280, 500); time.sleep(2); clicar(1280, 500); time.sleep(2); tudo(rot + ": recomecei a 1ª pela página"); pairar(W, 2.6); F(rot + "-duas-com-capa-sessao-na-primeira"); g = dica(); log(rot, "seletor", g)
    ap(nat(g, 0, "toca", moldura)); a, b = anda("A"), anda("B"); log(rot, "· duas · pausa sob a 1ª janela · A", a, "· B", b); ap(nat(g, 0, "vol50", moldura)); x, y = fl("Oceano"), fl("Poente"); r["vol"] = (x["vol"], y["vol"]); log(rot, "· duas · volume sob a 1ª janela · Oceano", x["vol"], "· Poente", y["vol"]); F(rot + "-duas-com-capa-depois"); longe(); fx_fim(); return r
com_capa("1-nativo", False)

log("######## 2. a prova")
vm("cd /tmp; f=$(curl -fsS http://10.0.2.2:8099/r7/lista | grep miniaturas | head -1); curl -fsSO http://10.0.2.2:8099/r7/$f; sudo pacman -U --noconfirm ./$f 2>&1 | tail -n 4; pacman -Q | grep serraos-", 300)
r = ui("serraos-prova-miniaturas ativar", 60)[1]; confere("ativar", "Prova ativa" in r, r); time.sleep(18); fixar()
abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); c = card(); F("2-dolphin"); log("diário:", min_log()); vm("journalctl --user -b --no-pager -o cat | grep -iE 'miniaturas|TypeError|ReferenceError' | tail -n 20"); confere("Dolphin sem mídia: o seletor da rodada 1, 441 × 174", c and abs(c[2] - 441) < 1 and abs(c[3] - 174) < 1 and sit() in ("nenhuma", "?"), f"{c} {sit()}"); longe(); gasto("prova, em repouso:", 15); vm("pkill dolphin", mostra=False)

log("-------- um Firefox, uma janela com vídeo")
fx(pag(*A), 20); W = icone("Oceano"); ativar_j("Oceano"); pairar(W, 2); c = card(1); tudo("uma janela"); F("3-uma"); confere("uma janela: controles nela, 249 de altura", sit() == "janela" and c and abs(c[3] - 249) < 1, f"{sit()} {c}")
ap(pt(c, 0, "toca")); a = anda("A"); F("3-uma-pausada"); confere("pausar pela Dock para o vídeo, com o seletor aberto", a[0] is False and dica() is not None, a); ap(pt(c, 0, "toca")); a = anda("A"); confere("retomar", a[0] is True and dica() is not None, a)
ap(pt(c, 0, "prox")); time.sleep(1); p = pagina("A"); ap(pt(c, 0, "ant")); time.sleep(1); p2 = pagina("A"); confere("próximo e anterior mudam a fila da página", p and p2 and p["i"] == 1 and p["prox"] == 1 and p2["i"] == 0 and p2["ant"] == 1, f"{p} {p2}")
ap(pt(c, 0, "vazio")); confere("errar um botão não ativa nem fecha nada", dica() is not None)

log("-------- o mesmo Firefox, duas janelas")
longe(); fx(pag("P", "Roteiros da serra")); pairar(W, 2.2); F("4-video-e-pagina"); confere("vídeo e página no mesmo processo: controles do Plasma na moldura", sit() == "plasma" and dica() is not None, f"{sit()} {dica()}"); longe(); janela("Roteiros", "w.closeWindow();"); time.sleep(2.5)
pairar(W, 2); confere("fechada a página, volta a ser por janela", sit() == "janela", sit()); longe()
fx(pag(*B)); pairar(W, 2.2); F("4-duas-midias"); confere("duas mídias no mesmo processo: controles do Plasma na moldura", sit() == "plasma", sit()); g = dica(); log("moldura:", g); longe(); fx_fim()
r = com_capa("4-moldura", True); confere("com capa, a moldura mantém os controles do Plasma, e eles obedecem", r["sit"] == "plasma" and r["pausa"] is False, r)

log("-------- dois Firefox (dois perfis): dois processos, uma janela cada")
fx(pag(*A), 18); fx(pag(*B), 22, "ff2"); W = icone("Oceano"); ativar_j("Poente"); tudo("dois processos"); pairar(W, 2); c = card(); q = qual(c); log("posições:", q, c); F("5-duas-escuro"); confere("dois processos: controles sob cada janela, 441 × 249", sit() == "janela" and c and abs(c[3] - 249) < 1 and sorted(q) == ["A", "B"], f"{sit()} {c} {q}")
if sorted(q) == ["A", "B"]:
    ia, ib = q.index("A"), q.index("B")
    ap(pt(c, ia, "toca")); a, b = anda("A"), anda("B"); F("5-A-pausada"); confere("com B em foco, pausar A: só A para", a[0] is False and b[0] is True and "Poente" in quem(), f"{a} {b} {quem()}")
    ap(pt(c, ia, "toca")); ap(pt(c, ib, "toca")); a, b = anda("A"), anda("B"); confere("retomar A e pausar B: o inverso", a[0] is True and b[0] is False, f"{a} {b}"); ap(pt(c, ib, "toca")); a, b = anda("A"), anda("B"); confere("as duas de volta", a[0] is True and b[0] is True, f"{a} {b}")
    y0 = fl("Poente"); ap(pt(c, ia, "vol", 30)); x, y = fl("Oceano"), fl("Poente"); confere("volume de A em 30%: B fica como estava", abs(int(x["vol"][:-1]) - 30) <= 2 and y["vol"] == y0["vol"] != "30%", f"{x} {y}")
    d = arrasta(pt(c, ib, "vol", 100), pt(c, ib, "vol", 70), (round(c[0] - 200), round(c[1] - 60))); y = fl("Poente"); log("arraste para fora:", y, "aberto durante:", d); longe(); pairar(W); c = card()
    d = arrasta(pt(c, ib, "vol", int(fl("Poente")["vol"][:-1])), pt(c, ib, "vol", 70)); x, y = fl("Oceano"), fl("Poente"); confere("arrastar o volume de B até 70%, com o seletor aberto; A fica em 30%", d and dica() and abs(int(y["vol"][:-1]) - 70) <= 3 and abs(int(x["vol"][:-1]) - 30) <= 2, f"{x} {y}")
    ap(pt(c, ib, "mudo")); x, y = fl("Oceano"), fl("Poente"); F("5-volumes-e-mudo"); a = y and y["mudo"] and not x["mudo"]; ap(pt(c, ib, "mudo")); y2 = fl("Poente"); confere("mudo só em B; ao tirar, o volume volta", a and not y2["mudo"] and y2["vol"] == y["vol"], f"{x} {y} {y2}")
    e = tudo(); log("saída do sistema:", vm("pactl get-sink-volume @DEFAULT_SINK@ | head -1", mostra=False)[1])
    log("-------- imagem ao vivo com o contador")
    im = []
    ap(pt(c, ia, "toca")); mover(*pt(c, ib, "img")); time.sleep(0.6)
    for k in range(3):
        foto(f"vivo-{k}", 0.1); t = (pagina("A"), pagina("B")); I = abrir_img(f"vivo-{k}"); cx = []
        for i in (ia, ib): x, y = pt(c, i, "img"); cx.append(I.crop((x - 86, y - 50, x + 86, y + 52)))
        im.append((cx, round(t[0]["t"], 1), round(t[1]["t"], 1))); recortar(f"vivo-{k}", (820, 1080, 1960, 1440)); time.sleep(1.5)
    from PIL import ImageChops
    df = lambda a, b: sum(1 for v in ImageChops.difference(a.convert("L"), b.convert("L")).getdata() if v > 40)
    m = [(df(im[k][0][0], im[k + 1][0][0]), df(im[k][0][1], im[k + 1][0][1])) for k in range(2)]; confere("três instantes: a imagem de B muda a cada um; a de A, pausada, não", all(b > 20 and a <= 5 for a, b in m), f"{m} tempos {[x[1:] for x in im]} · fluxos {fluxos()}"); ap(pt(c, ia, "toca"))
    longe(); time.sleep(1.5); f0 = fluxos(); a, b = anda("A"), anda("B"); confere("fechar solta os fluxos de imagem e não interrompe o som", f0 == "0" and a[0] and b[0] and dica() is None, f"{f0} {a} {b}")
    log("-------- minimizar, outro aplicativo tocando, fechar, reabrir")
    abrir_haruna("/home/teste/poente/1-Poente.webm"); minimizar_j("Oceano"); time.sleep(1); W = icone("Oceano"); pairar(W, 2); c = card(); q = qual(c); log(q); ap(pt(c, ia, "toca")); a, b = anda("A"), anda("B"); h = sessao(tudo("com o Haruna junto"), "haruna"); confere("pausar a minimizada não a restaura, nem mexe no Haruna", a[0] is False and b[0] is True and h and h[0]["PlaybackStatus"] == "Playing" and any("Oceano" in x and "(min)" in x for x in lista_j()), f"{a} {b} {h} {lista_j()}"); F("6-minimizada")
    ap(pt(c, ia, "toca")); ap(pt(c, ia, "x")); time.sleep(1.5); F("6-depois-do-x"); b = anda("B"); d1 = card(1); confere("× em A: some só A; B segue tocando, com os controles dela", not any("Oceano — Moz" in x for x in lista_j()) and b[0] and sit() == "janela" and d1 and abs(d1[3] - 249) < 1, f"{b} {sit()} {d1} {lista_j()}"); longe(); time.sleep(1); W = icone("Mozilla"); pairar(W, 2); c = card(1); ap(pt(c, 0, "toca")); b = anda("B"); h = sessao(tudo(), "haruna"); confere("a que sobrou responde aos próprios controles", b[0] is False and h and h[0]["PlaybackStatus"] == "Playing", f"{b}"); ap(pt(c, 0, "toca")); longe(); haruna_fim()
    fx(pag("P", "Poente"), 16); W = icone("Mozilla"); time.sleep(1); pairar(W, 2); c = card(); q = qual(c); F("7-assimetrico"); log(q); i = q.index("B") if "B" in q else 0; confere("uma mídia só, títulos iguais: controles apenas sob a janela do vídeo", sit() == "janela" and sorted(q) == ["-", "B"] and c and abs(c[3] - 249) < 1, f"{sit()} {q} {ordem()}"); ap(pt(c, 1 - i, "vazio")); ap(pt(c, i, "toca")); b = anda("B"); confere("o vazio não faz nada; pausar atinge o vídeo", b[0] is False and dica() is not None, b); ap(pt(c, i, "toca")); ap(pt(c, 1 - i, "img")); time.sleep(0.6); F("7-escolheu-a-pagina"); confere("clicar na imagem escolhe a janela da página", dica() is None and pagina("P") is not None, quem()); longe()

    fx_fim(); fx(pag("P", "Roteiros da serra"), 18); fx(pag(*A), 22, "ff2"); W = icone("Roteiros"); pairar(W, 2); c = card(); q = qual(c); F("7-assimetrico-invertido"); ap(pt(c, 1, "toca")); a = anda("A"); confere("ordem invertida: os controles vão com o vídeo", q == ["-", "A"] and a[0] is False, f"{q} {a}"); longe(); fx_fim()
    fx(pag(*A), 18); abrir(f"firefox --profile /home/teste/ff --new-tab '{pag(*B)}'"); time.sleep(12); W = icone("Mozilla"); pairar(W, 2); c = card(1); F("7-duas-abas"); s0 = sit(); ap(pt(c, 0, "toca")); a, b = anda("A"), anda("B"); ap(pt(c, 0, "vol", 50)); x, y = fl("Oceano"), fl("Poente"); log("duas abas numa janela:", s0, "· pausa · A", a, "· B", b, "· volume", x["vol"], y["vol"]); longe()

    log("-------- temas, sólido, teclado")
    fx_fim(); fx(pag(*A), 18); fx(pag(*B), 22, "ff2"); W = icone("Oceano"); tema("claro"); pairar(W, 2); c = card(); q = qual(c); mover(*pt(c, 0, "toca")); time.sleep(0.6); F("8-claro"); longe(); tema("escuro"); nivel("off"); pairar(W, 2); F("8-solido"); longe(); nivel("medium")
    ativar_j("Poente"); 
    def dock_ate(p):
        for _ in range(2): teclas("meta_l+alt+p"); time.sleep(0.8)
        foto("tab-base")
        for i in range(14):
            teclas("tab"); time.sleep(0.3); foto("tab-agora")
            if igual("tab-base", "tab-agora", (int(p[0]) - 30, 1366, int(p[0]) + 30, 1400), 30)[0] > 30: return i + 1
        return 0
    def ate(alvo):
        """Tab até o controle pedido, conferindo onde o foco está de verdade"""
        for _ in range(8):
            teclas("tab"); time.sleep(0.3); f = [x for x in min_log() if "foco:" in x]
            if f and f[-1].endswith("foco: " + alvo): return True
        log("não cheguei a", alvo, f[-3:]); return False
    d = tudo("teclado"); n = dock_ate(W); teclas("ret"); time.sleep(1.2); c = card(); q = qual(c); ss = {x["titulo"]: x for x in d["sessoes"]}; v = ss.get({"A": "Oceano", "B": "Poente"}.get(q[0]), {}); ate("0 toca"); time.sleep(0.4); F("9-teclado-pausar"); teclas("ret"); time.sleep(1); pr = q[0] if q else "?"; a, b = anda("A"), anda("B"); par = {"A": a, "B": b}; confere("Tab chega ao botão da primeira janela e Enter pausa só ela", n and pr in par and par[pr][0] is False and par["B" if pr == "A" else "A"][0] is True and dica() is not None, f"{n} {q} {par}")
    teclas("ret"); time.sleep(0.8); t = {"A": "Oceano", "B": "Poente"}; v0 = [int(fl(k)["vol"][:-1]) for k in (t.get(pr, "?"), t["B" if pr == "A" else "A"])]; ate("0 vol"); time.sleep(0.3); teclas("left", "left"); time.sleep(1.2); F("9-teclado-volume"); t = {"A": "Oceano", "B": "Poente"}; x = fl(t.get(pr, "?")); y = fl(t["B" if pr == "A" else "A"]); confere("setas no volume mudam só o dela", x.get("vol") == f"{v0[0] - 10}%" and y.get("vol") == f"{v0[1]}%", f"antes {v0} · {x} {y}")
    teclas("esc"); time.sleep(0.8); a = dica(); teclas("esc"); time.sleep(0.8); confere("Esc fecha; o segundo devolve o teclado ao aplicativo", a is None and "Poente" in quem(), quem())
    log("-------- escala 125% e tela cheia")
    f1 = "o=$(kscreen-doctor -o | sed 's/\\x1b\\[[0-9;]*m//g' | awk '/Output:/{print $3; exit}'); kscreen-doctor output.$o.scale."
    ui(f1 + "1.25"); time.sleep(8); J = icone("Oceano"); mover(1280, 700); time.sleep(0.5); mover(round(J[0] * 1.25), round(J[1] * 1.25)); time.sleep(2); foto("10-escala-125", 0.4); recortar("10-escala-125", (820, 1000, 1740, 1440)); c = card(); confere("a 125%: centralizado, com os controles", c and abs(c[0] + c[2] / 2 - J[0]) <= 1 and abs(c[3] - 249) < 1, f"{c} {J}"); longe(); ui(f1 + "1"); time.sleep(8)
    script_kwin('for (const w of workspace.windowList()) if (w.caption.indexOf("Oceano") == 0) { workspace.activeWindow = w; w.fullScreen = true; }'); time.sleep(3); mover(*W); time.sleep(2); foto("11-tela-cheia", 0.2); a = dica(); confere("em tela cheia nada aparece por cima", a is None and "Oceano" in quem(), f"{a} {quem()}"); script_kwin('for (const w of workspace.windowList()) w.fullScreen = false;'); time.sleep(1.5); longe()
fx_fim()

log("-------- Haruna")
abrir_haruna("/home/teste/oceano/1-Oceano.webm", 12); W = icone("Haruna"); pairar(W, 2); c = card(1); d = tudo("Haruna, uma janela"); F("12-haruna"); confere("Haruna: controles na janela", sit() == "janela" and c and abs(c[3] - 249) < 1, f"{sit()} {c}")
u = lambda: (sessao(tudo(), "haruna") or [{}])[0]
a = u(); ap(pt(c, 0, "prox")); time.sleep(1.5); b = u(); ap(pt(c, 0, "ant")); time.sleep(1.5); e = u(); confere("anterior e próximo andam na lista de reprodução", a.get("url") and b.get("url") != a.get("url") and e.get("url") == a.get("url"), f"{a.get('url')} {b.get('url')} {e.get('url')}")
ap(pt(c, 0, "toca")); b = u(); F("12-haruna-pausado"); ap(pt(c, 0, "toca")); e = u(); confere("pausar e retomar", b.get("PlaybackStatus") == "Paused" and e.get("PlaybackStatus") == "Playing", f"{b.get('PlaybackStatus')} {e.get('PlaybackStatus')}"); longe()
abrir_haruna("/home/teste/poente/1-Poente.webm", 12); W = icone("Oceano"); pairar(W, 2); c = card(); d = tudo("Haruna, duas janelas"); q = qual(c); F("13-duas-haruna"); log(sit(), c, q)
if sorted(q) == ["A", "B"]:
    ap(pt(c, q.index("B"), "mudo", som_so=True)); x, y = fl("Oceano"), fl("Poente"); confere("duas do Haruna: a segunda só tem som, e o mudo dela não atinge a primeira", sit() == "janela" and y and y["mudo"] and not x["mudo"], f"{sit()} {x} {y}"); ap(pt(c, q.index("B"), "mudo", som_so=True)); ap(pt(c, q.index("A"), "toca")); d = tudo(); confere("pausar atinge só a dona da sessão", fl("Oceano")["corked"] and not fl("Poente")["corked"], d["fluxos"])
longe(); haruna_fim()

log("-------- a falta de uma peça interna")
def falta(n): ui(f"kwriteconfig6 --file serraos-prova-miniaturasrc --group Prova --key Faltando '{n}'", mostra=False); PL()
for n in ("playerData", "janela"):
    falta(n); abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D, 2.2); F(f"14-falta-{n}"); d = dica(); longe(); q0, x = igual("1-nativo-dolphin", f"14-falta-{n}", (0, 0, 920, 300), 40); a = [y for y in min_log() if "nativo" in y][-2:]
    clicar(*D); time.sleep(0.9); a1 = dica(); k = consulta('let n = 0; for (const w of workspace.windowList()) if (w.tooltip) n++; SAI(n);'); clicar(*D); time.sleep(0.9); confere(f"sem '{n}': o seletor nativo assume sozinho, um só, sem moldura", q0 < 3000 and a1 is not None and dica() is None and k and k[-1] == "1", f"{x} {d} {k} {a}"); longe(); vm("pkill dolphin", mostra=False); time.sleep(2)
falta("midia"); abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); c = card(); F("14-falta-midia-dolphin"); longe(); abrir_haruna("/home/teste/oceano/1-Oceano.webm", 12); W = icone("Haruna"); pairar(W, 2); F("14-falta-midia-haruna"); confere("sem os módulos de mídia: Dolphin igual; com som, os controles do Plasma", c and abs(c[3] - 174) < 1 and sit() == "plasma", f"{c} {sit()}"); longe(); haruna_fim(); vm("pkill dolphin", mostra=False); falta("")
vm("journalctl --user -b --no-pager -o cat | grep -E 'serraos-miniaturas|org/serraos/miniaturas|(TypeError|ReferenceError)' | sort | uniq -c | sort -rn | head -30"); erros("prova")

log("######## 3. volta")
r = ui("serraos-prova-miniaturas desativar", 60)[1]; confere("desativar", "Prova desativada" in r, r); time.sleep(18); fixar(); abrir_grupo(); D = icone("Fotos-da-serra"); pairar(D); F("15-volta"); longe(); q, x = igual("1-nativo-dolphin", "15-volta", (0, 0, 920, 300), 40); confere("o seletor do Plasma voltou", q < 3000, x)
vm("pkill dolphin; sudo pacman -R --noconfirm serraos-prova-miniaturas 2>&1 | tail -n 1; ls ~/.local/share/plasma/plasmoids /usr/lib/qt6/qml/org/serraos ~/.config/serraos-prova-miniaturasrc 2>&1"); novo_login(); guardar("volta"); d = compara("antes", "volta"); longe(); foto("15-dock", 0.4); recortar("15-dock", (980, 1350, 1580, 1440)); confere("configuração, fixados e Dock iguais aos do começo", d == "" and no_topo() == t0 and igual("0-dock", "15-dock", (0, 0, 600, 90))[0] == 0, d + igual("0-dock", "15-dock", (0, 0, 600, 90))[1])
fim()
