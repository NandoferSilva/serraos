# Gera as miniaturas dos temas globais SerraOS Claro/Escuro (Configurações rápidas,
# Tema global): Mantiqueira + uma janela + as três ilhas. Rodar: python3 gerar.py
from PIL import Image, ImageDraw, ImageFilter
import os
aqui = os.path.dirname(os.path.abspath(__file__))
pp = os.path.join(aqui, '..', 'papeis-de-parede', 'mantiqueira')
W, H = 1920, 1080

def tela(escuro):
    fundo = Image.open(os.path.join(pp, 'noite.jpg' if escuro else 'dia.jpg')).convert('RGB')
    fundo = fundo.resize((W, round(fundo.height * W / fundo.width)), Image.LANCZOS).crop((0, 0, W, H))
    img = fundo.copy()
    d = ImageDraw.Draw(img, 'RGBA')
    janela = (40, 44, 50) if escuro else (252, 252, 252)
    barra = (49, 54, 59) if escuro else (239, 240, 241)
    texto = (92, 97, 102) if escuro else (201, 205, 209)
    x0, y0, x1, y1 = 330, 150, 1450, 770
    # sombra
    sombra = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle((x0, y0 + 16, x1, y1 + 16), 18, fill=(0, 0, 0, 110))
    img.paste(sombra.filter(ImageFilter.GaussianBlur(28)), (0, 0), sombra.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle((x0, y0, x1, y1), 14, fill=janela)
    d.rounded_rectangle((x0, y0, x1, y0 + 64), 14, fill=barra)
    d.rectangle((x0, y0 + 40, x1, y0 + 64), fill=barra)
    for i, larg in enumerate([0.72, 0.55, 0.64, 0.40]):
        yy = y0 + 130 + i * 70
        d.rounded_rectangle((x0 + 80, yy, x0 + 80 + (x1 - x0 - 160) * larg, yy + 26), 13, fill=texto)
    # ilhas (vidro)
    ilha = (30, 33, 38, 200) if escuro else (248, 248, 250, 185)
    for caixa in [(24, 990, 150, 1056), (720, 982, 1200, 1064), (1600, 990, 1896, 1056)]:
        recorte = fundo.crop(caixa).filter(ImageFilter.GaussianBlur(18))
        img.paste(recorte, caixa[:2])
        ImageDraw.Draw(img, 'RGBA').rounded_rectangle(caixa, 20, fill=ilha)
    d = ImageDraw.Draw(img, 'RGBA')
    cores = [(64, 132, 214), (88, 166, 255), (236, 112, 38), (46, 52, 64), (60, 60, 60), (39, 174, 196)]
    for i, c in enumerate(cores):
        cx = 780 + i * 70
        d.rounded_rectangle((cx, 997, cx + 52, 1049), 12, fill=c)
    return img

for nome, escuro in [('claro', False), ('escuro', True)]:
    im = tela(escuro)
    destino = os.path.join(aqui, nome)
    os.makedirs(destino, exist_ok=True)
    im.save(os.path.join(destino, 'fullscreenpreview.jpg'), quality=88)
    im.resize((600, 338), Image.LANCZOS).save(os.path.join(destino, 'preview.png'))
