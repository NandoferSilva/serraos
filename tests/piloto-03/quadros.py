#!/usr/bin/env python3
"""imagens fictícias para os avisos: python3 quadros.py <pasta>"""
import sys
from PIL import Image, ImageDraw
d = sys.argv[1]
def serra(w, h, n):
    im = Image.new("RGB", (w, h)); p = ImageDraw.Draw(im)
    for y in range(h): t = y / h; p.line([(0, y), (w, y)], fill=(int(250 - 120 * t), int(180 - 60 * t), int(110 + 60 * t)))
    for k, c in ((.45, (86, 110, 128)), (.6, (52, 84, 96)), (.78, (28, 54, 60))):
        p.polygon([(0, h), (0, h * (k + .1)), (w * .25, h * k), (w * .5, h * (k + .12)), (w * .75, h * (k - .04)), (w, h * (k + .08)), (w, h)], fill=c)
    p.rectangle([0, 0, w - 1, h - 1], outline=(220, 40, 90), width=max(2, w // 160))      # moldura: qualquer corte aparece
    im.save(f"{d}/{n}.png")
serra(1280, 720, "ampla"); serra(600, 1120, "alta"); serra(120, 68, "pequena"); serra(1800, 420, "muito-larga")
im = Image.new("RGB", (256, 256), (201, 162, 39)); p = ImageDraw.Draw(im); p.ellipse([64, 40, 192, 168], fill=(35, 51, 68)); p.pieslice([30, 160, 226, 340], 180, 360, fill=(35, 51, 68)); p.rectangle([0, 0, 255, 255], outline=(220, 40, 90), width=6); im.save(f"{d}/rosto.png")
