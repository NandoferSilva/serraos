#!/usr/bin/env python3
"""Gera o widgets/tasks.svg do estilo SerraOS da Dock (r8): parte do tasks.svg do Breeze (LGPL),
mantém progresso, margens e as bordas norte/leste/oeste, e troca só os estados da borda inferior
(sem prefixo de direção, como no Breeze) por indicadores pequenos:
  normal (aberto em 2º plano) → ponto 4 px · focus (ativa) → traço 14×4 · minimized → anel 6 px
  attention → losango 6 px · *-hover → realce suave de cantos arredondados + o indicador do estado.
Cada tarefa tem 70 px (altura + margens): os cantos inferiores têm 35 px e levam metade do
indicador cada; a borda de baixo (que só aparece se a célula for mais larga) é uma fatia de 1 px
do meio do indicador, então ele alonga em vez de se partir."""
import copy
import sys
import xml.etree.ElementTree as ET

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
src, dst = sys.argv[1], sys.argv[2]
TEMA = sys.argv[3]                                  # claro | escuro
# r10: cor do traço ativo e da insígnia do grupo; o "+" contrasta com a própria insígnia.
# No claro, a candidata #414C1B ficou abaixo de 3:1 com o ponteiro em cima; #343E16 é o mesmo
# oliva, um pouco mais escuro.
ATIVO, MAIS = {"claro": ("#343E16", "#FFFFFF"), "escuro": ("#82BAFF", "#112337")}[TEMA]
arv = ET.parse(src)
raiz = arv.getroot()
POS = ["topleft", "top", "topright", "left", "center", "right", "bottomleft", "bottom", "bottomright"]
TROCAR = {f"{e}-{p}" for e in ("normal", "focus", "hover", "minimized", "attention") for p in POS}
for filho in list(raiz):
    if filho.get("id") in TROCAR:
        raiz.remove(filho)

# r11: insígnia do grupo. O Plasma só conhece o elemento "group-expander-<borda>", igual para
# todos os estados: ele fica com o disco neutro (grupo em 2º plano). Os dois elementos a mais são
# escolhidos pelo lançador da Dock (MarcaGrupo) no próprio item nativo, conforme o estado:
#   group-expander-ativo   → cápsula 17×9 na cor de destaque, que cobre o traço de janela ativa
#   group-expander-atencao → losango de aviso com o "+" (o disco esconderia o losango do estado)
# Larguras ímpares (9 e 17) para o "+" de 1 px cair no mesmo pixel nos dois estados.
NEUTRO, MAIS_NEUTRO = {"claro": ("#373E45", "#FFFFFF"), "escuro": ("#D4E3EE", "#112337")}[TEMA]
for filho in list(raiz):
    if (filho.get("id") or "").startswith("group-expander-"):
        raiz.remove(filho)

estilo = raiz.find(f"{{{NS}}}style")
estilo.text = estilo.text.rstrip() + """
        .ColorScheme-Highlight {
            color:#3daee9;
        }
        .ColorScheme-Background {
            color:#eff0f1;
        }
"""

CW, TH, BH = 35, 12, 12          # largura do canto, altura dos cantos de cima e de baixo
OX, OY = 200, 0                  # área livre à direita do desenho do Breeze
vb = [float(v) for v in raiz.get("viewBox").split()]
LARG = 6 * 90                     # 6 colunas de estados

def el(tag, **a):
    e = ET.Element(f"{{{NS}}}{tag}")
    for k, v in a.items():
        e.set(k.replace("_", "-"), str(v))
    return e

