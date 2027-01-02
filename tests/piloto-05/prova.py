#!/usr/bin/env python3
"""Piloto 05, rodada 1: a Área de transferência e a grade Notificações e status com o acabamento da 0.7.15-1, e a linha do som na pausa. Só na VM, com conteúdo inventado.
PARTES: cena (uma cena de cada painel), pausa (Elisa, de verdade), transf e grade (o que cada um faz, do Plasma e do SerraOS), leitura (o pior fundo), repouso, integra (atualizar e voltar)."""
import os, wave, struct, math, random
AQ_ = os.path.dirname(os.path.abspath(__file__)); D4 = os.path.join(AQ_, "..", "piloto-04"); exec(compile(open(os.path.join(D4, "base4.py")).read(), os.path.join(D4, "base4.py"), "exec"))
F4 = open(os.path.join(D4, "prova.py")).read(); exec(compile(F4[F4.index("def fluxos4()"):F4.index("def volume_():")], "prova.py", "exec")); exec(compile(F4[F4.index("def todos4("):F4.index("def abas4(")], "prova.py", "exec")); exec(compile(F4[F4.index("def contraste4("):F4.index("def cena4(")], "prova.py", "exec")); _pp = F4.index("PREFS = "); exec(F4[_pp:F4.index("\n", _pp)], globals())
A4 = open(os.path.join(D4, "ajustes.py")).read(); FM = open(os.path.join(AQ_, "..", "min-01", "prova.py")).read(); exec(FM[FM.index("def consulta("):FM.index("def dica()")], globals()); exec(compile(A4[A4.index("NO = "):A4.index("def som_():")], "ajustes.py", "exec")); exec(compile(A4[A4.index("def dicas_j()"):A4.index("def fechar_esc()")], "ajustes.py", "exec"))
def abre_at(e=1.4):
    for k in range(4):
        abrir4(AT, e); n = len(linhas())
        if n: return n
        log("a área de transferência não abriu; estado:", ativo(), S5(f'const a = S.achar("{AT}"); return a ? [a.plasmoid.status, a.expanded, a.fullRepresentationItem !== null] : null')); fechar4(); time.sleep(1.5)
