"""Capas fictícias para o ensaio, desenhadas aqui."""
import sys, math
from PIL import Image, ImageDraw, ImageFilter
d = sys.argv[1]
def serra(w, h, ceu, morros, sol):
    im = Image.new("RGB", (w, h)); p = ImageDraw.Draw(im)
    for y in range(h): t = y / h; p.line([(0, y), (w, y)], tuple(int(a + (b - a) * t) for a, b in zip(*ceu)))
    x, y, r, c = sol; p.ellipse([x * w - r * h, y * h - r * h, x * w + r * h, y * h + r * h], c)
    for k, c in enumerate(morros):
        b = .48 + .13 * k; p.polygon([(0, h)] + [(x, h * (b + .07 * math.sin(x / w * (5 + 2 * k) + k * 1.7) + .025 * math.sin(x / w * 23 + k))) for x in range(0, w + 8, 8)] + [(w, h)], c)
    return im.filter(ImageFilter.GaussianBlur(w / 1400))
serra(1280, 720, ((74, 134, 196), (250, 206, 160)), ((126, 150, 176), (80, 112, 128), (52, 84, 84), (28, 54, 50)), (.72, .36, .09, (255, 240, 200))).save(d + "/larga.jpg", quality=92)
serra(1280, 720, ((150, 190, 214), (240, 232, 214)), ((160, 176, 186), (104, 138, 128), (62, 102, 78), (30, 62, 44)), (.24, .3, .06, (255, 250, 230))).save(d + "/larga2.jpg", quality=92)
q = serra(600, 600, ((53, 80, 114), (255, 206, 150)), ((112, 86, 108), (49, 85, 112), (24, 54, 73), (16, 37, 52)), (.64, .44, .15, (255, 231, 174))); q.save(d + "/quadrada.png"); q.resize((90, 90)).save(d + "/pequena.png"); q.resize((32, 32)).save(d + "/minuscula.png")
