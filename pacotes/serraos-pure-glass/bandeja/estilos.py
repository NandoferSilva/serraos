#!/usr/bin/env python3
"""Bandeja do topo: o material dos painéis (dialogs/background) nos estilos do Plasma do SerraOS. Uso: estilos.py DESTINO VERSÃO
Mesmos valores de painel/qml (Cores e Material), que são os do calendário e da Central de Controle.
Um estilo por nível de transparência: claro e escuro são o Médio; -off, -low e -high, os outros. O -off não tem vidro: o Plasma
usa então a pasta-base, sólida, mesmo com o desfoque disponível.
Pasta-base e solid/: sólido, para quando não há desfoque ou o Plasma pede fundo opaco. translucent/: o vidro.
A sombra vem recortada pelo contorno do painel: sob o vidro ela escureceria os cantos."""
import json, math, os, sys
R, M, MARGEM = 20, 40, 8                    # raio do canto, miolo elástico, distância do conteúdo à borda
P, DY, SOMBRA = 40, 10, ((13.0, .24), (2.5, .07))   # sobra da sombra, deslocamento, (difusão, força)
TEMAS = {"claro": dict(cor="#F0F4F7", niveis=dict(low=.24, medium=.38, high=.44), fio=0x85 / 255, fio_solido=("#17293c", .14)),
         "escuro": dict(cor="#26333F", niveis=dict(low=.24, medium=.32, high=.40), fio=0x34 / 255, fio_solido=("#ffffff", .204))}
