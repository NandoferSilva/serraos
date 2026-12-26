#!/usr/bin/env python3
"""0.7 r7, complemento: o vidro da Central na prova 0.4.2 e na candidata 0.7.0, no mesmo fundo, depois de um
novo login. Atrás do painel há faixas claras e escuras, para a transmissão e o desfoque aparecerem."""
from base import *

CARTAO = (X + 20, Y + 4, X + 354, Y + 14)      # faixa do cartão sem texto, no alto
preparar(); som(); papel(MANTIQUEIRA); fixar()
vm("cat > ~/faixas.qml <<'Q'\nimport QtQuick\nWindow { title: 'Faixas'; width: 1400; height: 700; visible: true; color: '#ffffff'\n Row { Repeater { model: 24; Rectangle { required property int index; width: 60; height: 700; color: index % 2 ? '#101010' : '#f4f4f4' } } } }\nQ", mostra=False)
prova("ativar"); time.sleep(18); novo_login()


def disponivel(): return vm("busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur; journalctl --user -b --no-pager -o cat | grep 'serraos-topo: desfoque' | tail -n 1", mostra=False)[1]


def serie(v):
    log(v, "desfoque:", disponivel())
    abrir("bash -c 'exec $(command -v qml6 || echo /usr/lib/qt6/bin/qml) /home/teste/faixas.qml'"); time.sleep(6)
    janela("Faixas", f"w.frameGeometry = {G('1160, 60, 1400, 700')};"); parado()
    for t in ("escuro", "claro"):
        tema(t)
        for n in ("off", "low", "medium", "high"):
            nivel(n); time.sleep(1); abrir_painel(); parado_painel(); foto(f"{v}-{t}-{n}", 0.4); fechar_painel()
        # sem o efeito no KWin: sólido, com a escolha guardada; e o vidro volta com ele
        nivel("medium"); ui(DESF.format("unloadEffect"), mostra=False); time.sleep(3); abrir_painel(); parado_painel(); foto(f"{v}-{t}-sem-efeito", 0.4); fechar_painel()
        ui(DESF.format("loadEffect"), mostra=False); time.sleep(3); abrir_painel(); parado_painel(); foto(f"{v}-{t}-de-volta", 0.4); fechar_painel()
    janela("Faixas", "w.closeWindow();"); time.sleep(1)


def espalha(n):
    """quanto o fundo listrado aparece no cartão: diferença entre o ponto mais claro e o mais escuro"""
    im = abrir_img(n).crop(CARTAO).convert("L"); a, b = im.getextrema(); return b - a


serie("prova"); r = candidata(); confere("candidata no lugar da prova", "pure-glass 0.7.0" in r, r); novo_login(); serie("candidata")
AREA = (X, Y, X + 374, Y + 330)
for t in ("escuro", "claro"):
    for v in ("prova", "candidata"):
        e = {n: espalha(f"{v}-{t}-{n}") for n in ("off", "low", "medium", "high", "sem-efeito", "de-volta")}
        confere(f"{v} · {t}: sólido ao desativar, vidro em cada nível, e volta", e["off"] <= 2 and e["sem-efeito"] <= 2 and e["medium"] > 4 and e["low"] > 2 and e["high"] >= e["medium"] and abs(e["de-volta"] - e["medium"]) <= 1, e)
    for n in ("off", "low", "medium", "high"):
        q, d = igual(f"prova-{t}-{n}", f"candidata-{t}-{n}", AREA); confere(f"{t} · {n}: candidata igual à prova", q == 0, d)
erros("vidro")
fim()
