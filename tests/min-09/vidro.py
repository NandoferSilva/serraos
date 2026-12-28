#!/usr/bin/env python3
"""0.7.5: o vidro da Dock quando uma janela maximizada volta ao tamanho normal. Primeiro a 0.7.4 (que está no PC), para
ver o defeito; depois a candidata, com as mesmas medidas. Duas provas: a tela e a conversa do Plasma com o KWin."""
import os, re, threading
AQUI9 = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(AQUI9, "candidata.py"); F9 = open(C).read()
exec(compile(F9[:F9.index("\npreparar(com_prova=False)")], C, "exec"))
from PIL import ImageStat
MAX, MIN, DOCK = "meta_l+pgup", "meta_l+pgdn", (900, 1340, 1660, 1440)
def tiro(nome):
    qmp({"execute": "screendump", "arguments": {"filename": f"{os.getcwd()}/{nome}.ppm", "format": "ppm"}})
def le(nome): return Image.open(f"{nome}.ppm").convert("RGB").crop(DOCK)
def dif(a, b): return round(ImageStat.Stat(ImageChops.difference(a, b).convert("L")).mean[0], 2)
def estado(): return consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("konsole") >= 0) SAI([w.maximizeMode, w.minimized, w.frameGeometry.width].join(" "));')
def serie(rot, volta, dur=2.6, guarda=None):
    """depois do comando, fotos da Dock em sequência: quanto cada uma difere da Dock parada, antes de maximizar"""
    t0 = time.time(); volta(); T = []
    while time.time() - t0 < dur:
        a = time.time() - t0; tiro("s"); im = le("s"); T.append((round(a, 2), dif(im, REF[0])))
        if guarda and 0.6 < a < 1.1 and not os.path.exists(f"previa/r07-7-{guarda}.png"): im.save(f"previa/r07-7-{guarda}.png")
    log(rot, " ".join(f"{t}:{d}" for t, d in T)); ruim = [t for t, d in T if t > 0.6 and d > 0.25]
    pronto = next((i for i, (t, d) in enumerate(T) if d < 0.25), None)      # depois de pronta, nenhuma recaída
    ruim += [t for t, d in T[pronto:] if d > 0.25 and t not in ruim] if pronto is not None else []
    return ruim, T
REF = [None]
def repouso(): longe(); time.sleep(2.2); tiro("ref"); REF[0] = le("ref")
def pal(): teclas(MAX, pausa=0)
def cenario(v):
    vm("pkill konsole", mostra=False); time.sleep(1); abrir("konsole"); time.sleep(6); arrumar(); longe()
def ida_e_volta(rot, n=3, guarda=None):
    R = []; repouso()
    for k in range(n):
        pal(); time.sleep(2.2); e = estado(); r, T = serie(f"{rot} {k}", pal, guarda=guarda if k == 0 else None); R.append(r); log("  maximizada:", e, "depois:", estado())
    return R
