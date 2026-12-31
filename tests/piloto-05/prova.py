#!/usr/bin/env python3
"""Piloto 05, rodada 1: a Área de transferência e a grade Notificações e status com o acabamento da 0.7.15-1, e a linha do som na pausa. Só na VM, com conteúdo inventado.
PARTES: cena (uma cena de cada painel), pausa (Elisa, de verdade)."""
import os, wave, struct, math, random
AQ_ = os.path.dirname(os.path.abspath(__file__)); D4 = os.path.join(AQ_, "..", "piloto-04"); exec(compile(open(os.path.join(D4, "base4.py")).read(), os.path.join(D4, "base4.py"), "exec"))
F4 = open(os.path.join(D4, "prova.py")).read(); exec(compile(F4[F4.index("def fluxos4()"):F4.index("def volume_():")], "prova.py", "exec")); exec(compile(F4[F4.index("def todos4("):F4.index("def abas4(")], "prova.py", "exec")); _pp = F4.index("PREFS = "); exec(F4[_pp:F4.index("\n", _pp)], globals())
A4 = open(os.path.join(D4, "ajustes.py")).read(); FM = open(os.path.join(AQ_, "..", "min-01", "prova.py")).read(); exec(FM[FM.index("def consulta("):FM.index("def dica()")], globals()); exec(compile(A4[A4.index("NO = "):A4.index("def som_():")], "ajustes.py", "exec")); exec(compile(A4[A4.index("def dicas_j()"):A4.index("def fechar_esc()")], "ajustes.py", "exec"))
SEQ = globals().get("SEQ") or [0]; QUAIS = (os.environ.get("PARTES") or "cena pausa").split(); AT = "org.kde.plasma.clipboard"
LONGO = "Roteiro de teste para uma caminhada pela Mantiqueira: sair cedo da pousada, seguir pela trilha das araucarias ate o mirante, parar para o cafe e voltar pela estrada velha antes do fim da tarde, com agua e agasalho."
def copia(t): vm(f"export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper setClipboardContents s {shlex.quote(t)}", mostra=False); time.sleep(0.5)
def historico():
    """cinco itens inventados: texto curto, texto longo, endereço, imagem e um arquivo descartável"""
    vm("sudo pacman -S --noconfirm --needed wl-clipboard 2>&1 | tail -n 1; kwriteconfig6 --file klipperrc --group General --key IgnoreImages --type bool false; mkdir -p ~/teste; printf 'arquivo descartavel' > ~/teste/arquivo-descartavel.txt; qdbus6 org.kde.klipper /klipper 2>/dev/null | head -5; cat ~/.config/klipperrc")
    Image.linear_gradient("L").resize((480, 270)).convert("RGB").save("papeis/imagem-teste.png"); im = Image.open("papeis/imagem-teste.png"); px = im.load()
    for x in range(480):
        for y in range(270): px[x, y] = (40 + x // 4, 90 + y // 3, 150 - x // 6) if (x // 60 + y // 54) % 2 else (225, 170 - y // 4, 90)
    im.save("papeis/imagem-teste.png"); vm(f"curl -fsS {WEB}/imagem-teste.png -o ~/teste/imagem.png")
def encher():
    limpar(); copia("Lista de compras de teste"); vm("export XDG_RUNTIME_DIR=/run/user/$(id -u) WAYLAND_DISPLAY=wayland-0; (setsid wl-copy --type text/uri-list \"file://$HOME/teste/arquivo-descartavel.txt\" >/dev/null 2>&1 &); sleep 1; (setsid wl-copy --type image/png < ~/teste/imagem.png >/dev/null 2>&1 &); sleep 1.5", mostra=False)
    copia("https://exemplo.invalid/serra"); copia(LONGO); copia("Bilhete de teste"); r = itens(); log("histórico:", r); return r
def limpar(): vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper clearClipboardHistory", mostra=False); time.sleep(0.6)
def itens(): return vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user --json=short call org.kde.klipper /klipper org.kde.klipper.klipper getClipboardHistoryMenu", mostra=False)[1].strip()
def copiado(): return vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user --json=short call org.kde.klipper /klipper org.kde.klipper.klipper getClipboardContents", mostra=False)[1].strip()
LI = 'S.todos(S.painel(), (x) => ("gradientThreshold" in x) && S.vista(x)).sort((a, b) => a.y - b.y)'
def linhas(): return S5(f'return {LI}.map((x) => [x.type, String(x.model.display).slice(0, 30), S.ret(x), x.ListView.isCurrentItem, x.hovered])')
def no_item(k, fx=.35): r = linhas()[k][2]; return round(r[0] + r[2] * fx), round(r[1] + r[3] / 2)
def grade_(): S5('S.bandeja.systemTrayState.setActiveApplet(null); S.bandeja.systemTrayState.expanded = true; return 1'); time.sleep(1.2)
CE = 'S.todos(S.bandeja.hiddenLayout, (x) => ("iconContainer" in x) && S.vista(x)).sort((a, b) => a.index - b.index)'
def celulas(): return S5(f'return {CE}.map((x) => {{ const l = S.todos(x, (y) => ("elide" in y) && ("truncated" in y) && y.text === x.text)[0]; return [x.text, S.ret(x), S.ret(x.iconContainer), l ? [l.truncated, l.lineCount] : null, x.mainText, x.subText, x.active] }})')
def bandeja_de_teste(): vm(f"for f in sni_falso.py; do curl -fsS {WEB}/$f -o ~/$f; done; systemctl --user stop sni-longo sni-muda 2>/dev/null; systemd-run --user --collect -q --unit=sni-longo python3 ~/sni_falso.py longo 'Sincronizador de anotacoes e fotografias de teste da caminhada na Serra da Mantiqueira' 'Tudo em dia' 'Ultima conferencia ha dois minutos' folder-sync; systemd-run --user --collect -q --unit=sni-muda python3 ~/sni_falso.py muda 'Gravador de teste' '' '' media-record; sleep 2; systemctl --user is-active sni-longo sni-muda; journalctl --user -u sni-longo -b --no-pager -o cat | tail -n 5")
def muda_vis(e): vm(f"export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user call org.serraos.Teste.muda /StatusNotifierItem org.serraos.Teste Estado s {e}", mostra=False); time.sleep(1.2)
def sino(): S5('const c = S.bandeja.plasmoid.configuration; if (c.shownItems.indexOf("org.kde.plasma.notifications") < 0) c.shownItems = c.shownItems.concat(["org.kde.plasma.notifications"]); return c.shownItems'); time.sleep(1); ui(PLASMA, mostra=False); time.sleep(18); assentar()
def cenas_transf(rot):
    encher(); mover(1200, 1000); abrir4(AT); P4(f"{rot}-at-aberta"); log(rot, "linhas", linhas()); mover(*no_item(1)); time.sleep(0.6); P4(f"{rot}-at-ponteiro"); mover(*no_item(3)); time.sleep(0.6); P4(f"{rot}-at-ponteiro-imagem"); longe4(); P4(f"{rot}-at-depois-do-ponteiro"); fechar4()
    abrir4(AT); teclas("down", "down"); time.sleep(0.5); P4(f"{rot}-at-teclado"); log(rot, "teclado", linhas()); teclas("right"); time.sleep(0.4); P4(f"{rot}-at-teclado-acao"); fechar4()
    abrir4(AT); digitar("teste"); time.sleep(0.8); P4(f"{rot}-at-busca"); digitar("zzz"); time.sleep(0.8); P4(f"{rot}-at-sem-resultado"); fechar4()
def cena_():
    """uma cena de cada painel, na mesma sessão, antes de qualquer bateria"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); historico(); sino(); bandeja_de_teste(); tema("escuro")
    for m in ("voltar", "ativar"):
        log(modo("listas", m)); rot = "nat" if m == "voltar" else "ser"; cenas_transf(rot)
        grade_(); longe4(); P4(f"{rot}-gr-aberta"); c = celulas(); log(rot, "células", c); mover(*centro(c[1][1])); time.sleep(0.5); P4(f"{rot}-gr-ponteiro"); k = [i for i, x in enumerate(c) if "Sincronizador" in x[0]]
        if k: ate_((1500, 600), centro(c[k[0]][1])); time.sleep(1.5); P4(f"{rot}-gr-dica")
        fechar4(); grade_(); teclas("down"); time.sleep(0.4); P4(f"{rot}-gr-teclado"); fechar4()
    abrir4(AT); mover(*no_item(1)); time.sleep(0.6); S5(f'const d = {LI}[1]; const b = S.todos(d, (x) => x instanceof T.ToolButton && String(x.icon.name).indexOf("starred") >= 0)[0]; b.clicked(); return 1'); time.sleep(0.8); longe4(); P4("ser-at-estrela"); mover(*no_item(1)); time.sleep(0.5)
    S5(f'const d = {LI}[1]; const b = S.todos(d, (x) => x instanceof T.ToolButton && x.icon.name === "document-edit")[0]; b.clicked(); return 1'); time.sleep(1); longe4(); P4("ser-at-editar"); teclas("esc"); time.sleep(0.6); mover(*no_item(1)); time.sleep(0.5); S5(f'const d = {LI}[1]; const b = S.todos(d, (x) => x instanceof T.ToolButton && x.icon.name === "view-barcode-qr")[0]; b.clicked(); return 1'); time.sleep(1); longe4(); P4("ser-at-qr"); fechar4()
    ui("busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper showKlipperPopupMenu", mostra=False); time.sleep(1.5); foto("ser-at-atalho", 0.3); log("janela do atalho:", consulta('for (const w of workspace.windowList()) if (/klipper|plasmashell/.test(String(w.resourceClass))) SAI([w.caption, w.resourceClass, Math.round(w.frameGeometry.x), Math.round(w.frameGeometry.y), Math.round(w.frameGeometry.width), Math.round(w.frameGeometry.height)].join(" | "));')); teclas("esc"); time.sleep(0.5)
    tema("claro"); abrir4(AT); mover(*no_item(1)); time.sleep(0.5); P4("ser-claro-at"); fechar4(); grade_(); mover(*centro(celulas()[1][1])); time.sleep(0.4); P4("ser-claro-gr"); fechar4(); tema("escuro")
    texto_150(True); abrir4(AT); mover(*no_item(1)); time.sleep(0.6); P4("ser-150-at"); log("150 linhas", linhas()); fechar4(); grade_(); longe4(); P4("ser-150-gr"); log("150 células", celulas()); fechar4(); texto_150(False)
FLX = """S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Slider && ("volumeObject" in x)).map((b) => { const c = S.todos(b, (x) => x.objectName === "serraos-linha")[0], o = b.volumeObject; return [String(o.properties["application.name"] || o.name).slice(0, 24), +b.volume.toFixed(5), c && c.visible ? Math.round(c.width) : 0, o.corked === undefined ? null : o.corked, o.state === undefined ? null : o.state] })"""
def pausa_():
    """a linha do som na pausa de verdade, com o Elisa, e com uma segunda fonte tocando"""
    sons_(); para_(); vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null; sudo pacman -S --noconfirm --needed elisa playerctl 2>&1 | tail -n 2; pactl set-sink-volume fone 40%")
    ui("setsid elisa ~/sequencia.wav >/tmp/elisa.log 2>&1 &", mostra=False); time.sleep(9); foto("pausa-elisa"); tocador = lambda a: vm(f"export XDG_RUNTIME_DIR=/run/user/$(id -u); playerctl -p elisa {a}", mostra=False)[1].strip(); log("elisa:", tocador("status")); (tocador("play") if tocador("status") != "Playing" else None); time.sleep(1); log(vm("LC_ALL=C pactl list sink-inputs | grep -E 'Corked|application.name|media.class'")[1])
    def ver(rot, n=6, e=0.35): r = [S5("return " + FLX) or time.sleep(0) for _ in range(n) if time.sleep(e) is None]; log("PAUSA", rot, *r); return r
    R = {}
    for m in ("voltar", "ativar"):
        modo("linha", m)
        for aba, q in ((APL, "aplicativos"), (DIS, "dispositivos")):
            abrir4(VO); toca4(aba, 1.0); longe4(); tocador("position 4"); time.sleep(1); a = ver(f"{m} {q} tocando"); tocador("position 4"); time.sleep(0.6); tocador("pause"); time.sleep(0.8); b = ver(f"{m} {q} em pausa"); P4(f"pausa-{m}-{q}"); tocador("position 4"); time.sleep(0.3); tocador("play"); c = ver(f"{m} {q} de volta", 10, 0.12); R[m, q] = (a, b, c)
            toca_("Navegador", "sequencia", .4); time.sleep(1.5); tocador("pause"); time.sleep(0.8); d = ver(f"{m} {q} em pausa, com outra fonte"); P4(f"pausa-{m}-{q}-outra-fonte"); para_("navegador"); tocador("play"); time.sleep(0.5); fechar4(); R[m, q, "outra"] = d
    ui("pkill elisa", mostra=False)
def diario_(): e = erros4c(); confere("nenhum erro dos controles no diário", e == "", e); quedas("no fim")
cenario4()
for n, f in (("cena", cena_), ("pausa", pausa_)):
    if n in QUAIS: parte(n, f)
parte("diario", diario_)
fim()
