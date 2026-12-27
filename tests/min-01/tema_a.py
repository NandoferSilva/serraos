#!/usr/bin/env python3
"""Caminho A: põe um widgets/tooltip próprio numa CÓPIA do estilo do Plasma em uso, na pasta do usuário.
uso: tema_a.py COR OPACIDADE | tema_a.py tirar"""
import os, shutil, sys
nome = "serraos-dock-escuro"
de, para = f"/usr/share/plasma/desktoptheme/{nome}", os.path.expanduser(f"~/.local/share/plasma/desktoptheme/{nome}")
shutil.rmtree(para, ignore_errors=True)
if sys.argv[1] != "tirar":
    shutil.copytree(de, para)
    r, m = 20, 60
    def peca(id_, x, y, w, h, forma): return f'<g id="{id_}">{forma}</g>'
    def jogo(pre, est):
        X = lambda i: (0, r, r + m)[i]
        s = ""
        for id_, d in (("topleft", f"M0 {r}A{r} {r} 0 0 1 {r} 0V{r}Z"), ("topright", f"M{r+m} 0A{r} {r} 0 0 1 {2*r+m} {r}H{r+m}Z"),
                       ("bottomright", f"M{2*r+m} {r+m}A{r} {r} 0 0 1 {r+m} {2*r+m}V{r+m}Z"), ("bottomleft", f"M{r} {2*r+m}A{r} {r} 0 0 1 0 {r+m}H{r}Z")):
            s += f'<path id="{pre}{id_}" d="{d}" {est}/>'
        for id_, x, y, w, h in (("top", r, 0, m, r), ("bottom", r, r + m, m, r), ("left", 0, r, r, m), ("right", r + m, r, r, m), ("center", r, r, m, m)):
            s += f'<rect id="{pre}{id_}" x="{x}" y="{y}" width="{w}" height="{h}" {est}/>'
        return s
    dica = "".join(f'<rect id="hint-{l}-margin" x="0" y="{200 + i * 20}" width="8" height="8" fill="none"/>' for i, l in enumerate(("top", "right", "bottom", "left")))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="300" height="400" viewBox="0 0 300 400">{jogo("", f"""fill="{sys.argv[1]}" fill-opacity="{sys.argv[2]}" """)}<g transform="translate(150 0)">{jogo("mask-", """fill="#000" """)}</g>{dica}</svg>'
    os.makedirs(para + "/widgets", exist_ok=True)
    open(para + "/widgets/tooltip.svg", "w").write(svg)
os.system("rm -f ~/.cache/plasma_theme_* ~/.cache/ksvg-elements*")
