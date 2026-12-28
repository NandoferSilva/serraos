"""Lê a conversa do Plasma com o KWin (WAYLAND_DEBUG) e confere, em cada quadro da janela da bandeja, se a região de desfoque
tem o tamanho do quadro. Uso: rastro.py ARQUIVO"""
import re, sys
reg, ef, xs, S, velhas = {}, {}, {}, {}, []
def caixa(o, a): b = (a[0], a[1], a[0] + a[2], a[1] + a[3]); return b if not o else (min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3]))
nova = lambda: dict(geo=None, blur=None, buf=False, quadros=[])
for l in open(sys.argv[1], errors="replace"):
    if "->" not in l: continue
    if m := re.search(r"create_region\(new id wl_region[#@](\d+)\)", l): reg[m[1]] = None
    elif m := re.search(r"wl_region[#@](\d+)\.add\((-?\d+), (-?\d+), (\d+), (\d+)\)", l): reg[m[1]] = caixa(reg.get(m[1]), [int(v) for v in m.groups()[1:]])
    elif m := re.search(r"get_background_effect\(new id \w+[#@](\d+), wl_surface[#@](\d+)\)", l): ef[m[1]] = m[2]
    elif m := re.search(r"get_xdg_surface\(new id xdg_surface[#@](\d+), wl_surface[#@](\d+)\)", l): xs[m[1]] = m[2]; velhas.append(S.get(m[2])); S[m[2]] = nova()
    elif m := re.search(r"xdg_surface[#@](\d+)\.set_window_geometry\((-?\d+), (-?\d+), (\d+), (\d+)\)", l): S.setdefault(xs.get(m[1]), nova())["geo"] = (int(m[4]), int(m[5]))
    elif m := re.search(r"background_effect_surface_v1[#@](\d+)\.set_blur_region\((?:wl_region[#@](\d+))?", l): S.setdefault(ef.get(m[1]), nova())["blur"] = reg.get(m[2]) if m[2] else None
    elif m := re.search(r"wl_surface[#@](\d+)\.attach\((nil|0,)?", l): S.setdefault(m[1], nova())["buf"] = m[2] is None
    elif m := re.search(r"wl_surface[#@](\d+)\.commit", l):
        s = S.setdefault(m[1], nova())
        if s["buf"] and s["geo"] and s["geo"][0] == 448: s["quadros"].append((l.split("]")[0].strip("[ "), s["geo"], s["blur"]))
for k, s in enumerate([x for x in velhas if x] + list(S.values())):
    q = s["quadros"]
    if not q: continue
    ruins = [x for x in q if x[2] is None or (x[2][2], x[2][3]) != x[1]]; T = []
    for x in q:
        if not T or T[-1] != x[1][1]: T.append(x[1][1])
    print(f"abertura {k}: {len(q)} quadros, alturas em sequência {T}, quadros com desfoque de outro tamanho: {len(ruins)} {ruins[:6]}")
