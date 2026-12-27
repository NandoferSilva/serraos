#!/usr/bin/env python3
"""Rodada 2, passo 1: o que a 0.7.2 e o Plasma fazem com mídia, sem a prova."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base2 import *
preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar(); time.sleep(10); fx_preparar()
vm("mkdir -p ~/oceano ~/poente ~/.config/haruna; cd ~; curl -fsSO http://10.0.2.2:8099/janelas.qml; curl -fsS http://10.0.2.2:8099/A-Oceano.webm -o oceano/1-Oceano.webm; cp oceano/1-Oceano.webm oceano/2-Oceano.webm; curl -fsS http://10.0.2.2:8099/B-Poente.webm -o poente/1-Poente.webm; cp poente/1-Poente.webm poente/2-Poente.webm; ls -l oceano poente")
def dbus(n, m): return ui(f"busctl --user call org.mpris.MediaPlayer2.{n} /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player {m}", mostra=False)
def mostra(nome, parte):
    p = icone(parte); pairar(p, 2.4); log(nome, "seletor:", dica()); F(nome); longe()

log("######## arquivo local, direto no Firefox"); abrir("firefox --profile /home/teste/ff --new-window file:///home/teste/oceano/1-Oceano.webm"); time.sleep(25); foto("o1-tela", 0.5); tudo("arquivo local"); mostra("o1-arquivo", "firefox"); fx_fim()
log("######## uma janela com vídeo"); fx(pag("A", "Oceano", "A-Oceano.webm,B-Poente.webm"), 20); log("A anda?", anda("A")); tudo("uma janela"); mostra("o2-uma", "Oceano")
log("######## duas janelas, uma mídia"); fx(pag("P", "Roteiros da serra")); tudo("vídeo + página"); mostra("o3-video-pagina", "Oceano"); log("A anda?", anda("A"))
log("######## duas mídias"); janela("Roteiros", "w.closeWindow();"); time.sleep(2); fx(pag("B", "Poente", "B-Poente.webm,A-Oceano.webm")); log("A anda?", anda("A"), "B anda?", anda("B")); d = tudo("duas mídias"); mostra("o4-duas-midias", "Oceano")
n = sessao(d, "firefox")[0]["nome"] if sessao(d, "firefox") else None
if n:
    ativar_j("Oceano"); time.sleep(1); tudo("com Oceano em foco"); dbus(n, "Pause"); time.sleep(1.5); log("depois de Pause · A anda?", anda("A"), "B anda?", anda("B")); tudo("depois de Pause"); mostra("o5-depois-de-pause", "Oceano")
    dbus(n, "Play"); time.sleep(1.5); log("depois de Play · A anda?", anda("A"), "B anda?", anda("B")); tudo("depois de Play")
    dbus(n, "Next"); time.sleep(2); tudo("depois de Next")
minimizar_j("Poente"); time.sleep(1); mostra("o6-minimizada", "Oceano"); janela("Poente", "w.closeWindow();"); time.sleep(3); tudo("fechei a janela B"); mostra("o7-sobrou-uma", "firefox"); fx_fim()
log("######## dois perfis: dois processos do Firefox"); fx(pag("A", "Oceano", "A-Oceano.webm,B-Poente.webm"), 18); fx(pag("B", "Poente", "B-Poente.webm,A-Oceano.webm"), 25, "ff2"); d = tudo("dois processos"); mostra("o8-dois-processos", "Oceano"); fx_fim()
log("######## Haruna"); abrir_haruna("/home/teste/oceano/1-Oceano.webm", 14); d = tudo("uma janela do Haruna"); mostra("o9-haruna", "haruna"); dbus("haruna", "Pause"); time.sleep(1); tudo("pausado"); dbus("haruna", "Next"); time.sleep(2); tudo("próximo")
abrir_haruna("/home/teste/poente/1-Poente.webm", 10); tudo("segunda abertura, como vem"); haruna_fim(); vm("ls ~/.config/haruna; head -50 ~/.config/haruna/*.conf")
vm("kwriteconfig6 --file haruna/haruna.conf --group General --key UseSingleInstance --type bool false"); abrir_haruna("/home/teste/oceano/1-Oceano.webm", 12); abrir_haruna("/home/teste/poente/1-Poente.webm", 12); d = tudo("duas janelas do Haruna"); mostra("o10-duas-haruna", "haruna")
haruna_fim(); vm("pacman -Si mpv-mpris 2>&1 | head -5; busctl --user list | grep -i mpris")
fim()
