#!/usr/bin/env python3
"""Junta as medidas do ajudante. uso: resumo.py PASTA [REGISTRO_DO_MANGOHUD]
Cada linha de medidas.txt: cena trecho modo início fim plasma kwin gpu (hora em segundos; plasma e kwin em ms de processador por segundo).
Com o registro do MangoHud, separa os quadros do jogo pelos horários dos trechos."""
import csv, os, statistics as st, sys
R = sys.argv[1]; L = [l.split() for l in open(os.path.join(R, "medidas.txt")) if l.strip()]
nome = {"voltar": "Plasma", "ativar": "Maré"}; n = lambda v, c=1: f"{v:.{c}f}".replace(".", ",")
def quadros(arq):
    """[(hora, ms, gpu)]: a hora sai da última gravação do arquivo e da coluna elapsed (ns desde o começo do registro)"""
    fim = os.stat(arq).st_mtime; cab, q = None, []
    for l in csv.reader(open(arq, errors="replace")):
        if "frametime" in l: cab = l; continue
        if cab and len(l) == len(cab):
            try: d = dict(zip(cab, l)); q.append((float(d["elapsed"]) / 1e9, float(d["frametime"]), float(d["gpu_load"])))
            except ValueError: pass
    return [(fim - q[-1][0] + t, ms, g) for t, ms, g in q] if q else []
def pc(v, p): v = sorted(v); return v[min(len(v) - 1, int(len(v) * p))]
for cena, titulo in (("mesa", "Área de trabalho, Dock à vista"), ("jogo", "Jogo em tela cheia, a mesma cópia em andamento")):
    T = [l for l in L if l[0] == cena]
    if not T: continue
    print(f"\n{titulo} (trechos de {round(float(T[0][4]) - float(T[0][3]))} s)"); Q = quadros(sys.argv[2]) if cena == "jogo" and len(sys.argv) > 2 else []; S = {}
    for _, k, m, a, b, p, w, g in T:
        t = f"  {k} · {nome[m]:6} · Plasma {n(float(p))} · KWin {n(float(w))} ms/s"; S.setdefault(m, []).append([float(p), float(w)])
        if g != "-" and not Q: t += f" · placa de vídeo {n(float(g), 0)}%"
        f = [(ms, u) for h, ms, u in Q if float(a) <= h <= float(b)]
        if f:
            v = [x[0] for x in f]; t += f" · {len(v)} quadros · mediana {n(st.median(v), 2)} · p99 {n(pc(v, .99), 2)} · maior {n(max(v), 1)} ms · {n(1000 * len(v) / sum(v))} FPS · placa {n(st.mean(x[1] for x in f), 0)}%"; S[m][-1] += [v]
        elif cena == "jogo": t += " · sem tempos de quadro"
        print(t)
    for m, v in S.items():
        t = f"  média {nome[m]:6} · Plasma {n(st.mean(x[0] for x in v))} · KWin {n(st.mean(x[1] for x in v))} ms/s"; j = [ms for x in v if len(x) > 2 for ms in x[2]]
        if j: t += f" · {len(j)} quadros · mediana {n(st.median(j), 2)} · p99 {n(pc(j, .99), 2)} ms · {n(1000 * len(j) / sum(j))} FPS"
        print(t)