def rastro(rot, n=4):
    """a conversa do Plasma com o KWin: cada quadro da Dock vai com ou sem desfoque?"""
    vm("mkdir -p ~/.config/systemd/user/plasma-plasmashell.service.d; rm -f ~/rastro.txt; printf '[Service]\\nEnvironment=WAYLAND_DEBUG=client\\nStandardError=file:/home/teste/rastro.txt\\nStandardOutput=null\\n' > ~/.config/systemd/user/plasma-plasmashell.service.d/rastro.conf; systemctl --user daemon-reload", mostra=False)
    ui(PLASMA, mostra=False); time.sleep(20); ativar_j("onsole"); longe(); time.sleep(2)
    vm("wc -l < ~/rastro.txt > ~/inicio", mostra=False)
    for k in range(n): pal(); time.sleep(2.4); pal(); time.sleep(2.6)
    vm("rm -r ~/.config/systemd/user/plasma-plasmashell.service.d; systemctl --user daemon-reload; grep -aE 'background_effect|kwin_blur|wl_region|wl_surface.[0-9]+.commit|create_region' ~/rastro.txt | gzip > ~/r.gz; grep -c . ~/rastro.txt", mostra=False)
    log(vm("ls -l ~/rastro.txt ~/r.gz; cat ~/inicio; grep -am2 background_effect ~/rastro.txt; grep -am1 -B1 -A1 set_blur_region ~/rastro.txt; tail -n 2 ~/rastro.txt | cut -c1-200", mostra=False)[1][:1500])
    h = vm("sed -n \"1,$(cat ~/inicio)p\" ~/rastro.txt | grep -oaE '^\\[[0-9:.]+' | tail -n 1", mostra=False)[1].strip("[ "); ini = sum(1000 * m * float(v) for m, v in zip((3600, 60, 1), h.split(":"))) if h else 0
    subprocess.run("ssh -p 2222 -i chave -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR teste@127.0.0.1 cat r.gz | gunzip > rastro.txt", shell=True)
    ui(PLASMA, mostra=False); time.sleep(18); fixar()
    reg, ef, S = {}, {}, {}
    for l in open("rastro.txt", errors="replace"):
        m = re.match(r"\[(\d+):(\d+):([\d.]+)\]", l)
        if not m or "->" not in l: continue
        t = 1000 * (3600 * int(m[1]) + 60 * int(m[2]) + float(m[3]))
        if x := re.search(r"create_region\(new id wl_region[@#](\d+)\)", l): reg[x[1]] = None
        elif x := re.search(r"wl_region[@#](\d+)\.add\((-?\d+), (-?\d+), (\d+), (\d+)\)", l):
            a = [int(v) for v in x.groups()[1:]]; b = [a[0], a[1], a[0] + a[2], a[1] + a[3]]; o = reg.get(x[1]); reg[x[1]] = b if not o else [min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3])]
        elif x := re.search(r"get_background_effect\(new id ext_background_effect_surface_v1[@#](\d+), wl_surface[@#](\d+)\)", l): ef[x[1]] = x[2]
        elif x := re.search(r"ext_background_effect_surface_v1[@#](\d+)\.set_blur_region\((?:wl_region[@#](\d+)|nil)\)", l): S.setdefault(ef.get(x[1]), {"p": None, "h": []})["p"] = tuple(reg.get(x[2]) or ()) if x[2] else ()
        elif x := re.search(r"ext_background_effect_surface_v1[@#](\d+)\.destroy", l): S.setdefault(ef.get(x[1]), {"p": None, "h": []})["p"] = ()
        elif x := re.search(r"wl_surface[@#](\d+)\.commit", l):
            s = S.get(x[1])
            if s and s["p"] is not None and (not s["h"] or s["h"][-1][1] != s["p"]): s["h"].append((t, s["p"]))
    ini = float(ini or 0); saida = None
    for k, s in S.items():
        L = [r[2] - r[0] for _, r in s["h"] if r]; log(rot, "superfície", k, "larguras", sorted(set(L))[:6], "trocas", len(s["h"]))
        if L and max(L) < 1200 and len(s["h"]) > (len(saida) if saida else 0): saida = [(round(t - ini), r) for t, r in s["h"] if t >= ini - 1500]
    log(rot, "Dock:", saida); saida = saida or []
    # trechos sem desfoque: um por ciclo é o esperado (a janela maximizada)
    sem = [(round(saida[i + 1][0] - saida[i][0]) if i + 1 < len(saida) else None) for i in range(len(saida)) if not saida[i][1]]
    log(rot, "trechos sem desfoque (ms):", sem); return sem, saida