n = lambda v: f"{v:.3f}".rstrip("0").rstrip(".")
def caixa(pre, x0, y0, cor, a, fio=None):
    """nove peças de um retângulo de canto R; fio = (cor, opacidade) da borda interna de 1 px"""
    f = f'fill="{cor}" fill-opacity="{n(a)}"'; b = f'fill="{fio[0]}" fill-opacity="{n(fio[1])}"' if fio else ""; q = R - 1; s = []
    def canto(nome, x, y, sx, sy):           # (x, y): a quina de fora; sx, sy: para que lado fica o miolo
        X, Y = lambda d: n(x + sx * d), lambda d: n(y + sy * d); v = 1 if sx * sy > 0 else 0
        t = f'<rect x="{n(min(x, x + sx * R))}" y="{n(min(y, y + sy * R))}" width="{R}" height="{R}" fill="#000" fill-opacity="0"/>'
        s.append(f'<g id="{pre}{nome}">{t}<path d="M{X(0)} {Y(R)}A{R} {R} 0 0 {v} {X(R)} {Y(0)}V{Y(R)}Z" {f}/>' + (f'<path d="M{X(0)} {Y(R)}A{R} {R} 0 0 {v} {X(R)} {Y(0)}V{Y(1)}A{q} {q} 0 0 {1 - v} {X(1)} {Y(R)}Z" {b}/>' if fio else "") + "</g>")
    F = x0 + 2 * R + M; G = y0 + 2 * R + M
    canto("topleft", x0, y0, 1, 1); canto("topright", F, y0, -1, 1); canto("bottomleft", x0, G, 1, -1); canto("bottomright", F, G, -1, -1)
    def lado(nome, x, y, w, h, fx, fy, fw, fh):
        s.append(f'<g id="{pre}{nome}"><rect x="{x}" y="{y}" width="{w}" height="{h}" {f}/>' + (f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="{fio[0]}" fill-opacity="{n(fio[1])}"/>' if fio else "") + "</g>")
    lado("top", x0 + R, y0, M, R, x0 + R, y0, M, 1); lado("bottom", x0 + R, G - R, M, R, x0 + R, G - 1, M, 1)
    lado("left", x0, y0 + R, R, M, x0, y0 + R, 1, M); lado("right", F - R, y0 + R, R, M, F - 1, y0 + R, 1, M)
    s.append(f'<rect id="{pre}center" x="{x0 + R}" y="{y0 + R}" width="{M}" height="{M}" {f}/>'); return "".join(s)
def dicas(pre, y, **v): return "".join(f'<rect id="{pre}hint-{l}-margin" x="{500 + 60 * i}" y="{y}" width="{k}" height="{k}" fill="#f0f"/>' for i, (l, k) in enumerate(v.items()))
def forca(d):                                # d: distância à borda da sombra, positiva para fora
    return sum(a * .5 * math.erfc(d / (s * math.sqrt(2))) for s, a in SOMBRA) * min(1, max(0, (P - d) / 12))
def sombra(x0, y0):
    """a borda da sombra é o contorno do painel, DY px mais abaixo; as peças não entram no contorno do painel"""
    C = P + R; W = M; T = P - DY; B = P + DY; L, D = x0 + P, x0 + P + 2 * R + W; t, b = y0 + T, y0 + T + 2 * R + W     # contorno do painel
    def paradas(de, ate, passos=22): return "".join(f'<stop offset="{n(i / passos)}" stop-color="#020f20" stop-opacity="{n(forca(de + (ate - de) * i / passos))}"/>' for i in range(passos + 1))
    defs, s = [], []
    def radial(i, cx, cy): defs.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{C}" fx="{cx}" fy="{cy}">{paradas(-R, P, 30)}</radialGradient>')
    def linear(i, x1, y1, x2, y2, de, ate): defs.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{paradas(de, ate)}</linearGradient>')
    h = math.sqrt(R * R - DY * DY)           # meia-largura do contorno DY px abaixo do centro do canto
    for nome, sx, x in (("left", 1, L), ("right", -1, D)):
        c = x + sx * R; fora = x - sx * P; v = 1 if sx > 0 else 0
        radial("t" + nome, c, t + R + DY); radial("b" + nome, c, b - R + DY)
        cy = t + R + DY; a0 = t - T          # peça de cima: de a0 a cy; dentro dela, o contorno desce reto de t+R a cy
        s.append(f'<g id="shadow-top{nome}"><rect x="{n(min(fora, c))}" y="{a0}" width="{C}" height="{C}" fill="#000" fill-opacity="0"/><path d="M{fora} {a0}H{c}V{t}A{R} {R} 0 0 {1 - v} {x} {t + R}V{cy}H{fora}Z" fill="url(#t{nome})"/></g>')
        cy = b - R + DY; xa = c - sx * h      # peça de baixo: até cy a sombra ainda é reta, ao lado da curva do painel
        s.append(f'<g id="shadow-bottom{nome}"><rect x="{n(min(fora, c))}" y="{b - R}" width="{C}" height="{C + DY}" fill="#000" fill-opacity="0"/><path d="M{fora} {b - R}H{x}A{R} {R} 0 0 {1 - v} {n(xa)} {cy}H{fora}Z" fill="url(#l{nome})"/>'
                 f'<path d="M{fora} {cy}H{n(xa)}A{R} {R} 0 0 {1 - v} {c} {b}V{b + B}H{fora}Z" fill="url(#b{nome})"/></g>')
        defs.append(f'<linearGradient id="l{nome}" gradientUnits="userSpaceOnUse" x1="{c}" y1="0" x2="{fora}" y2="0">{paradas(-R, P, 30)}</linearGradient>')
    linear("tt", 0, t, 0, t - T, DY, P); linear("bb", 0, b, 0, b + B, -DY, P); linear("ll", L, 0, L - P, 0, 0, P); linear("rr", D, 0, D + P, 0, 0, P)
    y1 = t + R + DY
    s.append(f'<rect id="shadow-top" x="{L + R}" y="{t - T}" width="{W}" height="{T}" fill="url(#tt)"/><rect id="shadow-bottom" x="{L + R}" y="{b}" width="{W}" height="{B}" fill="url(#bb)"/>')
    s.append(f'<rect id="shadow-left" x="{L - P}" y="{y1}" width="{P}" height="{W}" fill="url(#ll)"/><rect id="shadow-right" x="{D}" y="{y1}" width="{P}" height="{W}" fill="url(#rr)"/>')
    s.append(f'<rect id="shadow-center" x="{L + R}" y="{y1}" width="{W}" height="{W}" fill="#000" fill-opacity="0"/>')
    return "<defs>" + "".join(defs) + "</defs>" + "".join(s) + dicas("shadow-", y0, top=T, bottom=B, left=P, right=P)
def grava(d, p, corpo):
    p = os.path.join(d, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="400" viewBox="0 0 800 400">{corpo}</svg>\n')
NOMES = dict(off="desativado", low="baixo", medium="médio", high="alto")
for t, v in TEMAS.items():
    comum = caixa("mask-", 100, 0, "#000", 1) + dicas("", 0, top=MARGEM, bottom=MARGEM, left=MARGEM, right=MARGEM) + sombra(200, 100)
    solido = caixa("", 0, 0, v["cor"], 1, v["fio_solido"]) + comum
    for nivel in ("off", "low", "medium", "high"):
        nome = f"serraos-dock-{t}" + ("" if nivel == "medium" else "-" + nivel); d = os.path.join(sys.argv[1], nome); os.makedirs(d, exist_ok=True)
        # a versão muda a cada lançamento: é por ela que o Plasma larga as imagens que tinha guardado
        json.dump({"KPlugin": {"Authors": [{"Name": "SerraOS"}], "Description": "SerraOS: vidro dos painéis e indicadores da Dock; o resto vem do estilo do Plasma", "Id": nome, "License": "LGPL",
                               "Name": f"SerraOS {t} · vidro {NOMES[nivel]}", "Version": sys.argv[2]}, "X-Plasma-API": "5.0"}, open(os.path.join(d, "metadata.json"), "w"), ensure_ascii=False, indent=4)
        for x in ("widgets", "plasmarc"): os.symlink(f"/usr/share/plasma/desktoptheme/serraos-dock-{t}/{x}", os.path.join(d, x))     # do serraos-visual
        grava(d, "dialogs/background.svg", solido); grava(d, "solid/dialogs/background.svg", solido)
        if nivel != "off": grava(d, "translucent/dialogs/background.svg", caixa("", 0, 0, v["cor"], 1 - .65 * v["niveis"][nivel], ("#ffffff", v["fio"])) + comum)
