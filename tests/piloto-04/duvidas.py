#!/usr/bin/env python3
"""Piloto 04, rodada 3: as duas ressalvas de Fernando no PC. 1) a linha do som some com o volume em 40%; 2) às vezes o clique cai na dica da bandeja."""
import os
AQ_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ_, "base4.py")).read(), os.path.join(AQ_, "base4.py"), "exec"))
F4 = open(os.path.join(AQ_, "prova.py")).read(); exec(compile(F4[F4.index("def fluxos4()"):F4.index("def volume_():")], "prova.py", "exec"))
FM = open(os.path.join(AQ_, "..", "min-01", "prova.py")).read()
SEQ = globals().get("SEQ") or [0]
if "script_kwin" not in globals(): i_ = FM.index("def script_kwin("); exec(FM[i_:FM.index("\ndef ", i_ + 5)], globals())
exec(FM[FM.index("def consulta("):FM.index("def dica()")], globals())
cenario4(True)
NO = "org.kde.plasma.notifications"
def linhas_(): return S5('''return S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Slider && ("volumeObject" in x)).map((b) => { const t = S.todos(b, (x) => x.objectName === "serraos-traje")[0]
  const c = t ? S.todos(t, (x) => x.height === 2)[0] : b.background.children.filter((x) => x.prefix === "groove-highlight" || String(x.prefix) === "groove-highlight")[1]
  return [Math.round(b.position * 100), +b.volume.toFixed(4), Math.round(b.availableWidth), c && c.visible ? +c.width.toFixed(1) : 0] })''')
def linha_():
    """o mesmo som em volumes diferentes, com o desenho do SerraOS e com o nativo: posição da barra, nível lido, largura e tamanho da linha"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null; python3 - <<'P'\nimport wave,struct,math\nfor n,a in (('fraco',2600),('musica',18000)):\n w=wave.open('/home/teste/%s.wav'%n,'wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes(b''.join(struct.pack('<h',int(a*(1 if (i//50)%2 else -1))) for i in range(44100*200))); w.close()\nP", mostra=False)
    for modo in ("ativar", "voltar"):
        prova4(modo)
        for som_ in ("fraco", "musica"):
            for v in (26000, 40000, 65536):
                vm(f"systemd-run --user --collect -q --unit=tom bash -c \"PULSE_PROP='application.name=\\\"Teste A\\\" state.restore-props=false' paplay --client-name='Teste A' --volume={v} ~/{som_}.wav\"", mostra=False); time.sleep(1.5)
                abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); longe4(); log("LINHA", modo, som_, round(v / 655.36), "%", linhas_()); P4(f"li-{modo}-{som_}-{v}")
                toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 1.0); log("LINHA aparelhos", modo, som_, round(v / 655.36), "%", linhas_()); fechar4(); vm("systemctl --user stop tom", mostra=False)
    prova4("ativar")
def dicas_j(): return consulta('for (const w of workspace.windowList()) if (w.resourceClass.indexOf("plasmashell") >= 0 && !w.desktopWindow && (w.tooltip || w.frameGeometry.height < 1300)) SAI([w.tooltip ? "DICA" : w.dock ? "dock" : "janela", Math.round(w.frameGeometry.x), Math.round(w.frameGeometry.y), Math.round(w.frameGeometry.width), Math.round(w.frameGeometry.height), w.hidden ? "oculta" : "", w.opacity].join(" "));')
def icone(i): return S5(f'const a = S.achar("{i}"); return a ? S.ret(a.parent) : null')
def ativo(): return S5('const a = S.bandeja.systemTrayState.activeApplet; return [S.bandeja.systemTrayState.expanded, a ? a.plasmoid.pluginName : ""]')
def devagar(p0, p1, n=12, t=0.25):
    for k in range(1, n + 1): mover(p0[0] + (p1[0] - p0[0]) * k / n, p0[1] + (p1[1] - p0[1]) * k / n); time.sleep(t / n)
def aperta():
    for d in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}}); time.sleep(0.07)
def dica_():
    for modo in ("serraos", "controles-voltar", "bandeja-voltar"):
        if modo == "controles-voltar": prova4("voltar")
        if modo == "bandeja-voltar": log(ui("serraos-pure-glass bandeja voltar", 120)[1]); time.sleep(16); assentar()
        R = {i: icone(i) for i in (BR, NM, VO, NO)}; log("DICAS", modo, "ícones:", R)
        ruins = 0
        for onde in ("meio", "baixo", "beira"):
            for espera_ in (0.1, 0.5, 1.0, 1.6):
                fechar4(); mover(1200, 1000); time.sleep(0.6); lin = []; ant = (2300, 400)
                for k, i in enumerate((NM, VO, NO, NM, NO, VO)):
                    if not R[i]: continue
                    x, y, w, h = R[i]; alvo = (x + w / 2, y + {"meio": h / 2, "baixo": h - 3, "beira": h + 3}[onde]); devagar(ant, alvo); time.sleep(espera_)
                    j = [d for d in dicas_j() if d.startswith("DICA")]
                    if k == 1 and espera_ == 1.6: P4(f"di-{modo}-{onde}", 0.1)
                    aperta(); time.sleep(0.6); a = ativo(); ok = bool(a) and a[0] is True and a[1] == i; ruins += not ok; lin.append((NOMES4.get(i, "notificações"), "ok" if ok else ("NÃO", a), j)); ant = (2300, 400) if k % 2 else alvo
                log("DICAS", modo, onde, espera_, "erros:", sum(l[1] != "ok" for l in lin), lin)
        # o ponteiro que sai do ícone para a dica e clica nela
        fechar4(); mover(1200, 1000); time.sleep(0.6); x, y, w, h = R[VO]; clicar(x + w / 2, y + h / 2); time.sleep(0.8); x, y, w, h = R[NM]; devagar((x + 60, y + h / 2), (x + w / 2, y + h / 2)); time.sleep(1.4); j = [d for d in dicas_j() if d.startswith("DICA")]; log("DICAS", modo, "dica com o Volume aberto:", j, "todas:", dicas_j()); P4(f"di-{modo}-aberta", 0.1)
        if j:
            g = [int(v) for v in j[-1].split()[1:5]]; devagar((x + w / 2, y + h / 2), (g[0] + g[2] / 2, g[1] + 6), 5, 0.08); aperta(); time.sleep(0.5); log("DICAS", modo, "clique na dica:", ativo(), dicas_j()); clicar(x + w / 2, y + h / 2); time.sleep(0.6); log("DICAS", modo, "e o clique seguinte no ícone:", ativo())
        log("DICAS", modo, "total de erros:", ruins)
for n, f in (("linha", linha_), ("dica", dica_)): parte(n, f)
fim()