def extras():
    """outros jeitos de a janela sair de cima da Dock, níveis, temas e pressa"""
    repouso(); pal(); time.sleep(2.2); r, T = serie("minimizar a maximizada", lambda: teclas(MIN, pausa=0)); confere("minimizar a janela maximizada", not r, T); arrumar()
    pal(); time.sleep(2); pal(); time.sleep(2); repouso(); pal(); time.sleep(2.2); r, T = serie("fechar a maximizada", lambda: vm("pkill konsole", mostra=False), 4); fim_ = [t for t, d in T if d > 0.25 and t > 0.45]; log("o ícone do Konsole também some; o que conta é o fim igual:", fim_[-3:]); cenario(1)
    repouso()
    for _ in range(11): teclas(MAX, pausa=0.09)
    teclas(MAX, pausa=0); time.sleep(1.5); e = estado(); log("depois de doze teclas:", e)
    if e and e[-1].startswith("3"): log("uma tecla se perdeu e a janela ficou maximizada: a décima terceira a devolve"); pal()
    r, T = serie("depois de doze trocas seguidas", lambda: None, 3); confere("pressa: depois de doze trocas seguidas, a Dock termina com o vidro", estado()[-1].startswith("0") and all(d < 0.25 for t, d in T if t > 0.6), f"{estado()} {T}")
    script_kwin('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("konsole") >= 0) w.frameGeometry = {x: 1700, y: 700, width: 700, height: 738};'); time.sleep(2); script_kwin('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("konsole") >= 0) w.frameGeometry = {x: 1700, y: 200, width: 700, height: 600};'); time.sleep(0.1); tiro("s"); a = dif(le("s"), REF[0]); confere("janela solta que toca a borda de baixo e sai", a < 0.25, a); arrumar()
    for n in ("low", "high"): nivel(n); r = ida_e_volta(f"nível {n}", 2); confere(f"nível {n}", not any(r), r)
    nivel("off"); r = ida_e_volta("nível off", 1); confere("transparência desligada: continua sólida", not any(r), r); nivel("medium")
    tema("claro"); r = ida_e_volta("tema claro", 2, "claro"); confere("tema claro", not any(r), r); tema("escuro")
    ui(DESF.format("unloadEffect"), mostra=False); time.sleep(3); r = ida_e_volta("sem o efeito de desfoque", 1); confere("sem o desfoque do KWin: sólida o tempo todo", not any(r), r); ui(DESF.format("loadEffect"), mostra=False); time.sleep(3)
    ui("kwriteconfig6 --file kdeglobals --group KDE --key AnimationDurationFactor --notify 0", mostra=False); time.sleep(3); pal(); time.sleep(3); pal(); time.sleep(3); r = ida_e_volta("sem animações", 2); confere("animações do sistema desligadas", not any(r), r)
    ui("kwriteconfig6 --file kdeglobals --group KDE --key AnimationDurationFactor --notify 3", mostra=False); time.sleep(3); repouso(); pal(); time.sleep(3); r, T = serie("animações três vezes mais lentas", pal, 4); confere("animações lentas: o vidro acompanha e termina igual", not [t for i, (t, d) in enumerate(T) if d > 0.25 and any(y < 0.25 for x, y in T[:i])], T); ui("kwriteconfig6 --file kdeglobals --group KDE --key AnimationDurationFactor --notify --delete", mostra=False); time.sleep(3)
    ui(PLASMA, mostra=False); time.sleep(18); fixar(); r = ida_e_volta("depois de reabrir o Plasma", 2); confere("depois de reabrir o Plasma", not any(r), r)

preparar(com_prova=False); papel(MANTIQUEIRA); fixar()
r = vm("cd ~ && curl -fsSO http://10.0.2.2:8099/serraos-pure-glass-0.7.4-1-x86_64.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-pure-glass-0.7.4-1-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass", 200)[1]
ui("serraos-pure-glass miniaturas ativar", 60); time.sleep(16); novo_login(); som(); nivel("medium"); cenario(1)
log("######## 1. a 0.7.4: o defeito aparece?", r[-30:])
R4 = ida_e_volta("0.7.4", 3, "0.7.4-depois"); confere("a VM reproduz o defeito do PC na 0.7.4", all(R4), R4); s4, _ = rastro("0.7.4"); confere("na 0.7.4 o desfoque cai uma segunda vez depois de cada volta", len([x for x in s4 if x and 1000 < x < 1700]) >= 3, s4)
log("######## 2. a candidata"); guardar("antes"); r = candidata(); confere("entra como atualização da 0.7.4", "serraos-pure-glass 0.7.5-1" in r, r[-300:]); ui(PLASMA, mostra=False); time.sleep(18); fixar(); cenario(1); guardar("depois"); d = compara("antes", "depois"); confere("nenhuma preferência muda", d == "", d)
log(vm("journalctl --user -b --no-pager -o cat | grep -o \"dock · nível.*\" | tail -n 1", mostra=False)[1]); R5 = ida_e_volta("candidata", 4, "0.7.5-depois"); confere("a Dock volta com o vidro, sem o trecho transparente", not any(R5), R5); s5, D5 = rastro("candidata"); confere("um só trecho sem desfoque por ciclo: a janela maximizada", 0 < len(s5) <= 5 and all(x is None or x > 1500 for x in s5), s5); log("trechos curtos na candidata (ms):", [x for x in s5 if x and x < 1500]); log("seguindo a animação:", vm("journalctl --user -b --no-pager -o cat | grep -c 'seguindo a animação'", mostra=False)[1])
cenario(1); bloco(extras); erros("vidro")
log("######## 3. volta"); vm("pkill konsole", mostra=False); r = vm("sudo pacman -U --noconfirm ~/serraos-pure-glass-0.7.4-1-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass", 200)[1]; ui(PLASMA, mostra=False); time.sleep(18); guardar("volta"); d = compara("antes", "volta"); confere("a volta à 0.7.4 não deixa nada para trás", "0.7.4-1" in r and d == "", d)
fim()
