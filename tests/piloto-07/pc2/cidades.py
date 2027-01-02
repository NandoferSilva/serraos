#!/usr/bin/env python3
"""Só lê: a cidade do Tempo do topo, a da previsão da bandeja e a do dia e da noite são a mesma? E onde a previsão aparece. Os nomes e as
coordenadas não saem. uso: cidades.py        o resumo
     cidades.py tudo   os valores, só para o ajudante comparar antes e depois de uma cena"""
import os, re, subprocess as sp, sys
g, c = None, {}
for l in open(os.path.expanduser("~/.config/plasma-org.kde.plasma.desktop-appletsrc"), encoding="utf-8"):
    l = l.rstrip("\n")
    if l.startswith("["): g = l; c.setdefault(g, {})
    elif "=" in l and g: k, v = l.split("=", 1); c[g][k] = v
def grupos(plugin): return [x for x, v in c.items() if v.get("plugin") == plugin]
def val(q, k): return next((c[x + q][k] for x in PL if k in c.get(x + q, {})), "")
def ponto(t):
    p = t.replace("\\s", " ").split("||")
    try: return (float(p[1]), float(p[2])) if len(p) == 3 else None
    except ValueError: return None
def perto(a, b): return bool(a and b and abs(a[0] - b[0]) < .05 and abs(a[1] - b[1]) < .05)
PL = grupos("org.serraos.topo.clima"); topo = val("[Configuration][General]", "lugar"); guardou = val("[Configuration][General]", "previsaoForaDaBarra")
PL = grupos("org.kde.plasma.weather"); previsao = val("[Configuration][WeatherStation]", "placeInfo")
sol = {k: sp.run(["kreadconfig6", "--file", "knighttimerc", "--group", q, "--key", k, "--default", d], capture_output=True, text=True).stdout.strip() for q, k, d in (("General", "Source", "Location"), ("Location", "Automatic", "true"), ("Location", "Latitude", "0"), ("Location", "Longitude", "0"))}
if "tudo" in sys.argv: print(topo, previsao, sol); sys.exit()
igual = lambda p: "a mesma do topo" if perto(ponto(topo), p) else "OUTRA"
print("Cidade no topo:", "escolhida" if topo else "nenhuma")
print("Cidade na previsão da bandeja:", igual(ponto(previsao)) if previsao else "nenhuma")
print("Dia e noite:", "horários fixos" if sol["Source"] != "Location" else "localização automática" if sol["Automatic"] == "true" else "cidade " + igual((float(sol["Latitude"]), float(sol["Longitude"]))))
b = next((v for v in c.values() if "hiddenItems" in v or "shownItems" in v), {}); W = "org.kde.plasma.weather"
print("Previsão do Plasma:", "escondida na lista da seta" if W in b.get("hiddenItems", "") else "sempre na barra" if W in b.get("shownItems", "") else "na barra quando tem cidade")
print("Sempre à vista na bandeja:", b.get("shownItems", "") or "nenhum", "· escondidos:", b.get("hiddenItems", "") or "nenhum")
