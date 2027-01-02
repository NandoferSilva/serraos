#!/usr/bin/env python3
"""Ajustes de Volume e bandeja, rodada 1: a linha do som na escala do volume e as dicas caladas com um painel aberto. Candidata 0.7.15-1 sobre a 0.7.14-1, só na VM.
PARTES: som (música, pausa, mudo, zero), saidas (virtual, física, 100% e 150%), dicas, integra."""
import os, wave, struct, math, random
AQ_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ_, "base4.py")).read(), os.path.join(AQ_, "base4.py"), "exec"))
F4 = open(os.path.join(AQ_, "prova.py")).read(); exec(compile(F4[F4.index("def fluxos4()"):F4.index("def volume_():")], "prova.py", "exec")); exec(compile(F4[F4.index("AUM_ = "):F4.index("def aviso_():")], "prova.py", "exec")); exec(compile(F4[F4.index("def todos4("):F4.index("def abas4(")], "prova.py", "exec"))
_pp = F4.index("PREFS = "); exec(F4[_pp:F4.index("\n", _pp)], globals())
FM = open(os.path.join(AQ_, "..", "min-01", "prova.py")).read(); exec(FM[FM.index("def consulta("):FM.index("def dica()")], globals())
SEQ = globals().get("SEQ") or [0]; QUAIS = (os.environ.get("PARTES") or "som saidas dicas integra").split()
NO = "org.kde.plasma.notifications"; APL = 'x instanceof T.TabButton && x.text === "Aplicativos"'; DIS = 'x instanceof T.TabButton && x.text === "Dispositivos"'
def modo(q, a): r = ui(f"serraos-pure-glass {q} {a}", 60)[1]; time.sleep(1.5); return r
def aperta():
    for d in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}}); time.sleep(0.07)

# ---- som
CENA = ((0, 3, "fraco"), (3, 7, "forte"), (7, 9.5, "pausa"), (9.5, 12, "fraco"))
def sons_():
    """12 s com sinal fraco, forte, pausa e fraco; um arquivo só com silêncio digital; e um chiado de -66 dB"""
    g = random.Random(4); r = 44100
    def mus(t):
        b = t % .5; c = t % 1 - .5
        v = math.sin(2 * math.pi * (50 + 60 * math.exp(-b * 30)) * b) * math.exp(-b * 14) + (.6 * g.gauss(0, 1) * math.exp(-c * 22) if c > 0 else 0) + .25 * math.copysign(1, math.sin(2 * math.pi * 55 * t)) * (.6 + .4 * math.sin(math.pi * .5 * t)) + .12 * sum(math.sin(2 * math.pi * f * t) for f in (220, 277, 330))
        return math.tanh(1.1 * v)
    def grava(n, f, s): w = wave.open(f"papeis/{n}.wav", "wb"); w.setparams((1, 2, r, 0, "NONE", "")); w.writeframes(b"".join(struct.pack("<h", int(32000 * max(-1, min(1, f(i / r))))) for i in range(int(r * s))) * 15); w.close()      # 3 min sem recomeçar: cada recomeço refaz a linha no painel
    nv = lambda t: next({"fraco": .06, "forte": .95, "pausa": 0}[q] for a, b, q in CENA if a <= t < b); grava("sequencia", lambda t: mus(t) * nv(t), 12); grava("silencio", lambda t: 0, 12); grava("chiado", lambda t: .0005 * g.choice((-1, 1)), 12)
    vm(f"cd ~; for x in sequencia silencio chiado; do curl -fsSO {WEB}/$x.wav; done; ls -l *.wav")
def toca_(nome, arq, vol, laco=True, saida=""):
    vm(f"systemctl --user stop toca-{nome.split()[0].lower()} 2>/dev/null; systemd-run --user --collect -q --unit=toca-{nome.split()[0].lower()} bash -c \"while true; do PULSE_PROP='application.name=\\\"{nome}\\\" state.restore-props=false' paplay {('--device=' + saida) if saida else ''} --client-name='{nome}' --volume={round(vol * 65536)} ~/{arq}.wav; {'' if laco else 'break;'} done\"", mostra=False)