SEQ = globals().get("SEQ") or [0]; QUAIS = (os.environ.get("PARTES") or "cena pausa").split(); AT = "org.kde.plasma.clipboard"
LONGO = "Roteiro de teste para uma caminhada pela Mantiqueira: sair cedo da pousada, seguir pela trilha das araucarias ate o mirante, parar para o cafe e voltar pela estrada velha antes do fim da tarde, com agua e agasalho."
def copia(t): vm(f"export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper setClipboardContents s {shlex.quote(t)}", mostra=False); time.sleep(0.5)
def historico():
    """cinco itens inventados: texto curto, texto longo, endereço, imagem e um arquivo descartável"""
    vm("sudo pacman -S --noconfirm --needed wl-clipboard 2>&1 | tail -n 1; kwriteconfig6 --file klipperrc --group General --key SaveImages --type bool true; mkdir -p ~/teste; printf 'arquivo descartavel' > ~/teste/arquivo-descartavel.txt; qdbus6 org.kde.klipper /klipper 2>/dev/null | head -5; cat ~/.config/klipperrc")
    Image.linear_gradient("L").resize((480, 270)).convert("RGB").save("papeis/imagem-teste.png"); im = Image.open("papeis/imagem-teste.png"); px = im.load()
    for x in range(480):
        for y in range(270): px[x, y] = (40 + x // 4, 90 + y // 3, 150 - x // 6) if (x // 60 + y // 54) % 2 else (225, 170 - y // 4, 90)
    im.save("papeis/imagem-teste.png"); vm(f"curl -fsS {WEB}/imagem-teste.png -o ~/teste/imagem.png")
def encher():
    limpar(); copia("Lista de compras de teste"); oferta("--type text/uri-list", "printf 'file:///home/teste/teste/arquivo-descartavel.txt'"); oferta("--type image/png", "cat /home/teste/teste/imagem.png")
    copia("https://exemplo.invalid/serra"); copia(LONGO); copia("Bilhete de teste"); r = itens(); log("histórico:", r); return r
def oferta(tipo, de): ui(f"systemctl --user stop oferta 2>/dev/null; systemd-run --user --collect -q --unit=oferta bash -c \"{de} | wl-copy -f {tipo}\"", mostra=False); time.sleep(1.2)
def limpar(): vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper clearClipboardHistory", mostra=False); time.sleep(0.6)
def itens(): return vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user --json=short call org.kde.klipper /klipper org.kde.klipper.klipper getClipboardHistoryMenu", mostra=False)[1].strip()
def copiado(): return vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user --json=short call org.kde.klipper /klipper org.kde.klipper.klipper getClipboardContents", mostra=False)[1].strip()
LI = 'S.todos(S.painel(), (x) => ("gradientThreshold" in x) && S.vista(x)).sort((a, b) => a.y - b.y)'
def linhas(): return S5(f'return {LI}.map((x) => [x.type, String(x.model.display).slice(0, 30), S.ret(x), x.ListView.isCurrentItem, x.hovered])')
def no_item(k, fx=.35): r = linhas()[k][2]; return round(r[0] + r[2] * fx), round(r[1] + r[3] / 2)
def paira(k, fx=.35): p = no_item(k, fx); ate_((p[0] - 60, p[1] + 3), p, 5, 0.25); time.sleep(0.5); return p
def acao(k, icone_): paira(k); r = S5(f'const d = {LI}[{k}]; const b = S.todos(d, (x) => x instanceof T.ToolButton && String(x.icon.name).indexOf("{icone_}") >= 0 && S.vista(x))[0]; return b ? S.ret(b) : null'); (clicar(*centro(r)) if r else log("sem a ação", icone_)); time.sleep(0.8); return r
def grade_(): S5('S.bandeja.systemTrayState.setActiveApplet(null); S.bandeja.systemTrayState.expanded = true; return 1'); time.sleep(1.2)
CE = 'S.todos(S.bandeja.hiddenLayout, (x) => ("iconContainer" in x) && S.vista(x)).sort((a, b) => a.index - b.index)'
def celulas(): return S5(f'return {CE}.map((x) => {{ const l = S.todos(x, (y) => ("elide" in y) && ("truncated" in y) && y.text === x.text)[0]; return [x.text, S.ret(x), S.ret(x.iconContainer), l ? [l.truncated, l.lineCount] : null, x.mainText, x.subText, x.active] }})')
def bandeja_de_teste(): vm(f"for f in sni_falso.py; do curl -fsS {WEB}/$f -o ~/$f; done; systemctl --user stop sni-longo sni-muda 2>/dev/null; systemd-run --user --collect -q --unit=sni-longo python3 ~/sni_falso.py longo 'Sincronizador de anotacoes e fotografias de teste da caminhada na Serra da Mantiqueira' 'Tudo em dia' 'Ultima conferencia ha dois minutos' folder-sync; systemd-run --user --collect -q --unit=sni-muda python3 ~/sni_falso.py muda 'Gravador de teste' '' '' media-record; sleep 2; systemctl --user is-active sni-longo sni-muda; journalctl --user -u sni-longo -b --no-pager -o cat | tail -n 5")
def muda_vis(e): vm(f"export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user call org.serraos.Teste.muda /StatusNotifierItem org.serraos.Teste Estado s {e}; echo rc $?; busctl --user get-property org.serraos.Teste.muda /StatusNotifierItem org.kde.StatusNotifierItem Status"); time.sleep(1.2)
def sino(): S5('const c = S.bandeja.plasmoid.configuration; if (c.shownItems.indexOf("org.kde.plasma.notifications") < 0) c.shownItems = c.shownItems.concat(["org.kde.plasma.notifications"]); return c.shownItems'); time.sleep(1); ui(PLASMA, mostra=False); time.sleep(18); assentar()
def cenas_transf(rot):
    encher(); mover(1200, 1000); abre_at(); P4(f"{rot}-at-aberta"); log(rot, "linhas", linhas()); paira(1); P4(f"{rot}-at-ponteiro"); paira(3); P4(f"{rot}-at-ponteiro-imagem"); longe4(); P4(f"{rot}-at-depois-do-ponteiro"); fechar4()
    abre_at(); teclas("down", "down"); time.sleep(0.5); P4(f"{rot}-at-teclado"); teclas("right"); time.sleep(0.4); P4(f"{rot}-at-teclado-acao"); fechar4()
    abre_at(); digitar("teste"); time.sleep(0.8); P4(f"{rot}-at-busca"); digitar("zzz"); time.sleep(0.8); P4(f"{rot}-at-sem-resultado"); fechar4()
def cena_():
    """uma cena de cada painel, na mesma sessão, antes de qualquer bateria"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); historico(); sino(); bandeja_de_teste(); tema("escuro")
    for m in ("voltar", "ativar"):
        log(modo("listas", m)); rot = "nat" if m == "voltar" else "ser"; cenas_transf(rot); abre_at(); acao(1, "document-edit"); longe4(); P4(f"{rot}-at-editar"); teclas("esc"); time.sleep(0.5); fechar4()
        grade_(); longe4(); P4(f"{rot}-gr-aberta"); c = celulas(); log(rot, "células", c); k = [i for i, x in enumerate(c) if "Sincronizador" in x[0]]; ate_((2300, 420), centro(c[2][1])); time.sleep(0.4); P4(f"{rot}-gr-ponteiro", 0.1)
        if k: ate_((1500, 600), centro(c[k[0]][1])); time.sleep(1.5); P4(f"{rot}-gr-dica")
        longe4(); time.sleep(0.6); fechar4(); grade_(); teclas("down"); time.sleep(0.4); P4(f"{rot}-gr-teclado"); fechar4()
    abre_at(); acao(1, "starred"); longe4(); P4("ser-at-estrela"); acao(1, "view-barcode-qr"); longe4(); P4("ser-at-qr"); teclas("esc"); time.sleep(0.5); fechar4()
    tema("claro"); abre_at(); paira(1); P4("ser-claro-at"); fechar4(); abre_at(); teclas("down", "down"); time.sleep(0.4); P4("ser-claro-at-teclado"); fechar4(); grade_(); ate_((2300, 420), centro(celulas()[2][1])); time.sleep(0.4); P4("ser-claro-gr", 0.1); longe4(); fechar4(); tema("escuro")
    texto_150(True)
    for m in ("voltar", "ativar"):
        modo("listas", m); rot = "nat" if m == "voltar" else "ser"; abre_at(); paira(1); P4(f"{rot}-150-at"); fechar4(); grade_(); longe4(); P4(f"{rot}-150-gr"); c = celulas(); log(rot, "150 células", c); fechar4()
    confere("a 150%, os nomes das entradas reais cabem inteiros", not [x[0] for x in c if x[3] and x[3][0] and "Sincronizador" not in x[0]], [x[:4] for x in c]); texto_150(False)

# ---- o que cada um faz, com o desenho do Plasma e com o do SerraOS
def fila(): return json.loads(itens())["data"][0]
def janela_(): return S5("const w = S.popup(); return [w.visible, w.x, w.y, w.width, w.height]")
def vazio_(): return S5('const a = S.busca(S.painel(), (x) => ("helpfulAction" in x) && ("explanation" in x) && S.vista(x)); return a ? a.text : null')
def transf_():
    """busca, teclado, clique, ações, estrela, edição, segredo e limpeza: o mesmo resultado nos dois desenhos"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); historico(); sino(); R = {}
    for m in ("voltar", "ativar"):
        modo("listas", m); r = R[m] = {}; t0 = len(diario4("passada")); encher(); r["histórico"] = fila(); abre_at(); L0 = linhas(); r["linhas"] = [x[:2] for x in L0]; r["trajes"] = S5('return S.todos(S.painel(), (x) => x.objectName === "serraos-traje").length')
        digitar("compras"); time.sleep(0.7); r["busca"] = [x[1] for x in linhas()]; teclas("ret"); time.sleep(0.8); r["Enter da busca copia"] = (copiado(), S5("return S.popup().visible")); encher()
        abre_at(); r["a busca foi limpa ao fechar"] = len(linhas()); digitar("naoexiste"); time.sleep(0.7); r["sem resultado"] = vazio_(); teclas("esc"); time.sleep(0.5); r["Esc limpa a busca"] = (len(linhas()), S5("return S.popup().visible")); teclas("esc"); time.sleep(0.5); r["Esc fecha"] = S5("return S.popup().visible")
        abre_at(); teclas("down", "down", "down"); time.sleep(0.3); r["teclado: item"] = [i for i, x in enumerate(linhas()) if x[3]]; teclas("ret"); time.sleep(0.8); r["teclado: Enter copia"] = copiado(); encher()
        abre_at(); p = paira(1); clicar(*p); time.sleep(0.8); r["clique copia"] = (copiado(), S5("return S.popup().visible")); encher()
        abre_at(); p = paira(1, .2); q = no_item(2, .2); clicar(*q); time.sleep(0.8); r["clique no símbolo copia"] = copiado(); encher()
        abre_at(); teclas("down", "down", "delete"); time.sleep(0.6); r["Delete remove um só"] = fila(); acao(0, "edit-delete"); r["ação remove um só"] = fila(); fechar4(); encher()
        abre_at(); r["ações do texto"] = S5(f'return 1') and (paira(1) and S5(f'return S.todos({LI}[1], (x) => x instanceof T.ToolButton && S.vista(x)).map((x) => [x.text, x.icon.name])')); paira(3); r["ações da imagem"] = S5(f'return S.todos({LI}[3], (x) => x instanceof T.ToolButton && S.vista(x)).map((x) => [x.text, x.icon.name])')
        acao(1, "non-starred"); longe4(); P4(f"tr-{m}-abas"); r["estrela: abas"] = S5('return S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.TabButton).map((x) => x.text)'); teclas("alt+2"); time.sleep(0.6); longe4(); P4(f"tr-{m}-so-estrela"); r["só com estrela"] = [x[1] for x in linhas()]; teclas("alt+1"); time.sleep(0.5); acao(1, "starred"); r["sem estrela"] = S5('return S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.TabButton).length'); fechar4(); encher()
        abre_at(); acao(1, "document-edit"); j = janela_(); b = S5('return S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Button && !(x instanceof T.ToolButton) && ["Salvar", "Cancelar"].indexOf(String(x.text).replace("&", "")) >= 0).map((x) => [x.text, S.ret(x)])'); longe4(); P4(f"tr-{m}-editar"); r["editar: botões dentro do painel"] = bool(b) and all(x[1][1] + x[1][3] <= j[2] + j[4] for x in b); log("EDITAR", m, j, b); digitar(" novo"); teclas("ret"); time.sleep(0.8); r["editar: Enter guarda"] = (copiado(), fila()[:2]); fechar4(); encher()
        abre_at(); acao(1, "view-barcode-qr"); longe4(); P4(f"tr-{m}-qr"); r["QR"] = S5('return S.todos(S.painel(), (x) => S.vista(x) && String(x).indexOf("Barcode") >= 0).length > 0'); teclas("esc"); time.sleep(0.6); r["QR volta"] = len(linhas()); fechar4()
        oferta("--sensitive", "printf segredo-de-teste"); abre_at(); longe4(); P4(f"tr-{m}-segredo"); r["segredo: aviso e nada no histórico"] = (S5('const a = S.busca(S.painel(), (x) => ("showCloseButton" in x) && S.vista(x)); return a ? a.text : null'), any("segredo" in x for x in fila())); r["segredo: marca do copiado"] = S5(f'return S.todos(S.painel(), (x) => x.objectName === "serraos-traje" && x.copiado === true).length'); fechar4(); ui("systemctl --user stop oferta", mostra=False); encher()
        abre_at(); fx = S5('return S.todos(S.popup().mainItem, (x) => S.vista(x) && x instanceof T.ToolButton).map((x) => [String(x.text), S.ret(x)])'); pino = centro([x for x in fx if "ixar" in x[0] or "anter" in x[0]][-1][1]); clicar(*pino); time.sleep(0.4); p = paira(1); clicar(*p); time.sleep(0.7); r["painel fixado: copia e fica aberto"] = (copiado(), S5("return S.popup().visible"), [x[1] for x in linhas()][:1]); limpar(); time.sleep(1); longe4(); P4(f"tr-{m}-vazio-fixado"); r["limpar com o painel fixado"] = (S5("return S.popup().visible"), vazio_(), fila()); (clicar(*pino) if S5("return S.popup().visible") else None); time.sleep(0.4); fechar4()
        encher(); abre_at(); limpar(); time.sleep(1); r["limpar com o painel aberto"] = (S5("return S.popup().visible"), S5(f'const a = S.achar("{AT}"); return a ? a.plasmoid.status : -1')); fechar4(); encher()
        # o que abre pelo atalho é outra janela, fora da bandeja
        mover(1200, 1000); ui("busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper showKlipperPopupMenu", mostra=False); time.sleep(1.5); foto(f"tr-{m}-atalho", 0.3); w = [x for x in consulta('for (const w of workspace.windowList()) if (/plasmashell/.test(String(w.resourceClass)) && !w.dock && !w.desktopWindow) SAI([w.caption, Math.round(w.frameGeometry.x), Math.round(w.frameGeometry.y), Math.round(w.frameGeometry.width), Math.round(w.frameGeometry.height), w.active].join(" | "));')]; r["atalho: janela"] = w; teclas("down", "ret"); time.sleep(0.8); r["atalho: copia"] = copiado(); log("RESULTADOS", m, json.dumps(r, ensure_ascii=False))
    a, b = R["voltar"], R["ativar"]
    for k in a:
        if k not in ("trajes", "segredo: marca do copiado"): confere(f"{k}: igual ao do Plasma", a[k] == b[k], (a[k], b[k]) if a[k] != b[k] else a[k])
    confere("o do Plasma sem nenhum traje; o do SerraOS vestido", a["trajes"] == 0 and b["trajes"] > 8, (a["trajes"], b["trajes"])); confere("texto, imagem e arquivo no histórico", sorted({x[0] for x in b["linhas"]}) == [2, 4, 8], b["linhas"]); confere("com um segredo copiado, nenhum item se diz copiado", b["segredo: marca do copiado"] == 0, b["segredo: marca do copiado"]); confere("editar: os botões cabem no painel", b["editar: botões dentro do painel"] is True)
    g = [int(x) for x in b["atalho: janela"][-1].split(" | ")[1:5]] if b["atalho: janela"] else None; confere("a janela do atalho foi achada, e é nativa nos dois modos", g is not None and igual("tr-voltar-atalho", "tr-ativar-atalho", (g[0], g[1], g[0] + g[2], g[1] + g[3]), 14)[0] < 150, (g, igual("tr-voltar-atalho", "tr-ativar-atalho", (g[0], g[1], g[0] + g[2], g[1] + g[3]), 14) if g else ""))
def grade_t():
    """a grade: ordem, regras, ida e volta, visibilidade e dicas"""
    sino(); bandeja_de_teste(); R = {}
    for m in ("voltar", "ativar"):
        modo("listas", m); r = R[m] = {}; mover(1200, 1000); s = centro(seta()); clicar(*s); time.sleep(1); longe4(); c = celulas(); r["itens, na ordem"] = [x[0] for x in c]; r["sino"] = any("Notifica" in x[0] for x in c); r["foco ao abrir"] = S5("return [S.bandeja.hiddenLayout.activeFocus, S.bandeja.hiddenLayout.currentIndex]"); r["colunas"] = len({x[1][0] for x in c}); r["linha incompleta"] = len(c) % 2
        n = [i for i, x in enumerate(c) if x[0] == "Configurações da tela"][0]; clicar(*centro(c[n][1])); time.sleep(1); r["clique entra"] = ativo(); v = S5('return S.todos(S.popup().mainItem, (x) => S.vista(x) && x instanceof T.ToolButton).map((x) => [String(x.text), S.ret(x)])'); clicar(*centro(v[0][1])); time.sleep(0.9); r["voltar"] = (ativo(), S5("return [S.bandeja.hiddenLayout.activeFocus, S.bandeja.hiddenLayout.currentIndex]")); longe4(); time.sleep(0.4)
        i0 = S5("return S.bandeja.hiddenLayout.currentIndex"); cam = []
        for t in ("right", "down", "down", "left", "up"): teclas(t); time.sleep(0.2); cam.append(S5("return S.bandeja.hiddenLayout.currentIndex"))
        r["setas"] = (i0, cam); P4(f"gr-{m}-teclado"); teclas("ret"); time.sleep(1); r["Enter entra"] = ativo(); fechar4(); clicar(*s); time.sleep(0.9); a = S5("return S.popup().visible"); clicar(*s); time.sleep(0.7); r["a seta abre e fecha"] = (a, S5("return S.popup().visible"))
        muda_vis("Active"); clicar(*s); time.sleep(0.9); c2 = [x[0] for x in celulas()]; longe4(); P4(f"gr-{m}-um-a-menos"); topo_ = S5('return S.todos(S.bandeja.visibleLayout, (x) => ("itemId" in x) && x.itemId === "muda").length'); fechar4(); muda_vis("Passive"); clicar(*s); time.sleep(0.9); r["mudança de visibilidade"] = (c2, topo_ > 0, [x[0] for x in celulas()]); P4(f"gr-{m}-de-volta")
        c = celulas(); k = [i for i, x in enumerate(c) if "Sincronizador" in x[0]][0]; ate_((1500, 600), centro(c[k][1])); time.sleep(1.5); d = dicas_j(); P4(f"gr-{m}-dica", 0.1); R[m, "dica do cortado"] = (len(d), c[k][4], c[k][5]); f = [i for i, x in enumerate(c) if x[0] == "Cofres"][0]; longe4(); time.sleep(0.6); ate_((1500, 600), centro(c[f][1])); time.sleep(1.5); r["dica de um nome inteiro"] = (len(dicas_j()), c[f][4], c[f][5]); r["textos das dicas dos inteiros"] = [(x[0], x[4], x[5], x[6]) for x in c if not (x[3] and x[3][0])]
        longe4(); time.sleep(0.5); at = icone(VO); ate_((1500, 600), centro(at)); time.sleep(1.4); r["dica dos ícones de fora"] = len(dicas_j()); longe4(); time.sleep(0.5); fechar4(); clicar(*centro(c[f][1])); time.sleep(0.3); x = S5("return S.popup().visible"); clicar(1200, 900); r["fechada, nada responde ali"] = x; log("RESULTADOS", m, json.dumps(r, ensure_ascii=False), R[m, "dica do cortado"])
    a, b = R["voltar"], R["ativar"]
    for k in a: confere(f"{k}: igual ao do Plasma", a[k] == b[k], (a[k], b[k]) if a[k] != b[k] else a[k])
    d = R["ativar", "dica do cortado"]; e = R["voltar", "dica do cortado"]; confere("nome cortado: a dica diz o nome inteiro, e a descrição continua", d[0] == 1 and "Serra da Mantiqueira" in d[1] and e[1] in d[2] and e[2] in d[2], (e, d)); confere("com a grade aberta, nenhuma dica dos ícones do topo", b["dica dos ícones de fora"] == 0); confere("o sino não se repete na grade", b["sino"] is False)
    grade_(); longe4(); q = S5("""const l = S.bandeja.hiddenLayout, h = l.highlightItem, t = h ? S.todos(h, (x) => x.objectName === "serraos-traje")[0] : null; return t ? [t.teclado, t.sobre, l.currentIndex] : null"""); teclas("right"); time.sleep(0.4); q2 = S5("""const t = S.todos(S.bandeja.hiddenLayout.highlightItem, (x) => x.objectName === "serraos-traje")[0]; return [t.teclado, t.sobre]"""); confere("o anel do teclado só aparece depois da primeira seta", q is not None and q[0] is False and q2[0] is True, (q, q2)); fechar4()
def simbolos4(nome):
    """os símbolos do tipo e as marcas, contra o fundo em volta"""
    r = S5("""return S.todos(S.painel(), (x) => x.objectName === "serraos-traje" && ("copiado" in x) && S.vista(x)).reduce((l, x) => l.concat(S.todos(x, (y) => y !== x && S.vista(y) && (("sourceSize" in y) || y.width === 3))), []).map(S.ret)""") or []; im = Image.open(PRE4 + nome + "-inteira.png").convert("RGB"); R = []
    for x, y, w, h in r: px = list(im.crop((round(x), round(y), round(x + w), round(y + h))).getdata()); f = im.getpixel((round(x + w + 3), round(y + h / 2))); R.append((round(max(razao(p, f) for p in px), 2), [round(x), round(y)]))
    return R
def leitura_():
    """o pior fundo: escuro sobre branco puro e claro sobre preto, nos níveis Alto e Médio"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); historico(); sino(); bandeja_de_teste(); encher(); T, X = [], []
    for cor, pp in (("escuro", "branco"), ("claro", "preto")):
        tema(cor); vm(f"ls /home/teste/papeis/{pp}.png", mostra=False); papel(f"/home/teste/papeis/{pp}.png"); time.sleep(2)
        for nv in ("high", "medium", "off"):
            nivel(nv); abre_at(); longe4(); n = f"lt-{cor}-{nv}-at"; foto(n + "-inteira", 0.6); T += [(v, x, q, "transferência", cor, nv) for q, v, x in contraste4(n)]; X += [(v, p, cor, nv) for v, p in simbolos4(n)]; Image.open(PRE4 + n + "-inteira.png").crop(PAINEL).save(PRE4 + n + ".png"); fechar4()
            grade_(); longe4(); n = f"lt-{cor}-{nv}-gr"; foto(n + "-inteira", 0.6); T += [(v, x, q, "grade", cor, nv) for q, v, x in contraste4(n)]; Image.open(PRE4 + n + "-inteira.png").crop(PAINEL).save(PRE4 + n + ".png"); fechar4()
    for k in sorted(T)[:24]: log("  ", k)
    log("símbolos e marcas, os piores:", sorted(X)[:12]); ruim = [k for k in sorted(T) if k[0] < 4.48 and k[1] != "arquivo-descartavel.txt"]; log("o nome sobre a miniatura do arquivo é desenho do Plasma:", [k for k in sorted(T) if k[1] == "arquivo-descartavel.txt"][:3]); confere("textos: 4,5 ou mais, nos dois temas, em Alto, Médio e sem transparência", not ruim, ruim); confere("símbolos e marca do copiado: 3 ou mais", not [x for x in X if x[0] < 2.98], sorted(X)[:8]); nivel("medium"); tema("escuro"); papel(MANTIQUEIRA)
def repouso_():
    """aberto e parado, fechado, e com o histórico cheio"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); historico(); vm("kwriteconfig6 --file klipperrc --group General --key MaxClipItems 60", mostra=False); sino(); limpar()
    for k in range(40): copia(f"Texto de teste numero {k}, com algum tamanho para ocupar a linha")
    med = "p=$(pgrep -xo plasmashell); a=$(awk '{print $14+$15}' /proc/$p/stat); sleep 10; echo $(( $(awk '{print $14+$15}' /proc/$p/stat) - a ))"; R = {}
    for v, ordem in enumerate((("voltar", "ativar"), ("ativar", "voltar"), ("voltar", "ativar"))):
        for m in ordem:
            modo("listas", m); time.sleep(4); abre_at(2); longe4(); n = len(diario4("passada")); R.setdefault(("transferência", m), []).append(int(vm(med, 40, False)[1].split()[-1])); R.setdefault(("passadas paradas", m), []).append(len(diario4("passada")) - n); fechar4(); grade_(); longe4(); R.setdefault(("grade", m), []).append(int(vm(med, 40, False)[1].split()[-1])); fechar4(); time.sleep(3); R.setdefault(("fechado", m), []).append(int(vm(med, 40, False)[1].split()[-1]))
    log("REPOUSO, centésimos de segundo em 10 s:", R); md = lambda q, m: sorted(R[q, m])[len(R[q, m]) // 2]; confere("parado, nada a mais que o Plasma", all(md(q, "ativar") <= md(q, "voltar") + 5 for q in ("transferência", "grade", "fechado")), R); confere("nenhuma passada com o painel parado", sum(R["passadas paradas", "ativar"]) == 0, R["passadas paradas", "ativar"])
    P = [x for x in diario4("passada") if "clipboard" in x]; log("passadas com 25 itens:", P[-6:]); ms = [int(re.search(r"(\d+) ms", x).group(1)) for x in P if re.search(r"(\d+) ms", x)]; confere("vestir 25 itens cabe num instante", ms and max(ms) <= 60, sorted(ms)[-6:])
    modo("listas", "ativar"); abre_at(); r = S5("const l = S.busca(S.painel(), (x) => 'clipboardMenu' in x && 'contentY' in x); return [l.count, Math.round(l.contentHeight), Math.round(l.height), S.popup().y + S.popup().height]"); longe4(); P4("rp-cheio"); teclas("end"); time.sleep(0.6); P4("rp-cheio-fim"); q = S5("const l = S.busca(S.painel(), (x) => 'clipboardMenu' in x && 'contentY' in x); return [l.currentIndex, l.contentY + l.height >= l.originY + l.contentHeight - 1]"); confere("histórico cheio: o painel respeita a tela e a lista rola até o fim", r[0] >= 20 and r[3] <= 1440 and r[2] < r[1] and q[0] == r[0] - 1, (r, q)); fechar4()
def integra_():
    """0.7.15-1 → 0.7.16-1 → 0.7.15-1"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); sino(); transf4(); audio4(); OUT = ("notifications", "clipboard"); P_ = (2060, 0, 2560, 1100); BASE = "0.7.15-1"
    def cena(rot):
        longe4(); foto(f"env-{rot}-tela", 0.6); abrir_painel(); time.sleep(1); longe4(); foto(f"env-{rot}-central", 0.8); recortar(f"env-{rot}-central", PAINEL); fechar_painel(); time.sleep(0.6)
        for i in OUT: abrir4("org.kde.plasma." + i); h1 = janela_()[4]; fechar4(); abrir4("org.kde.plasma." + i); longe4(); P4(f"env-{rot}-{i}", 0.6); log("altura de", i, rot, "na primeira e na segunda vez:", h1, janela_()[4]); fechar4()
        grade_(); longe4(); P4(f"env-{rot}-grade"); fechar4(); return todos4(f"env-{rot}")
    calar = lambda: vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); prefs = lambda: vm(PREFS + "; [ -f serraos-pure-glassrc ] && { echo '## pg'; cat serraos-pure-glassrc; }", mostra=False)[1].splitlines(); dif = lambda p, q: [x for x in sorted((set(p) - set(q)) | set("+" + x for x in set(q) - set(p))) if not any(k in x for k in ("hiddenItems=org.kde.plasma.weather", "previsaoForaDaBarra", "WeatherStation", "placeInfo", "placeDisplayName", "provider="))]
    calar(); prova4("voltar"); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar(); calar(); cena("cru"); prova4("ativar"); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar(); calar()
    cena("antes"); a = prefs(); r = candidata4(); confere(f"{BASE} → {CAND4}", f"serraos-pure-glass {CAND4}" in r, r); log(vm("pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", mostra=False)[1]); sessao4(); calar(); d = cena("depois"); confere("sessão nova: os quatro continuam vestidos", all(v[4] > 3 for v in d.values()), d); confere("a atualização não mexe nas preferências", dif(a, prefs()) == [], dif(a, prefs())); log(ui("serraos-pure-glass estado", 60)[1])
    for q in ("central", "notifications", "volume", "bluetooth", "redes", "brilho"): k, x = igual(f"env-antes-{q}", f"env-depois-{q}", P_, 14); confere(f"com a candidata: {q} igual à {BASE}", k < 150, x)
    k, x = igual("env-antes-tela", "env-depois-tela", (120, 0, 2560, 1440), 14); confere("área de trabalho igual (fora o clima)", k < 150, x)
    for q in ("clipboard", "grade"): k, x = igual(f"env-antes-{q}", f"env-depois-{q}", P_, 14); confere(f"com a candidata: {q} mudou", k > 5000, x)
    modo("listas", "voltar"); d = cena("nativo"); confere("listas voltar: os quatro continuam vestidos", all(v[4] > 3 for v in d.values()), d); log(ui("serraos-pure-glass estado", 60)[1])
    for q in ("clipboard", "volume", "bluetooth", "redes", "brilho", "notifications"): k, x = igual(f"env-antes-{q}", f"env-nativo-{q}", P_, 14); confere(f"listas voltar, na hora: {q} como na {BASE}", k < 150, x)
    modo("listas", "ativar"); cena("religado"); [confere(f"listas ativar: {q} vestida outra vez", igual(f"env-depois-{q}", f"env-religado-{q}", P_, 14)[0] < 150, igual(f"env-depois-{q}", f"env-religado-{q}", P_, 14)[1]) for q in ("clipboard", "grade")]; confere("ligar e desligar não deixa rastro", dif(a, prefs()) == [], dif(a, prefs()))
    prova4("voltar"); r = [(abre_at(), S5('return S.todos(S.painel(), (x) => x.objectName === "serraos-traje").length'), fechar4())[1], (grade_(), S5('return S.todos(S.bandeja.hiddenLayout, (x) => x.objectName === "serraos-traje").length'), fechar4())[1]]; cena("cru2"); prova4("ativar"); confere("controles voltar leva também os dois", r == [0, 0], r); C2 = {q: igual(f"env-cru-{q}", f"env-cru2-{q}") for q in ("clipboard", "grade", "volume", "bluetooth", "redes", "brilho")}; confere("controles voltar, na hora: tudo como numa sessão que já começou assim", all(v[0] < 150 for v in C2.values()), C2)
    r = vm(f"sudo pacman -U --noconfirm {WEB}/serraos-pure-glass-{BASE}-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass; pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", 120)[1]; confere(f"de volta à {BASE} pelo pacman", f"serraos-pure-glass {BASE}" in r and ("0 altered" in r or "0 arquivos alterados" in r or "0 arquivo alterado" in r), r); sessao4(); calar(); cena("volta"); confere("depois da volta: preferências iguais", dif(a, prefs()) == [], dif(a, prefs())); I = {n: igual(f"env-antes-{n}", f"env-volta-{n}", P_, 14) for n in ("central", "grade", "volume", "bluetooth", "redes", "brilho") + OUT}; confere("depois da volta: tudo igual ao de antes", all(v[0] < 150 for v in I.values()), I)
FLX = """S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Slider && ("volumeObject" in x)).map((b) => { const c = S.todos(b, (x) => x.objectName === "serraos-linha")[0], o = b.volumeObject; return [String(o.properties["application.name"] || o.name).slice(0, 24), +b.volume.toFixed(5), c && c.visible ? Math.round(c.width) : 0, o.corked === undefined ? null : o.corked, o.state === undefined ? null : o.state] })"""
def pausa_():
    """a linha do som na pausa de verdade, com o Elisa, e com uma segunda fonte tocando"""
    sons_(); para_(); vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null; sudo pacman -S --noconfirm --needed elisa playerctl 2>&1 | tail -n 2; pactl set-sink-volume fone 40%")
    ui("systemd-run --user --collect -q --unit=elisa-teste elisa /home/teste/sequencia.wav", mostra=False); time.sleep(10); foto("pausa-elisa"); tocador = lambda a: vm(f"export XDG_RUNTIME_DIR=/run/user/$(id -u); playerctl -p elisa {a}", mostra=False)[1].strip(); log("elisa:", tocador("status")); (tocador("play") if tocador("status") != "Playing" else None); time.sleep(1.5); log(vm("LC_ALL=C pactl list sink-inputs | grep -E 'Corked|application.name|media.class'; playerctl -p elisa position")[1])
    GR = """if (S.guarda.t) S.guarda.t.destroy(); S.guarda.l = []; const bs = S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Slider && ("volumeObject" in x)).filter((b) => b.volumeObject && (b.volumeObject.properties["application.name"] ? true : b.volumeObject.default === true && b.volumeObject.sinkInputs === undefined && String(b.volumeObject.properties["media.class"]).indexOf("Sink") >= 0)), cs = bs.map((b) => S.todos(b, (x) => x.objectName === "serraos-linha")[0]), t0 = Date.now();
      S.guarda.t = Qt.createQmlObject("import QtQuick; Timer { interval: 40; repeat: true; running: true }", S); S.guarda.t.triggered.connect(() => S.guarda.l.push([Date.now() - t0].concat(bs.map((b, k) => { try { return [+b.volume.toFixed(5), cs[k].visible ? +cs[k].width.toFixed(1) : 0, b.volumeObject.corked === true] } catch (e) { return null } })))); return bs.map((b) => String(b.volumeObject.properties["application.name"] || b.volumeObject.name))"""
    def gravar(rot, passos):
        """passos: [(espera, ação)]; devolve as amostras por fonte e a hora de cada ação"""
        n = S5("return (function () { " + GR + " })()"); t0 = time.time(); H = []
        for e, a in passos: time.sleep(e); H.append((round(time.time() - t0, 2), a)); (tocador(a) if a else None)
        L = S5("const l = S.guarda.l; S.guarda.t.destroy(); S.guarda.t = null; return l"); log("GRAVACAO", rot, n, H, json.dumps(L)); return n, L, H
    def partes_(n, L, k):
        """antes da pausa, em pausa (0,3 s depois dela), e na volta: a linha antes da primeira amostra nova"""
        L = [x for x in L if x[k + 1]]; p = [i for i, x in enumerate(L) if x[k + 1][2]]
        if not p: return None
        a, b = p[0], p[-1]; dentro = [x[k + 1] for x in L[a:b + 1]]; velho = dentro[-1][0]; volta = [x[k + 1] for x in L[b + 1:]]; j = next((i for i, x in enumerate(volta) if x[0] != velho), len(volta))
        return dict(antes=max(x[k + 1][1] for x in L[:a]), congelado=velho, pausa_max=max(x[1] for x in dentro[2:]), pausa_s=round((L[b][0] - L[a][0]) / 1000, 1), volta_velha=max([x[1] for x in volta[:j]] or [0]), amostras_velhas=j, volta=max([x[1] for x in volta[j:]] or [0]))
    R = {}
    for m in ("voltar", "ativar"):
        modo("linha", m)
        for q, aba in (("aplicativos", APL), ("dispositivos", DIS)):
            tocador("position 3.2"); abrir4(VO); toca4(aba, 0.8); longe4(); tocador("position 3.3"); time.sleep(0.4); r = gravar(f"{m} {q}", [(0.8, "pause"), (3.0, "play"), (2.2, "")]); R[m, q] = r; tocador("position 3.4"); time.sleep(0.8); tocador("pause"); time.sleep(0.9); P4(f"pausa-{m}-{q}"); tocador("play"); fechar4()
        toca_("Navegador", "sequencia", .4); time.sleep(1); tocador("position 3.2"); abrir4(VO); toca4(APL, 0.8); longe4(); r = R[m, "duas"] = gravar(f"{m} duas fontes", [(1.5, "pause"), (13.0, "play"), (2.0, "")]); tocador("position 3.4"); time.sleep(0.6); tocador("pause"); time.sleep(0.5); P4(f"pausa-{m}-duas"); toca4(DIS, 0.8); longe4(); R[m, "saida"] = gravar(f"{m} saída, com o Elisa em pausa", [(12.5, "")]); para_("navegador"); tocador("play"); fechar4()
    for m in ("voltar", "ativar"):
        for q in ("aplicativos", "dispositivos"): n, L, H = R[m, q]; log("PARTES", m, q, H, {x: partes_(n, L, k) for k, x in enumerate(n)})
    n, L, H = R["ativar", "aplicativos"]; e = next((k for k, x in enumerate(n) if "lisa" in x), 0); p = partes_(n, L, e); confere("Elisa em pausa: o fluxo se diz parado, a linha some e, na volta, não reaparece o nível guardado", p is not None and p["antes"] > 40 and p["pausa_max"] == 0 and p["volta_velha"] == 0 and p["volta"] > 40, p)
    n, L, H = R["voltar", "aplicativos"]; p = partes_(n, L, next((k for k, x in enumerate(n) if "lisa" in x), 0)); confere("linha voltar: como era, com a linha parada na tela", p is not None and p["pausa_max"] > 0, p)
    n, L, H = R["ativar", "duas"]; e = next((k for k, x in enumerate(n) if "lisa" in x), 0); o = 1 - e if len(n) == 2 else None; dp = [x for x in L if x[e + 1] and x[e + 1][2]]; confere("com o Elisa em pausa, a outra fonte continua com a linha dela", o is not None and len(dp) > 50 and max(x[o + 1][1] for x in dp) > 60 and max(x[e + 1][1] for x in dp[2:]) == 0, (n, len(dp), max(x[o + 1][1] for x in dp) if o is not None and dp else None)); si = [x for x in dp if x[o + 1][0] == 0 and not x[o + 1][2]]; confere("silêncio tocando não é pausa: o fluxo segue vivo, a linha some e volta sozinha", len(si) > 5 and all(x[o + 1][1] == 0 for x in si) and any(x[o + 1][1] > 25 for x in L if x[0] > si[-1][0]), len(si))
    n, L, H = R["ativar", "saida"]; k = next((k for k, x in enumerate(n) if x == "fone"), 0); confere("a atividade geral da saída continua", max(x[k + 1][1] for x in L if x[k + 1]) > 25, (n, max(x[k + 1][1] for x in L if x[k + 1])))
    ui("systemctl --user stop elisa-teste", mostra=False); para_()
def medidas_():
    """a edição e o Volume com um aplicativo só: quem tem que altura"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); historico(); sino(); encher(); abre_at(); acao(1, "document-edit"); longe4(); P4("md-editar"); log("ARVORE EDITAR", S5("return S.arvore(S.popup().contentItem, 22)"))
    teclas("esc"); time.sleep(0.5); fechar4(); sons_(); para_(); toca_("Musica da serra", "sequencia", 1.0); time.sleep(1); abrir4(VO); toca4(APL, 1); longe4(); P4("md-vol-um"); q = S5("const p = S.painel(), w = S.popup(); return [w.y + w.height, S.ret(p)[1] + p.height]"); confere("Volume com um aplicativo só: o painel inteiro cabe", q[1] <= q[0] - 6, q); para_("musica"); time.sleep(0.4); toca_("Musica da serra", "sequencia", 1.0); time.sleep(1.5); P4("md-vol-refeito"); log("ARVORE VOLUME", S5("return S.arvore(S.popup().contentItem, 16)")); fechar4(); para_()
    abrir4(VO); toca4(APL, 1); q = S5("const p = S.painel(), w = S.popup(); return [w.y + w.height, S.ret(p)[1] + p.height, p.footer.visible ? S.ret(p.footer)[1] + p.footer.height : 0]"); confere("Volume sem nada tocando: o rodapé cabe no painel", q[1] <= q[0] - 6 and q[2] <= q[0] - 6, q); fechar4(); encher(); abre_at(); acao(1, "document-edit"); a = janela_(); digitar("linha de teste para o texto crescer dentro do campo sem cortar os botoes e sem a janela disparar "); time.sleep(0.8); b = janela_(); time.sleep(1.5); c = janela_(); P4("md-editar-crescido"); confere("edição: a janela cresce com o texto e assenta", a[4] <= b[4] <= a[4] + 60 and b == c, (a, b, c)); teclas("esc"); time.sleep(0.6); confere("Esc na edição volta sem guardar", len(linhas()) == 6 and "linha de teste" not in str(fila()), fila()); fechar4()
    log("ALTURAS", vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-bandeja: altura' | tail -n 60", mostra=False)[1])
def diario_(): e = erros4c(); confere("nenhum erro dos controles no diário", e == "", e); quedas("no fim")
vm("mkdir -p ~/.config/QtProject; printf '[Rules]\nserraos.bandeja=true\n' >> ~/.config/QtProject/qtlogging.ini; cat ~/.config/QtProject/qtlogging.ini")
cenario4(QUAIS != ["integra"])
for n, f in (("cena", cena_), ("pausa", pausa_), ("transf", transf_), ("grade", grade_t), ("leitura", leitura_), ("repouso", repouso_), ("integra", integra_), ("medidas", medidas_)):
    if n in QUAIS: parte(n, f)
if "integra" not in QUAIS: parte("diario", diario_)
fim()
