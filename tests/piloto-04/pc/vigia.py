#!/usr/bin/env python3
"""Só ouve: o andamento que o Dolphin informa ao Plasma durante a cópia de teste. Guarda hora, porcentagem e o fim; nenhum nome de arquivo.
uso: vigia.py SAIDA. Sai sozinho depois de 10 minutos."""
import json, os, subprocess, sys, threading, time
saida = open(sys.argv[1], "a", buffering=1); ult = None
p = subprocess.Popen(["busctl", "--user", "--json=short", "--match", "type='method_call',interface='org.kde.JobViewV3'", "monitor"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
threading.Timer(600, lambda: (p.kill(), os._exit(0))).start()
print("ouvindo", file=saida)
for l in p.stdout:
    try: m = json.loads(l)
    except ValueError: continue
    d = (m.get("payload") or {}).get("data") or []; h = time.strftime("%H:%M:%S")
    if m.get("member") == "update" and d and "percent" in d[0]:
        v = d[0]["percent"].get("data"); (v != ult) and print(h, "andamento", v, file=saida); ult = v
    elif m.get("member") == "terminate": print(h, "fim · último andamento", ult, "· código", d[0] if d else "?", "(0 = terminou, 1 = cancelada)", file=saida)
