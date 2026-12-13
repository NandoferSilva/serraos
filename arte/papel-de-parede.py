#!/usr/bin/env python3
"""Papéis de parede do SerraOS: a mesma serra de dia e de noite.

    python3 arte/papel-de-parede.py NOME SEMENTE LARGURA ALTURA PASTA_SAIDA

Gera NOME-dia.png e NOME-noite.png. As cristas vêm de ruído fractal com a
semente dada, então dia e noite têm exatamente as mesmas montanhas.
Tudo é desenhado aqui (sem fotos de terceiros), então não há licença a seguir.
"""
import math
import random
import sys

import cairocffi as cairo


def misturar(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def hexa(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ruido_1d(rng, n_pontos):
    """Ruído de valor suave (interpolação cosseno) em [0,1]."""
    valores = [rng.random() for _ in range(n_pontos + 2)]

    def f(x):  # x em [0, n_pontos]
        i = int(x)
        t = x - i
        t = (1 - math.cos(t * math.pi)) / 2
        return valores[i] * (1 - t) + valores[i + 1] * t
    return f


def crista(rng, largura, base, amplitude, oitavas=6, rugosidade=0.55, escala=3.0, dossel=0.0, altura=1.0):
    camadas = []
    for o in range(oitavas):
        camadas.append((ruido_1d(rng, int(escala * 2 ** o) + 2), escala * 2 ** o, rugosidade ** o))
    total = sum(p for _, _, p in camadas)
    copa = ruido_1d(rng, 900) if dossel else None
    pontos = []
    passos = 2400
    for k in range(passos + 1):
        u = k / passos
        h = sum(f(u * n) * p for f, n, p in camadas) / total
        # picos mais marcados: estica o contraste em torno da média
        # contraste suave (sem topos achatados): curva em S
        h = 0.5 + 0.5 * math.tanh((h - 0.5) * 3.2) / math.tanh(1.6)
        h = max(0.0, h) ** 1.35
        y = base - h * amplitude
        if copa:  # recorte de copas de árvore nas camadas próximas
            y -= (copa(u * 900) ** 2) * dossel * altura
        pontos.append((u * largura, y))
    return pontos


PALETAS = {
    "dia": {
        "ceu": [(0.0, "#4f86cc"), (0.5, "#9dc2ea"), (0.8, "#f1dcc4"), (1.0, "#f8e4cc")],
        "perto": "#1d4636",     # mata atlântica
        "longe": "#8aa6c2",     # azul da distância
        "nevoa": ("#f6efe6", 0.55),
        "astro": ("#fffaf0", "#ffe7b8"),
    },
    "noite": {
        "ceu": [(0.0, "#060b1f"), (0.5, "#0f1a3d"), (0.85, "#25356a"), (1.0, "#33467e")],
        "perto": "#070b18",
        "longe": "#2c3c6e",
        "nevoa": ("#3b4f8a", 0.35),
        "astro": ("#f3f5ff", "#c9d4ff"),
    },
}


def desenhar(nome, semente, L, A, pasta, periodo):
    p = PALETAS[periodo]
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, L, A)
    c = cairo.Context(s)

    # céu
    g = cairo.LinearGradient(0, 0, 0, A * 0.78)
    for pos, cor in p["ceu"]:
        g.add_color_stop_rgb(pos, *hexa(cor))
    c.set_source(g)
    c.paint()

    rng_ceu = random.Random(semente * 7 + 1)
    if periodo == "noite":
        for _ in range(int(L * A / 2600)):
            x, y = rng_ceu.random() * L, (rng_ceu.random() ** 1.7) * A * 0.62
            r = rng_ceu.choice([0.5, 0.6, 0.8, 0.8, 1.0, 1.3])
            brilho = 0.35 + rng_ceu.random() * 0.65
            c.set_source_rgba(1, 1, 1, brilho * (1 - y / (A * 0.7)))
            c.arc(x, y, r * L / 2560, 0, 2 * math.pi)
            c.fill()

    # sol / lua com halo (mesma posição nas duas versões)
    ax, ay = L * 0.70, A * 0.36
    raio = A * 0.042
    cor_disco, cor_halo = (hexa(x) for x in p["astro"])
    halo = cairo.RadialGradient(ax, ay, raio, ax, ay, raio * 9)
    halo.add_color_stop_rgba(0, *cor_halo, 0.45 if periodo == "dia" else 0.22)
    halo.add_color_stop_rgba(0.35, *cor_halo, 0.12 if periodo == "dia" else 0.06)
    halo.add_color_stop_rgba(1, *cor_halo, 0)
    c.set_source(halo)
    c.paint()
    c.push_group()
    c.set_source_rgb(*cor_disco)
    c.arc(ax, ay, raio, 0, 2 * math.pi)
    c.fill()
    if periodo == "noite":  # lua crescente: apaga um disco deslocado
        c.set_operator(cairo.OPERATOR_CLEAR)
        c.arc(ax + raio * 0.45, ay - raio * 0.20, raio * 0.88, 0, 2 * math.pi)
        c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source()
    c.paint()

    # camadas da serra (de longe para perto), mesma semente para dia e noite
    rng = random.Random(semente)
    n = 6
    longe, perto = hexa(p["longe"]), hexa(p["perto"])
    nevoa_cor, nevoa_alfa = hexa(p["nevoa"][0]), p["nevoa"][1]
    for i in range(n):
        t = i / (n - 1)
        base = A * (0.62 + 0.30 * t ** 1.3)
        amplitude = A * (0.30 - 0.12 * t)
        dossel = A * 0.012 * t ** 2 if t > 0.5 else 0.0
        pontos = crista(rng, L, base, amplitude, escala=1.6 + 1.6 * t, dossel=dossel)
        cor = misturar(longe, perto, t ** 1.15)
        c.move_to(0, A)
        for x, y in pontos:
            c.line_to(x, y)
        c.line_to(L, A)
        c.close_path()
        gc = cairo.LinearGradient(0, base - amplitude, 0, A)
        gc.add_color_stop_rgb(0, *cor)
        gc.add_color_stop_rgb(1, *misturar(cor, perto, 0.5))
        c.set_source(gc)
        c.fill()
        # névoa no pé de cada camada (vales)
        if i < n - 1:
            gn = cairo.LinearGradient(0, base - amplitude * 0.15, 0, base + A * 0.05)
            gn.add_color_stop_rgba(0, *nevoa_cor, 0)
            gn.add_color_stop_rgba(1, *nevoa_cor, nevoa_alfa * (1 - t))
            c.set_source(gn)
            c.rectangle(0, base - amplitude * 0.15, L, A * 0.2)
            c.fill()

    saida = f"{pasta}/{nome}-{periodo}.png"
    s.write_to_png(saida)
    return saida


if __name__ == "__main__":
    nome, semente, L, A, pasta = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    for periodo in ("dia", "noite"):
        print(desenhar(nome, semente, L, A, pasta, periodo))
