#!/usr/bin/env python3
"""Prova r7: variações das fotos externas (mesma foto com outro nome, outra resolução, outro
recorte e a mesma imagem gravada deitada com a orientação EXIF 6)."""
import shutil, sys
from pathlib import Path
from PIL import Image

d = Path(sys.argv[1])
m = d / "montanha-orig.jpg"
if m.exists():
    im = Image.open(m).convert("RGB")
    im.save(d / "foto-montanha.jpg", quality=95)
    shutil.copy(d / "foto-montanha.jpg", d / "foto-montanha-copia.jpg")
    im.resize((1600, round(1600 * im.height / im.width)), Image.LANCZOS).save(d / "foto-montanha-1600.jpg", quality=95)
    w, h = im.size
    im.crop((int(w * 0.35), int(h * 0.05), w, int(h * 0.05) + int((w * 0.65) * 9 / 16))).save(d / "foto-montanha-recorte.jpg", quality=95)
    # pixels deitados (90° anti-horário) + EXIF Orientation=6: quem respeita o EXIF mostra igual à original
    exif = Image.Exif()
    exif[0x0112] = 6
    im.rotate(90, expand=True).save(d / "foto-montanha-exif6.jpg", quality=95, exif=exif.tobytes())
p = d / "panorama-orig.jpg"
if p.exists():
    Image.open(p).convert("RGB").save(d / "foto-panorama.jpg", quality=95)
for f in sorted(d.glob("foto-*.jpg")):
    with Image.open(f) as i:
        print(f.name, i.size, "EXIF orientação", i.getexif().get(0x0112))
