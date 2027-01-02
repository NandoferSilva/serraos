#!/usr/bin/env python3
"""Só lê: som, Bluetooth e brilho deste computador, uma linha por item. Os endereços dos aparelhos não saem.
uso: aparelhos.py            tudo
     aparelhos.py padrao     as linhas que os testes devem devolver como estavam"""
import json, re, subprocess as sp, sys
def roda(*a):
    try: return sp.run(a, capture_output=True, text=True, timeout=10).stdout
    except (OSError, sp.TimeoutExpired): return ""
def pa(q):
    try: return json.loads(roda("pactl", "-f", "json", "list", q) or "[]")
    except ValueError: return []
info = dict(l.split(": ", 1) for l in sp.run(["pactl", "info"], capture_output=True, text=True, env={"LC_ALL": "C", **{k: v for k, v in __import__("os").environ.items() if k not in ("LC_ALL", "LANGUAGE")}}).stdout.splitlines() if ": " in l)
nivel = lambda x: "/".join(sorted({v["value_percent"] for v in x["volume"].values()}))
for q, rot, chave in (("sinks", "Saída", "Default Sink"), ("sources", "Entrada", "Default Source")):
    for x in sorted(pa(q), key=lambda x: x["description"]):
        if x["name"].endswith(".monitor") or x.get("properties", {}).get("device.class") == "monitor": continue
        print(f"{rot}: {x['description']} · {nivel(x)} · {'mudo' if x['mute'] else 'com som'}{' · em uso' if x['name'] == info.get(chave) else ''}")
for l in roda("bluetoothctl", "devices", "Connected").splitlines():
    m = re.match(r"Device \S+ (.*)", l); m and print("Bluetooth ligado a:", m[1])
print("Rádio Bluetooth:", "ligado" if "Powered: yes" in roda("bluetoothctl", "show") else "desligado")
no = "/org/kde/ScreenBrightness"
for t in re.findall(r'"(\w+)"', roda("busctl", "--user", "get-property", "org.kde.ScreenBrightness", no, "org.kde.ScreenBrightness", "DisplaysDBusNames")):
    v = [roda("busctl", "--user", "get-property", "org.kde.ScreenBrightness", f"{no}/{t}", "org.kde.ScreenBrightness.Display", p).split(" ", 1)[-1].strip().strip('"') for p in ("Label", "Brightness", "MaxBrightness")]
    if v[2].isdigit() and int(v[2]): print(f"Brilho: {v[0]} · {round(100 * int(v[1]) / int(v[2]))}%")
