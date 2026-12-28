#!/usr/bin/env python3
"""Estilo do Plasma descartável, só para medir a cobertura: caixa de vidro com canto de 20 px e sem as faixas de cabeçalho."""
import os, sys
D = sys.argv[1]; R, M, P = 20, 40, 24            # raio, miolo, sombra
def caixa(pre, cor, a, bordo, x0, y0, fio=True):
    X = [x0, x0 + R, x0 + R + M]; Y = [y0, y0 + R, y0 + R + M]; f = f'fill="{cor}" fill-opacity="{a}"'; s = []
    def fiozinho(d): return f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity="{bordo}"/>' if fio else ""
    T = f'<rect x="{{}}" y="{{}}" width="{R}" height="{R}" fill="none"/>'
    q = R - .5
    s.append(f'<g id="{pre}topleft">{T.format(X[0], Y[0])}<path d="M{X[0]} {Y[0]+R}A{R} {R} 0 0 1 {X[0]+R} {Y[0]}V{Y[0]+R}Z" {f}/>{fiozinho(f"M{X[0]+.5} {Y[0]+R}A{q} {q} 0 0 1 {X[0]+R} {Y[0]+.5}")}</g>')
    s.append(f'<g id="{pre}topright">{T.format(X[2], Y[0])}<path d="M{X[2]} {Y[0]}A{R} {R} 0 0 1 {X[2]+R} {Y[0]+R}H{X[2]}Z" {f}/>{fiozinho(f"M{X[2]} {Y[0]+.5}A{q} {q} 0 0 1 {X[2]+R-.5} {Y[0]+R}")}</g>')
    s.append(f'<g id="{pre}bottomleft">{T.format(X[0], Y[2])}<path d="M{X[0]} {Y[2]}H{X[0]+R}V{Y[2]+R}A{R} {R} 0 0 1 {X[0]} {Y[2]}Z" {f}/>{fiozinho(f"M{X[0]+.5} {Y[2]}A{q} {q} 0 0 0 {X[0]+R} {Y[2]+R-.5}")}</g>')
    s.append(f'<g id="{pre}bottomright">{T.format(X[2], Y[2])}<path d="M{X[2]} {Y[2]}H{X[2]+R}A{R} {R} 0 0 1 {X[2]} {Y[2]+R}Z" {f}/>{fiozinho(f"M{X[2]+R-.5} {Y[2]}A{q} {q} 0 0 1 {X[2]} {Y[2]+R-.5}")}</g>')
    L = lambda x, y, w, h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" fill-opacity="{bordo}"/>' if fio else ""
    s.append(f'<g id="{pre}top"><rect x="{X[1]}" y="{Y[0]}" width="{M}" height="{R}" {f}/>{L(X[1], Y[0], M, 1)}</g><g id="{pre}bottom"><rect x="{X[1]}" y="{Y[2]}" width="{M}" height="{R}" {f}/>{L(X[1], Y[2]+R-1, M, 1)}</g>')
    s.append(f'<g id="{pre}left"><rect x="{X[0]}" y="{Y[1]}" width="{R}" height="{M}" {f}/>{L(X[0], Y[1], 1, M)}</g><g id="{pre}right"><rect x="{X[2]}" y="{Y[1]}" width="{R}" height="{M}" {f}/>{L(X[2]+R-1, Y[1], 1, M)}</g>')
    s.append(f'<rect id="{pre}center" x="{X[1]}" y="{Y[1]}" width="{M}" height="{M}" {f}/>'); return "".join(s)
def dicas(pre, v, y): return "".join(f'<rect id="{pre}hint-{l}-margin" x="{400+i*30}" y="{y}" width="{v}" height="{v}" fill="#f0f"/>' for i, l in enumerate(("top", "bottom", "left", "right")))
def sombra(y0):
    C = P + R; W = M; g = lambda i, x, y: f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{C}"><stop offset="{R/C}" stop-opacity=".30"/><stop offset="1" stop-opacity="0"/></radialGradient>'
    l = lambda i, a, b, c, d: f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{a}" y1="{b}" x2="{c}" y2="{d}"><stop offset="0" stop-opacity=".30"/><stop offset="1" stop-opacity="0"/></linearGradient>'
    x1, x2, y1, y2 = C, C + W, y0 + C, y0 + C + W; s = "<defs>" + g("a", x1, y1) + g("b", x2, y1) + g("c", x1, y2) + g("d", x2, y2) + l("e", 0, y0 + P, 0, y0) + l("f", 0, y2 + R, 0, y2 + C) + l("h", P, 0, 0, 0) + l("i", x2 + R, 0, x2 + C, 0) + "</defs>"
    q = lambda i, x, y, w, h, c: f'<rect id="shadow-{i}" x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{c})"/>'
    s += q("topleft", 0, y0, C, C, "a") + q("topright", x2, y0, C, C, "b") + q("bottomleft", 0, y2, C, C, "c") + q("bottomright", x2, y2, C, C, "d")
    s += q("top", x1, y0, W, P, "e") + q("bottom", x1, y2 + R, W, P, "f") + q("left", 0, y1, P, W, "h") + q("right", x2 + R, y1, P, W, "i")
    return s + f'<rect id="shadow-center" x="{x1}" y="{y1}" width="{W}" height="{W}" fill="none"/>' + dicas("shadow-", P, 60)
def grava(p, corpo):
    p = os.path.join(D, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600">{corpo}</svg>')
grava("dialogs/background.svg", caixa("", "#26333F", .68, .18, 0, 0) + caixa("mask-", "#000", 1, 0, 100, 0, False) + dicas("", 8, 0) + sombra(200))
vazio = lambda pre: "".join(f'<rect id="{pre}{n}" x="{x}" y="{y}" width="8" height="8" fill="none"/>' for n, x, y in (("topleft", 0, 0), ("top", 8, 0), ("topright", 16, 0), ("left", 0, 8), ("center", 8, 8), ("right", 16, 8), ("bottomleft", 0, 16), ("bottom", 8, 16), ("bottomright", 16, 16)))
grava("widgets/plasmoidheading.svg", vazio("header-") + vazio("footer-") + dicas("", 6, 0))
open(os.path.join(D, "metadata.json"), "w").write('{"KPlugin": {"Id": "sonda-vidro", "Name": "Sonda vidro", "License": "LGPL"}, "X-Plasma-API": "5.0"}')
open(os.path.join(D, "plasmarc"), "w").write("[AdaptiveTransparency]\nenabled=true\n\n[Settings]\nFallbackTheme=breeze-dark\n")
