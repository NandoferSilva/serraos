#!/usr/bin/env python3
"""Papéis de teste: lisos (medem a opacidade) e listras (padrão da prévia r10)."""
import sys
from PIL import Image
d = sys.argv[1]
W, H = 2560, 1440
for n, c in (("preto", (0, 0, 0)), ("branco", (255, 255, 255)), ("cinza", (128, 128, 128))):
    Image.new("RGB", (W, H), c).save(f"{d}/{n}.png")
faixas = [(8, "0e263a"), (16, "e6eee9"), (24, "12243a"), (32, "e6eee9"), (100, "156495"), (168, "fab256"), (235, "022238"), (306, "faf9f0")]
linha = Image.new("RGB", (W, 1))
for x in range(W):
    p = x % 306
    h = next(c for fim, c in faixas if p < fim)
    linha.putpixel((x, 0), tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)))
linha.resize((W, H), Image.NEAREST).save(f"{d}/listras.png")