def para_(*n): vm("; ".join(f"systemctl --user stop toca-{x}" for x in n or ("musica", "navegador")) + " 2>/dev/null", mostra=False)
OUVE = """if (S.guarda.t) S.guarda.t.destroy(); S.guarda.l = []; const p = S.painel(), alvo = %s; const bs = S.todos(p, (x) => S.vista(x) && x instanceof T.Slider && ("volumeObject" in x)).filter(alvo);
  const cs = bs.map((b) => S.todos(b, (x) => x.objectName === "serraos-linha")[0]); const t0 = Date.now(); S.guarda.t = Qt.createQmlObject("import QtQuick; Timer { interval: 50; repeat: true; running: true }", S);
  S.guarda.t.triggered.connect(() => S.guarda.l.push([Date.now() - t0].concat(bs.map((b, k) => [+b.volume.toFixed(5), cs[k] && cs[k].visible ? +cs[k].width.toFixed(1) : 0, Math.round(b.position * 1000) / 10, cs[k] ? Math.round(cs[k].parent.width) : 0])))); return bs.length"""
def ouvir(seg, filtro="(b) => true"):
    """a cada 50 ms: o nível que o Plasma leu, a largura da linha, a posição da barra e o preenchido, por barra"""
    n = S5("return (function () { " + OUVE % filtro + " })()"); time.sleep(seg); return S5("const l = S.guarda.l; S.guarda.t.destroy(); S.guarda.t = null; return l"), n
def filmar(nome, seg, cx):
    """quadros do painel, com a hora de cada um: o clipe é montado depois"""
    os.makedirs(f"previa/clipe-{nome}", exist_ok=True); t0 = time.time(); k = 0; H = []
    while time.time() - t0 < seg:
        t = time.time() - t0; qmp({"execute": "screendump", "arguments": {"filename": f"{os.getcwd()}/t.ppm", "format": "ppm"}}); Image.open("t.ppm").convert("RGB").crop(cx).save(f"previa/clipe-{nome}/{k:04d}.png", compress_level=1); H.append(round(t, 3)); k += 1
    json.dump(H, open(f"previa/clipe-{nome}/tempos.json", "w")); log("clipe", nome, len(H), "quadros em", seg, "s")