# forma do indicador: (metade esquerda no canto esquerdo, metade direita no canto direito, fatia do meio)
# coordenadas locais: cx = borda entre os cantos; o indicador fica 2 px acima da base da célula
def formas(estado):
    if estado == "normal":      # ponto 4 px
        y0, y1 = BH - 6, BH - 2
        esq = f"M{CW},{y0} A2,2 0 0 0 {CW},{y1} Z"
        dirf = f"M0,{y0} A2,2 0 0 1 0,{y1} Z"
        meio = [("rect", dict(x=0, y=y0, width=1, height=4))]
        return "ColorScheme-Text", ".8", esq, dirf, meio, None
    if estado == "focus":       # traço 14×4
        y0, y1 = BH - 6, BH - 2
        esq = f"M{CW},{y0} H{CW-5} A2,2 0 0 0 {CW-5},{y1} H{CW} Z"
        dirf = f"M0,{y0} H5 A2,2 0 0 1 5,{y1} H0 Z"
        meio = [("rect", dict(x=0, y=y0, width=1, height=4))]
        return ATIVO, "1", esq, dirf, meio, None
    if estado == "minimized":   # anel 6 px: coroa preenchida (externo 3, interno 1,5), sem traço
        cy, R, r = BH - 5, 3.0, 1.5
        esq = (f"M{CW},{cy-R} A{R},{R} 0 0 0 {CW},{cy+R} V{cy+r} A{r},{r} 0 0 1 {CW},{cy-r} Z")
        dirf = (f"M0,{cy-R} A{R},{R} 0 0 1 0,{cy+R} V{cy+r} A{r},{r} 0 0 0 0,{cy-r} Z")
        meio = [("rect", dict(x=0, y=cy - R, width=1, height=R - r)), ("rect", dict(x=0, y=cy + r, width=1, height=R - r))]
        return "ColorScheme-Text", ".85", esq, dirf, meio, None
    if estado == "attention":   # losango 6 px, laranja de aviso sobre um losango de 8 px da cor do fundo
        y0, y1 = BH - 8, BH - 2
        esq = f"M{CW},{y0} L{CW-3},{y0+3} L{CW},{y1} Z"
        dirf = f"M0,{y0} L3,{y0+3} L0,{y1} Z"
        meio = [("rect", dict(x=0, y=y0, width=1, height=6))]
        return "ColorScheme-NeutralText", "1", esq, dirf, meio, "contorno"
    raise ValueError(estado)

def caixa(g, w, h):
    g.append(el("rect", x=0, y=0, width=w, height=h, fill="none"))

def realce(g, pos, w, h):
    # realce suave (ponteiro e teclado): retângulo de cantos arredondados (raio 10) em 9 partes
    r = 10
    a = dict(fill="currentColor", opacity=".10")
    if pos == "topleft":
        g.append(el("path", d=f"M{r},0 H{w} V{h} H0 V{r} A{r},{r} 0 0 1 {r},0 Z", **a))
    elif pos == "topright":
        g.append(el("path", d=f"M0,0 H{w-r} A{r},{r} 0 0 1 {w},{r} V{h} H0 Z", **a))
    elif pos == "bottomleft":
        g.append(el("path", d=f"M0,0 H{w} V{h} H{r} A{r},{r} 0 0 1 0,{h-r} Z", **a))
    elif pos == "bottomright":
        g.append(el("path", d=f"M0,0 H{w} V{h-r} A{r},{r} 0 0 1 {w-r},{h} H0 Z", **a))
    else:
        g.append(el("rect", x=0, y=0, width=w, height=h, **a))

def indicador(g, estado, pos):
    classe, opac, esq, dirf, meio, extra = formas(estado)
    if pos == "bottomleft":
        partes = [("path", dict(d=esq))]
    elif pos == "bottomright":
        partes = [("path", dict(d=dirf))]
    elif pos == "bottom":
        partes = meio
    else:
        return
    if extra == "contorno":
        # fundo do losango: um losango 2 px maior, preenchido, sem traço (fica dentro do canto)
        y0, y1 = BH - 9, BH - 1
        fundo = {"bottomleft": [("path", dict(d=f"M{CW},{y0} L{CW-4},{y0+4} L{CW},{y1} Z"))],
                 "bottomright": [("path", dict(d=f"M0,{y0} L4,{y0+4} L0,{y1} Z"))],
                 "bottom": [("rect", dict(x=0, y=y0, width=1, height=8))]}[pos]
        for tag, a in fundo:
            g.append(el(tag, **a, **{"class": "ColorScheme-Background", "fill": "currentColor", "opacity": ".8"}))
    for tag, a in partes:
        if extra == "anel":
            if tag == "path":
                g.append(el(tag, **a, **{"class": classe, "fill": "none", "stroke": "currentColor", "stroke-width": "1.5", "opacity": opac}))
            else:
                cor = {"fill": classe} if classe.startswith("#") else {"class": classe, "fill": "currentColor"}
            g.append(el(tag, **a, **cor, opacity=opac))
        else:
            cor = {"fill": classe} if classe.startswith("#") else {"class": classe, "fill": "currentColor"}
            g.append(el(tag, **a, **cor, opacity=opac))

