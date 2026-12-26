#!/usr/bin/env python3
"""0.7.1: o ícone de mídia mostra a ação disponível (tocando → pausar; pausado → tocar), como num tocador."""
from base import *

preparar(); som(); papel(MANTIQUEIRA); fixar(); video(); prova("ativar"); time.sleep(18)
r = candidata(); confere("0.7.1 instalada", "pure-glass 0.7.1" in r, r); novo_login()
for t in ("escuro", "claro"):
    tema(t); n = len(simbolos()); parado(); foto(f"m-{t}-sem", 0.3)
    abrir_video(); parado(); foto(f"m-{t}-tocando", 0.4); a = tem("→ serra-media-pause", n)
    mpris("Pause"); time.sleep(2); foto(f"m-{t}-pausado", 0.4); b = tem("→ serra-media-play", n)
    d = ImageChops.difference(abrir_img(f"m-{t}-tocando").crop(FAIXA), abrir_img(f"m-{t}-pausado").crop(FAIXA)).convert("L").point(lambda v: 255 * (v > 40)).getbbox()
    log("ícone de mídia em", d); c = (FAIXA[0] + (d[0] + d[2]) // 2, 20)
    confere(f"{t}: tocando mostra pausar, pausado mostra tocar", a and b, simbolos(n))
    # o clique do meio, que é a ação do próprio Plasma, faz o que o desenho promete
    e0 = tocando(); mover(*c); time.sleep(0.5)
    for x in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": x, "button": "middle"}}]}}); time.sleep(0.05)
    time.sleep(2); foto(f"m-{t}-dica", 0.3); e1 = tocando(); parado(); foto(f"m-{t}-tocando-2", 0.4)
    confere(f"{t}: clique do meio toca, e o ícone volta a pausar", "Paused" in e0 and "Playing" in e1 and igual(f"m-{t}-tocando", f"m-{t}-tocando-2", FAIXA)[0] == 0, f"{e0} {e1}")
    mpris("Stop"); time.sleep(1.2); foto(f"m-{t}-parado"); fechar_video(); parado(); foto(f"m-{t}-fechado", 0.4)
    confere(f"{t}: ao fechar, o topo volta ao que era", igual(f"m-{t}-sem", f"m-{t}-fechado", TOPO)[0] == 0)
erros("mídia"); fim()