def resumo(L, k=1):
    x = [q[k][1] for q in L]; return dict(min=min(x), mediana=sorted(x)[len(x) // 2], max=max(x), cheio=L[0][k][3], colada=round(sum(v >= L[0][k][3] - 12 and v > 0 for v in x) / len(x), 2), amostras=len(x))
def trechos(L, k=1):
    """separa a sequência pela música: a pausa é o trecho mais longo de nível zero"""
    z = [i for i, q in enumerate(L) if q[k][0] == 0]; return z
def som_():
    sons_(); para_(); vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null; pactl set-sink-volume fone 40%", mostra=False); cx = (2090, 40, 2550, 420)
    for cor in ("escuro", "claro"):
        tema(cor)
        for m in ("voltar", "ativar"):
            modo("linha", m); toca_("Navegador", "silencio", .4); toca_("Musica da serra", "sequencia", .4); time.sleep(1.5); abrir4(VO); toca4(APL, 1.2); longe4()
            L, n = ouvir(13); log("AMOSTRAS", cor, m, json.dumps(L[::4])); r = [resumo(L, k + 1) for k in range(n)]; log("LINHA", cor, m, "a 40%:", r); globals().setdefault("RS", {})[cor, m] = r
            for q, ok in (("forte", lambda v: v > .0065), ("fraco", lambda v: 0 < v < .0045)):
                w = sorted(x[k][1] for x in L for k in range(1, n + 1) if ok(x[k][0])); log("TRECHO", cor, m, q, dict(n=len(w), p5=w[len(w) // 20], mediana=w[len(w) // 2], p95=w[int(len(w) * .95)], no_limite=round(sum(v >= 105.5 for v in w) / len(w), 3)) if w else None)
            filmar(f"{cor}-{m}", 12.2, cx); P4(f"aj-{cor}-{m}"); fechar4()
    A = RS["escuro", "ativar"]; mu, si = max(A, key=lambda r: r["max"]), min(A, key=lambda r: r["max"])
    confere("a 40%: a linha da música passa bem da de antes, e a fonte em silêncio não tem linha", mu["max"] > 80 and mu["max"] > 1.5 * max(r["max"] for r in RS["escuro", "voltar"]) and si["max"] == 0, (RS)); confere("a linha some na pausa", mu["min"] == 0, mu); confere("a linha nunca passa do botão e não fica colada nele", mu["max"] <= mu["cheio"] - 9.5 and mu["colada"] < .25, mu)
    # 55%, mudo de A com B tocando, zero e retorno
    tema("escuro"); toca_("Navegador", "sequencia", .4); toca_("Musica da serra", "sequencia", .55); time.sleep(1.5); abrir4(VO); toca4(APL, 1.2); longe4(); L, n = ouvir(6); log("a 55%:", [resumo(L, k + 1) for k in range(n)])
    f0 = fluxos4(); m = centro(linha4("Musica", 'x instanceof T.ToolButton && x.text === "Silenciar"')); clicar(*m); time.sleep(0.8); longe4(); L, n = ouvir(6); r = [resumo(L, k + 1) for k in range(n)]; f1 = fluxos4(); P4("aj-mudo-de-um"); log("mudo de um:", r, f0, f1); confere("mudo de A: a linha de A some, a de B continua, e o valor fica guardado", sorted(x["max"] > 20 for x in r) == [False, True] and f1["Musica da serra"][0] == f0["Musica da serra"][0] and f1["Musica da serra"][1] and not f1["Navegador"][1], (r, f1))
    clicar(*m); time.sleep(0.8); longe4(); L, n = ouvir(6); r = [resumo(L, k + 1) for k in range(n)]; confere("de volta do mudo: as duas linhas", all(x["max"] > 20 for x in r), r)
    vm("n=$(LC_ALL=C pactl -f json list sink-inputs | python3 -c 'import json,sys; print([x[\"index\"] for x in json.load(sys.stdin) if x[\"properties\"].get(\"application.name\")==\"Musica da serra\"][0])'); pactl set-sink-input-volume $n 0; echo $n > ~/n", mostra=False); time.sleep(1); L, n = ouvir(3); r = [resumo(L, k + 1) for k in range(n)]; P4("aj-zero"); confere("em zero: sem linha", min(x["max"] for x in r) == 0 and max(x["max"] for x in r) > 0, r); vm("pactl set-sink-input-volume $(cat ~/n) 55%", mostra=False); time.sleep(1); L, n = ouvir(6); r = [resumo(L, k + 1) for k in range(n)]; confere("de volta do zero: as duas linhas", all(x["max"] > 20 for x in r), r)
    # arrastar com som
    s = S5('const b = S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Slider)[0]; return S.ret(b)'); clicar(round(s[0] + s[2] * .7), round(s[1] + s[3] / 2)); time.sleep(0.6); longe4(); L, n = ouvir(3); r = [resumo(L, k + 1) for k in range(n)]; confere("clicar na barra muda o valor, e a linha acompanha", 65 <= max(L[-1][k + 1][2] for k in range(n)) <= 75 and all(x["max"] <= x["cheio"] - 9.5 for x in r), (r, fluxos4())); fechar4()
    para_("navegador"); toca_("Musica da serra", "chiado", 1.0); time.sleep(1); abrir4(VO); toca4(APL, 1.2); L, n = ouvir(3); r = [resumo(L, k + 1) for k in range(n)]; confere("chiado de -66 dB não vira reprodução", L[-1][1][0] > 0 and r[0]["max"] == 0, (r, L[-1])); fechar4(); para_()
    esc = lambda: vm("LC_ALL=C pactl -f json list source-outputs | grep -o PlasmaPA-VolumeMeter | wc -l", mostra=False)[1].strip(); toca_("Musica da serra", "sequencia", .4); R = {}
    for m in ("voltar", "ativar"): modo("linha", m); f0 = esc(); abrir4(VO); a = esc(); toca4(APL, 1.2); b = esc(); fechar4(); time.sleep(1.5); R[m] = (f0, a, b, esc())
    confere("as mesmas leituras de som de antes, e nenhuma com o painel fechado", R["voltar"] == R["ativar"] and R["ativar"][0] == R["ativar"][3] == "0", R); para_()
def recomeco_():
    """um som que começa com o painel já aberto: a leitura do Plasma se liga sempre?"""
    sons_(); para_(); vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); abrir4(VO); toca4(APL, 1.0); longe4(); LE = """const b = S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Slider && ("volumeObject" in x)).filter((b) => b.volumeObject && String(b.volumeObject.properties["application.name"]).indexOf("Musica") === 0)[0]; if (!b) return null; const c = S.todos(b, (x) => x.objectName === "serraos-linha")[0], m = b.data ? [...b.data].filter((x) => x && ("available" in x))[0] : null; return [+b.volume.toFixed(5), c && c.visible ? Math.round(c.width) : 0, b.volumeObject.deviceIndex, m ? m.available : null]"""
    N = {}
    for m in ("voltar", "ativar", "voltar", "ativar"):
        modo("linha", m); V = []
        for k in range(12):
            toca_("Musica da serra", "sequencia", .4); time.sleep(2.2); r = [S5(LE) for _ in range(3)]; V.append(any(x and x[0] > 0 and x[3] for x in r)); (None if V[-1] else log("sem leitura:", r))
        n = vm("LC_ALL=C pactl -f json list source-outputs | grep -o PlasmaPA-VolumeMeter | wc -l", mostra=False)[1].strip(); log("RECOMECO", m, "· o Plasma vê a linha nativa:", S5('const o = Qt.createQmlObject("import QtQml; import org.serraos.controles; QtObject { property bool v: Preferencia.linhaDoPlasma }", S); const v = o.v; o.destroy(); return v'), "com leitura:", sum(V), "de", len(V), "leituras abertas:", n); N[m] = N.get(m, []) + [(sum(V), n)]
    confere("som que começa com o painel aberto: a linha aparece sempre, com uma leitura só", all(x == (12, "1") for x in N["ativar"]), N)
    # o som muda de saída com o painel aberto
    for m in ("voltar", "ativar"):
        modo("linha", m); toca_("Musica da serra", "sequencia", .4); time.sleep(1); fechar4(); abrir4(VO); toca4(APL, 1.0); R = []
        for d in ("ryzen", "fone", "dell", "fone"):
            vm(f"pactl move-sink-input $(LC_ALL=C pactl -f json list sink-inputs | python3 -c 'import json,sys; print([x[\"index\"] for x in json.load(sys.stdin) if x[\"properties\"].get(\"application.name\")==\"Musica da serra\"][0])') {d}", mostra=False); time.sleep(1.2); r = [S5(LE) for _ in range(8)]; R.append(any(x and x[0] > 0 for x in r))
        log("MUDANCA DE SAIDA", m, R); N["muda", m] = R
    confere("o som muda de saída: a linha continua", all(N["muda", "ativar"]), N)
    # e o som que já tocava quando o painel abre
    fechar4(); V = []
    for k in range(10):
        abrir4(VO); toca4(APL, 1.0); r = [S5(LE) for _ in range(3)]; V.append(all(x and x[3] for x in r))
        if not V[-1]: log("sem leitura ao abrir:", r, S5('return [S.painel() !== null, S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.TabBar).map((x) => x.currentIndex), S.todos(S.painel(), (x) => S.vista(x) && ("volumeObject" in x)).map((x) => [String(x.volumeObject.properties["application.name"]), x.visible, x.showVolumeIndicator])]'), vm("LC_ALL=C pactl list sink-inputs | grep -E 'Sink:|application.name|Corked'; pactl list short sinks", mostra=False)[1]); P4(f"rec-sem-{k}")
        fechar4()
    confere("som já tocando quando o painel abre: a linha aparece sempre", all(V), V); para_()
def saidas_():
    """a mesma música numa saída virtual, numa que não aplica o volume na leitura e na placa de som da VM"""
    sons_(); para_(); vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null; pactl load-module module-null-sink sink_name=fisica \"sink_properties='device.description=\\\"Saida sem volume na leitura\\\" monitor.channel-volumes=false node.virtual=false'\"; lspci | grep -i audio; pactl list short sinks", mostra=True)
    hda = [l.split("\t")[1] for l in vm("pactl list short sinks", mostra=False)[1].splitlines() if "alsa_output" in l]; log("placa da VM:", hda); log(vm("LC_ALL=C pactl list sinks | grep -E 'Name:|channel-volumes|media.class|Flags'")[1]); T = {}
    for s in ["fone", "fisica"] + hda[:1]:
        for v in (40, 55, 100):
            vm(f"pactl set-default-sink {s}; pactl set-sink-mute {s} 0; pactl set-sink-volume {s} {v}%", mostra=False); toca_("Musica da serra", "sequencia", 1.0, saida=s); time.sleep(1.2); abrir4(VO); toca4(DIS, 1.0); L, n = ouvir(9, "(b) => b.volumeObject && b.volumeObject.default === true && String(b.volumeObject.properties['media.class']).indexOf('Sink') >= 0"); r = resumo(L); nv = max(q[1][0] for q in L); T[s, v] = (round(nv, 4), r); log("SAIDA", s, v, "nível máximo lido", round(nv, 4), r)
            if v == 40: longe4(); P4(f"sa-{s[:6]}-{v}")
            fechar4()
    vir, fis = T["fone", 40], T["fisica", 40]; confere("a saída virtual já entrega com o volume; a outra, sem", fis[0] > 5 * vir[0], (vir, fis)); confere("mesmo assim, a linha é a mesma nas duas", abs(vir[1]["max"] - fis[1]["max"]) <= 6 and vir[1]["max"] > 60, (vir, fis))
    if hda: confere("placa de som da VM: a linha acompanha e respeita o botão", T[hda[0], 40][1]["max"] > 60 and T[hda[0], 40][1]["max"] <= T[hda[0], 40][1]["cheio"] - 9.5 and T[hda[0], 40][1]["colada"] < .25, T[hda[0], 40])
    vm("pactl set-sink-mute fisica 1; pactl set-default-sink fisica", mostra=False); toca_("Musica da serra", "sequencia", 1.0, saida="fisica"); time.sleep(1); abrir4(VO); toca4(DIS, 1); L, n = ouvir(4, "(b) => b.volumeObject && b.volumeObject.name === 'fisica'"); confere("saída em mudo: sem linha, mesmo com a leitura ainda viva", resumo(L)["max"] == 0, (resumo(L), max(q[1][0] for q in L))); fechar4(); vm("pactl set-sink-mute fisica 0; pactl set-default-sink fone; pactl set-sink-volume fone 40%", mostra=False)
    # a escala até 150%
    abrir4(VO); aumentar4(); fechar4(); W = {}
    for v in (40, 100, 150):
        toca_("Musica da serra", "sequencia", v / 100, saida="fone"); time.sleep(1.2); abrir4(VO); toca4(APL, 1.2); longe4(); L, n = ouvir(9); r = resumo(L); W[v] = (L[0][1][2], r); log("ESCALA 150", v, W[v]); P4(f"sa-150-{v}"); fechar4()
    confere("escala até 150%: 100% fica a dois terços, e a linha para no botão", abs(W[100][0] - 66.7) < 1 and W[100][1]["max"] <= W[100][1]["cheio"] - 9.5, W); confere("em repouso, a linha some nas três", all(x[1]["min"] == 0 for x in W.values()), W); abrir4(VO); aumentar4(); fechar4(); para_()
    confere("o limite voltou ao que era", vm("kreadconfig6 --file plasmaparc --group General --key RaiseMaximumVolume --default false", mostra=False)[1].strip() == "false")

# ---- dicas
def dicas_j(): return consulta('for (const w of workspace.windowList()) if (w.tooltip) SAI([Math.round(w.frameGeometry.x), Math.round(w.frameGeometry.y), Math.round(w.frameGeometry.width), Math.round(w.frameGeometry.height)].join(" "));')
def icone(i): return S5(f'const i = S.busca(S.bandeja.visibleLayout, (x) => ("itemId" in x) && x.itemId === "{i}"); return i && S.vista(i) ? S.ret(i) : null')
def seta(): return S5('const i = S.bandeja.visibleLayout.parent.children; for (const c of i) if (c !== S.bandeja.visibleLayout && ("containsMouse" in c)) return S.ret(c); return null')
def ativo(): return S5('const a = S.bandeja.systemTrayState.activeApplet; return [S.popup().visible, a ? a.plasmoid.pluginName : ""]')
def estados(): return S5('return S.todos(S.bandeja, (x) => ("hideImmediately" in x) && ("active" in x) && S.vista(x)).map((x) => [x.itemId || "seta", x.active, String(x.Accessible.name)])')
def ate_(p, alvo, n=8, t=0.18):
    for k in range(1, n + 1): mover(p[0] + (alvo[0] - p[0]) * k / n, p[1] + (alvo[1] - p[1]) * k / n); time.sleep(t / n)
    return alvo
def fechar_esc(): teclas("esc"); time.sleep(0.5)
def tudo_fechado(): fechar4(); mover(1200, 900); time.sleep(0.9)
def dicas_():
    S5('const c = S.bandeja.plasmoid.configuration; if (c.shownItems.indexOf("org.kde.plasma.notifications") < 0) c.shownItems = c.shownItems.concat(["org.kde.plasma.notifications"]); return c.shownItems'); time.sleep(1); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar()
    E0 = estados(); R = {i: icone(i) for i in (VO, NM, NO, BT)}; R["seta"] = seta(); C = {k: centro(v) for k, v in R.items() if v}; log("ícones:", R, E0); mover(1200, 900); foto("di-topo", 0.5); recortar("di-topo", (2000, 0, 2560, 44)); confere("o sino está à vista no topo", R[NO] is not None and R[NO][1] < 40 and R[NO][0] > 2000, R[NO]); D = {}
    def grade(): return S5('return S.popup().visible && !S.bandeja.systemTrayState.activeApplet')
    for m in ("voltar", "ativar"):
        log(modo("dicas", m)); erros, vistas, passos = [], 0, 0
        for ritmo_ in (0.12, 1.3):
            for volta in range(2):
                tudo_fechado(); p = (2300, 500)
                for q in (VO, NM, NO, "seta", "seta", VO):
                    antes = ativo(); p = ate_(p, C[q]); time.sleep(ritmo_); d = dicas_j() if ritmo_ > 1 else []; aperta(); time.sleep(0.6); a = ativo(); g = grade(); passos += 1
                    if antes[0] and d: vistas += 1
                    ok = (a[0] and a[1] == q) if q != "seta" else ((not a[0]) if antes[0] else g)
                    if not ok: erros.append((ritmo_, q, antes, a, g))
        D[m] = (erros, vistas, passos); log("TROCAS", m, D[m])
        # uma dica já aberta, outra pendente
        tudo_fechado(); ate_((2300, 500), C[NM]); time.sleep(1.2); d0 = dicas_j(); S5('S.achar("%s").expanded = true; return 1' % VO); time.sleep(0.35); d1 = dicas_j(); a = ativo(); P4(f"di-{m}-dica-ja-aberta", 0.1); D[m, "aberta"] = (len(d0), len(d1), a)
        tudo_fechado(); ate_((2300, 500), C[NM]); time.sleep(0.25); S5('S.achar("%s").expanded = true; return 1' % VO); time.sleep(1.1); d2 = dicas_j(); D[m, "pendente"] = (len(d2), ativo())
        # o caminho do ícone até a aba que a dica encobria
        tudo_fechado(); clicar(*C[VO]); time.sleep(0.8); ate_(C[VO], C[NM]); time.sleep(1.3); P4(f"di-{m}-sobre-redes", 0.1); aba = onde4(APL); ate_(C[NM], (aba[0], aba[1]), 6, 0.12); aperta(); time.sleep(0.7); D[m, "aba"] = S5('return S.busca(S.painel(), (x) => S.vista(x) && x instanceof T.TabBar).currentIndex')
        # fixado
        fx = S5('return S.todos(S.popup().mainItem, (x) => S.vista(x) && x instanceof T.ToolButton).map((x) => [String(x.text), S.ret(x)])'); pino = centro([x for x in fx if "ixar" in x[0] or "anter" in x[0]][-1][1]); clicar(*pino); time.sleep(0.5); clicar(900, 700); time.sleep(0.6); ate_((2300, 500), C[NO]); time.sleep(1.3); D[m, "fixado"] = (S5("return S.popup().visible"), len(dicas_j()))
        mover(1280, 1410); time.sleep(0.2); mover(*DOCK_()); time.sleep(1.4); D[m, "dock com painel fixado"] = len(dicas_j()); P4(f"di-{m}-dock", 0.1, (800, 1000, 1760, 1440)); mover(1200, 900); time.sleep(0.8); clicar(*pino); time.sleep(0.4)
        # dicas de dentro: o alfinete e um item da grade
        ate_((2300, 500), pino); time.sleep(1.3); P4(f"di-{m}-dentro", 0.1); tudo_fechado()
        # fechar com Esc: nenhuma dica atrasada; e voltam no próximo repouso
        clicar(*C[VO]); time.sleep(0.8); ate_(C[VO], C[NM]); time.sleep(0.15); fechar_esc(); t = [len(dicas_j()) for _ in range(4)]; a = ativo(); mover(1200, 900); time.sleep(0.8); ate_((2300, 500), C[NM]); time.sleep(1.3); D[m, "Esc"] = (a[0], t, len(dicas_j())); mover(1200, 900); time.sleep(0.7)
        # teclado: a faixa pelo atalho dos painéis
        teclas("meta_l+alt+p"); time.sleep(0.6); teclas("tab", "tab", "ret"); time.sleep(0.8); D[m, "teclado"] = ativo(); teclas("esc"); time.sleep(0.4); clicar(1200, 900); tudo_fechado()
        E = estados(); D[m, "estados"] = E == E0; log({str(k): v for k, v in D.items() if m in str(k)})
    confere("trocas com o sino à vista: todo primeiro clique acerta, nas duas velocidades", not D["ativar"][0] and D["ativar"][2] == 24, D["ativar"]); confere("com um painel aberto, nenhuma dica dos ícones; antes, havia", D["ativar"][1] == 0 and D["voltar"][1] > 0, (D["voltar"][1], D["ativar"][1]))
    confere("dica já aberta: some ao abrir o painel", D["ativar", "aberta"][0] == 1 and D["ativar", "aberta"][1] == 0 and D["ativar", "aberta"][2] == [True, VO], D["ativar", "aberta"]); confere("dica pendente: não aparece", D["ativar", "pendente"] == (0, [True, VO]), (D["voltar", "pendente"], D["ativar", "pendente"]))
    confere("a aba antes encoberta responde ao primeiro clique", D["ativar", "aba"] == 1, (D["voltar", "aba"], D["ativar", "aba"])); confere("fixado: também sem dica", D["ativar", "fixado"] == (True, 0), (D["voltar", "fixado"], D["ativar", "fixado"])); confere("a miniatura da Dock abre com o painel fixado", D["ativar", "dock com painel fixado"] >= 1 and D["voltar", "dock com painel fixado"] >= 1, D)
    confere("Esc fecha, nenhuma dica atrasada, e elas voltam no próximo repouso", D["ativar", "Esc"][0] is False and sum(D["ativar", "Esc"][1]) == 0 and D["ativar", "Esc"][2] == 1, (D["voltar", "Esc"], D["ativar", "Esc"])); confere("teclado: o mesmo nos dois modos", D["ativar", "teclado"] == D["voltar", "teclado"], (D["voltar", "teclado"], D["ativar", "teclado"])); confere("fechado: cada ícone volta ao estado e ao nome acessível de antes", D["ativar", "estados"], (E0, estados()))
    # outra bandeja, noutro painel, com a nossa aberta e fixada
    PL_('var q = new Panel; q.location = "left"; q.height = 44; q.addWidget("org.kde.plasma.systemtray");'); time.sleep(8); clicar(*C[VO]); time.sleep(0.8); clicar(*pino); time.sleep(0.4); g = [x for x in consulta('for (const w of workspace.windowList()) if (w.dock) SAI([Math.round(w.frameGeometry.x), Math.round(w.frameGeometry.y), Math.round(w.frameGeometry.width), Math.round(w.frameGeometry.height)].join(" "));')]; log("painéis:", g); e = [[int(v) for v in x.split()] for x in g]; e = [x for x in e if x[0] < 60 and x[2] < 120]; n = 0
    if e:
        x, y, w, h = e[0]
        for k in range(1, 12):
            mover(x + w / 2, y + h * k / 12); time.sleep(1.0); j = dicas_j(); n += len(j) > 0
            if j: P4("di-outra-bandeja", 0.1, (0, 0, 700, 1440)); break
    confere("outra bandeja: as dicas dela continuam", S5("return S.popup().visible") is True and n > 0, (e, n)); clicar(*pino); tudo_fechado(); PL_('panels().forEach(function (p) { if (p.location === "left") p.remove(); });'); time.sleep(3)
def DOCK_():
    """um aplicativo aberto na Dock, para a miniatura"""
    if "alvo" not in DOCK_.__dict__:
        abrir("konsole"); time.sleep(5); r = consulta('for (const w of workspace.windowList()) if (w.dock && w.frameGeometry.y > 700) SAI([w.frameGeometry.x, w.frameGeometry.y, w.frameGeometry.width, w.frameGeometry.height].join(" "));'); x, y, w, h = [float(v) for v in r[-1].split()]; DOCK_.alvo = (x + w - 44, y + h / 2); log("Dock:", r)
    return DOCK_.alvo

# ---- atualização e volta
def integra_():
    S5('const c = S.bandeja.plasmoid.configuration; if (c.shownItems.indexOf("org.kde.plasma.notifications") < 0) c.shownItems = c.shownItems.concat(["org.kde.plasma.notifications"]); return c.shownItems'); time.sleep(1); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar(); OUT = ("notifications", "clipboard")
    def cena(rot):
        longe4(); foto(f"env-{rot}-tela", 0.6); abrir_painel(); time.sleep(1); longe4(); foto(f"env-{rot}-central", 0.8); recortar(f"env-{rot}-central", PAINEL); fechar_painel(); time.sleep(0.6)
        for i in OUT: abrir4("org.kde.plasma." + i); longe4(); P4(f"env-{rot}-{i}", 0.6); fechar4()
        S5('S.bandeja.systemTrayState.setActiveApplet(null); S.bandeja.systemTrayState.expanded = true; return 1'); time.sleep(1.2); longe4(); P4(f"env-{rot}-grade"); fechar4(); return todos4(f"env-{rot}")
    prefs = lambda: vm(PREFS + "; [ -f serraos-pure-glassrc ] && { echo '## pg'; cat serraos-pure-glassrc; }", mostra=False)[1].splitlines(); dif = lambda p, q: sorted((set(p) - set(q)) | set("+" + x for x in set(q) - set(p)))
    cena("antes"); a = prefs(); r = candidata4(); confere("0.7.14-1 → 0.7.15-1", "serraos-pure-glass 0.7.15-1" in r, r); log(vm("pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", mostra=False)[1]); sessao4(); vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); d = cena("depois"); confere("sessão nova: os quatro vestidos", all(v[4] > 3 for v in d.values()), d); confere("a atualização não mexe nas preferências", dif(a, prefs()) == [], dif(a, prefs())); log(ui("serraos-pure-glass estado", 60)[1])
    P_ = (2060, 0, 2560, 1100)
    for q in ("central", "grade") + OUT + ("volume", "bluetooth", "redes", "brilho"): k, x = igual(f"env-antes-{q}", f"env-depois-{q}", P_, 14); confere(f"com a candidata, sem som: {q} igual à 0.7.14-1", k < 150, x)
    k, x = igual("env-antes-tela", "env-depois-tela", (120, 0, 2560, 1440), 14); confere("área de trabalho igual (fora o clima)", k < 150, x)
    for q in ("linha", "dicas"): confere(f"{q} voltar e ativar", "volt" in modo(q, "voltar") and "volt" not in modo(q, "ativar"))
    confere("ligar e desligar não deixa rastro", dif(a, prefs()) == [], dif(a, prefs()))
    r = vm(f"sudo pacman -U --noconfirm {WEB}/serraos-pure-glass-0.7.14-1-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass; ls /usr/share/plasma/plasmoids/org.serraos.bandeja/contents/ui/Dicas.qml 2>&1; pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", 120)[1]; confere("de volta à 0.7.14-1 pelo pacman", "serraos-pure-glass 0.7.14-1" in r and "0 altered" in r.replace("0 arquivos alterados", "0 altered").replace("0 arquivo alterado", "0 altered"), r); sessao4(); vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); cena("volta"); confere("depois da volta: preferências iguais, com o sino à vista", dif(a, prefs()) == [], dif(a, prefs()))
    I = {n: igual(f"env-antes-{n}", f"env-volta-{n}", P_, 14) for n in ("central", "grade", "volume", "bluetooth", "redes", "brilho") + OUT}; confere("depois da volta: tudo igual ao de antes", all(v[0] < 150 for v in I.values()), I)
def diario_(): e = erros4c(); confere("nenhum erro dos controles no diário", e == "", e); x = vm("journalctl --user -b --no-pager -o cat | grep -a -E 'Dicas.qml|serraos-bandeja: (as dicas|sem)' | tail -n 5", mostra=False)[1]; confere("nem das dicas", x == "", x); quedas("no fim")
cenario4(QUAIS != ["integra"])
for n, f in (("som", som_), ("recomeco", recomeco_), ("saidas", saidas_), ("dicas", dicas_), ("integra", integra_)):
    if n in QUAIS: parte(n, f)
if "integra" not in QUAIS: parte("diario", diario_)
fim()