def insignia(nome, x0, largura, cor, cor_mais, losango=False, borda=None):
    # caixa com 1 px livre em volta: a base da forma fica 1 px acima da borda da Dock
    w, h = largura + (4 if losango else 2), 11
    g = el("g", id=nome, transform=f"translate({x0} 2)")
    caixa(g, w, h)
    c = w / 2
    if losango:
        r = 5.5
        if TEMA == "claro":
            # laranja e vidro claro têm quase a mesma luminância: o contorno escuro separa a forma
            g.append(el("path", d=f"M{c},-1 L{c+6.5},5.5 L{c},12 L{c-6.5},5.5 Z", fill=cor_mais))
            r = 5
        g.append(el("path", d=f"M{c},{5.5-r} L{c+r},5.5 L{c},{5.5+r} L{c-r},5.5 Z", **cor))
    else:
        if borda:   # 1 px por dentro: a caixa continua com a mesma medida
            g.append(el("rect", x=1, y=1, width=largura, height=9, rx=4.5, ry=4.5, fill=borda))
            g.append(el("rect", x=2, y=2, width=largura - 2, height=7, rx=3.5, ry=3.5, **cor))
        else:
            g.append(el("rect", x=1, y=1, width=largura, height=9, rx=4.5, ry=4.5, **cor))
    g.append(el("path", d=f"M{c-2.5},5 h2 v-2 h1 v2 h2 v1 h-2 v2 h-1 v-2 h-2 Z", fill=cor_mais))
    raiz.append(g)

xi = vb[2] + 20
for borda in ("bottom", "top", "left", "right"):
    insignia(f"group-expander-{borda}", xi, 9, dict(fill=NEUTRO), MAIS_NEUTRO); xi += 20
insignia("group-expander-ativo", xi, 17, dict(fill=ATIVO), MAIS); xi += 30
insignia("group-expander-atencao", xi, 9, {"class": "ColorScheme-NeutralText", "fill": "currentColor"}, "#1B1E20", True); xi += 20
# estudo da r13: a cápsula azul com borda interna #061527, para vidro claro no tema escuro
if TEMA == "escuro":
    insignia("group-expander-ativo-borda", xi, 17, dict(fill=ATIVO), MAIS, borda="#061527"); xi += 30
vb[2] = xi

col = 0
def estado_frame(prefixo, estado, com_realce):
    global col
    x0 = vb[2] + 20 + col * 90
    col += 1
    tam = {"topleft": (CW, TH), "top": (1, TH), "topright": (CW, TH),
           "left": (CW, 1), "center": (1, 1), "right": (CW, 1),
           "bottomleft": (CW, BH), "bottom": (1, BH), "bottomright": (CW, BH)}
    oy = {"topleft": 0, "top": 0, "topright": 0, "left": 20, "center": 20, "right": 20, "bottomleft": 30, "bottom": 30, "bottomright": 30}
    ox = {"topleft": 0, "top": 40, "topright": 45, "left": 0, "center": 40, "right": 45, "bottomleft": 0, "bottom": 40, "bottomright": 45}
    for pos in POS:
        w, h = tam[pos]
        g = el("g", id=f"{prefixo}-{pos}", transform=f"translate({x0 + ox[pos]} {oy[pos]})")
        caixa(g, w, h)
        if com_realce:
            rg = el("g", **{"class": "ColorScheme-Text"})
            realce(rg, pos, w, h)
            g.append(rg)
        if estado:
            indicador(g, estado, pos)
        raiz.append(g)

for est in ("normal", "focus", "minimized", "attention"):
    estado_frame(est, est, False)
    estado_frame(f"{est}-hover", est, True)
estado_frame("hover", None, True)            # reserva (o Plasma procura "hover" depois de "<estado>-hover")
estado_frame("launcher-hover", None, True)   # favorito sem janela: só o realce ao apontar
raiz.set("viewBox", f"0 0 {vb[2] + 20 + col * 90} {max(vb[3], 50)}")
arv.write(dst, xml_declaration=False, encoding="unicode")
print("estados:", col, "viewBox", raiz.get("viewBox"))
