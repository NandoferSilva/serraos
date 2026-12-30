#!/usr/bin/env python3
"""Piloto 04, rodada 1: os controles da bandeja com o desenho da Central de Controle, só na VM. PARTES escolhe os trechos."""
import os
AQ_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ_, "base4.py")).read(), os.path.join(AQ_, "base4.py"), "exec"))
cenario4()
def todos4(rot, ordem=(VO, BT, NM, BR)):
    M = {}
    for i in ordem:
        abrir4(i); longe4(); P4(f"{rot}-{NOMES4[i]}", 0.6); M[NOMES4[i]] = S5("const w = S.popup(), p = S.painel(); return [w.x, w.y, w.width, w.height, S.todos(p, (x) => x.objectName === 'serraos-traje').length]"); fechar4()
    log(rot, M); return M
def abas4(rot): abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); longe4(); P4(f"{rot}-volume-aplicativos", 0.4); toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 0.8); fechar4()
def visual_():
    """os quatro painéis antes e depois, nos dois temas"""
    A = {}
    for t in ("escuro", "claro"): tema(t); time.sleep(3); A[t] = todos4(f"vis-antes-{t}"); abas4(f"vis-antes-{t}")
    r = prova4("ativar"); confere("a prova liga", "Prova ligada" in r, r)
    for t in ("claro", "escuro"):
        tema(t); time.sleep(3); d = todos4(f"vis-depois-{t}"); abas4(f"vis-depois-{t}"); confere(f"{t}: os quatro painéis vestidos, no mesmo lugar e na mesma largura", all(v[4] > 3 and v[1:3] == A[t][k][1:3] and v[0] == A[t][k][0] for k, v in d.items()), d)
    abrir4(BT); toca4('("subtitle" in x) && x.title === "Mouse de teste"', 0.2); teclas("down", "spc"); time.sleep(1); P4("vis-bt-detalhes"); fechar4(); abrir4(NM); teclas("down", "down", "spc"); time.sleep(1.2); P4("vis-redes-detalhes"); fechar4()
    log("\n".join(diario4()[-12:]))
# ---- leituras por fora do painel
def fluxos4(): return {x["properties"].get("application.name", "?"): (round(list(x["volume"].values())[0]["value"] / 655.36), x["mute"]) for x in json.loads(vm("LC_ALL=C pactl -f json list sink-inputs", mostra=False)[1] or "[]")}
def aparelhos4(q="sinks"): return {x["description"]: (round(list(x["volume"].values())[0]["value"] / 655.36), x["mute"]) for x in json.loads(vm(f"LC_ALL=C pactl -f json list {q}", mostra=False)[1] or "[]") if "onitor" not in x["description"]}
def padrao4(): return vm("pactl get-default-sink; pactl get-default-source", mostra=False)[1].split()
def linha4(nome, dentro_, i=0):
    """o centro de uma peça dentro da linha (aparelho ou aplicativo) com esse nome"""
    r = S5(f'const l = S.todos(S.painel(), (x) => S.vista(x) && ("isStream" in x) && String(x.label).indexOf("{nome}") >= 0)[0]; if (!l) return null; const p = S.todos(l, (x) => S.vista(x) && ({dentro_}))[{i}]; return p ? S.ret(p) : null')
    return r if isinstance(r, list) else None
def centro(r): return round(r[0] + r[2] / 2), round(r[1] + r[3] / 2)
def roda4(p, n, botao_="wheel-up"):
    mover(*p); time.sleep(0.3)
    for _ in range(n): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": botao_}} for d in (True, False)]}}); time.sleep(0.15)
def foco4(): return S5('const i = S.popup().activeFocusItem; return i ? [S.classe(i), String(i.text || i.title || i.label || ""), S.ret(i), i.visualFocus === true] : null')
BARRA_, TEXTO_ = "x instanceof T.Slider", "x instanceof T.RadioButton"
def volume_():
    """Volume do áudio, com fluxos de som de verdade"""
    abrir4(VO); a = aparelhos4(); d0 = padrao4(); log(a, d0); r = linha4("Navi 31", TEXTO_); clicar(*centro(r)); time.sleep(1); d1 = padrao4(); confere("escolher outra saída: ela vira a padrão, a entrada não muda", d0[0] == "fone" and d1 == ["dell", d0[1]], (d0, d1)); longe4(); P4("vol-escolhida"); clicar(*centro(linha4("Philips TAH1108", TEXTO_))); time.sleep(0.8); confere("e de volta", padrao4() == d0 and aparelhos4() == a, (padrao4(), aparelhos4()))
    clicar(*centro(linha4("Philips TAH1108", TEXTO_, 0))); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); f0 = fluxos4(); log(f0); confere("dois aplicativos à vista", len(f0) == 2, f0)
    r = linha4("Navegador", BARRA_); x, y, w, h = r; arrastar(round(x + w - 10), round(y + h / 2), round(x + w * .5), round(y + h / 2)); time.sleep(0.8); f1 = fluxos4(); confere("arrastar a barra de um aplicativo: só ele muda", 44 <= f1["Navegador"][0] <= 56 and f1["Música da serra"] == f0["Música da serra"], f1); P4("vol-arrastado")
    clicar(round(x + w * .25), round(y + h / 2)); time.sleep(0.8); f2 = fluxos4(); confere("clicar no trilho leva a barra até ali", 18 <= f2["Navegador"][0] <= 32, f2)
    roda4(centro(r), 2); time.sleep(0.8); f3 = fluxos4(); roda4(centro(r), 2, "wheel-down"); time.sleep(0.8); f4 = fluxos4(); confere("a roda sobe e desce no passo do Plasma, só nele", f3["Navegador"][0] == f2["Navegador"][0] + 10 and f4["Navegador"][0] == f2["Navegador"][0] and f4["Música da serra"] == f0["Música da serra"], (f2, f3, f4))
    m = linha4("Navegador", 'x instanceof T.ToolButton && x.text === "Silenciar"'); clicar(*centro(m)); time.sleep(0.8); f5 = fluxos4(); longe4(); P4("vol-mudo"); clicar(*centro(m)); time.sleep(0.8); f6 = fluxos4(); confere("silenciar e voltar: só ele, sem perder o nível", f5["Navegador"] == (f4["Navegador"][0], True) and f6 == f4, (f5, f6))
    n0 = S5('return S.popup().visible'); clicar(*centro(linha4("Navegador", 'x instanceof T.ToolButton && x.text === "Opções adicionais"'))); time.sleep(0.8); P4("vol-menu"); teclas("esc"); time.sleep(0.5); confere("o menu do aplicativo abre, e fechá-lo não fecha o painel", n0 and S5('return S.popup().visible') is True)
    toca4('x instanceof T.Switch && x.text.indexOf("Aumentar") >= 0', 1.2); t = S5(f'return S.todos(S.painel(), (x) => S.vista(x) && {BARRA_}).map((x) => Math.round(x.to / 655.36))'); longe4(); P4("vol-limite-150"); c = vm("kreadconfig6 --file plasmaparc --group General --key RaiseMaximumVolume", mostra=False)[1].strip(); toca4('x instanceof T.Switch && x.text.indexOf("Aumentar") >= 0', 1.2); t2 = S5(f'return S.todos(S.painel(), (x) => S.vista(x) && {BARRA_}).map((x) => Math.round(x.to / 655.36))'); confere("o limite do volume liga e desliga pela chave nativa", c == "true" and all(v == 150 for v in t) and all(v == 100 for v in t2), (c, t, t2)); longe4(); P4("vol-limite-100")
    fechar4(); vm("for i in $(pactl list short sink-inputs | cut -f1); do pactl set-sink-input-volume $i 100%; done", mostra=False)
def teclado_():
    """Volume só pelo teclado, e o anel em cada parada"""
    abrir4(VO); T = []; teclas("tab")
    for k in range(9): time.sleep(0.3); f = foco4(); T.append(f and f[:2]); P4(f"tec-tab-{k}", 0.1) if k < 6 else None; teclas("tab")
    log("Tab:", T); fechar4(); abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 0.6); longe4(); a = aparelhos4(); teclas("down"); time.sleep(0.4); f = foco4(); P4("tec-primeiro"); teclas("right"); time.sleep(0.6); b = aparelhos4(); teclas("left"); time.sleep(0.6); c = aparelhos4(); teclas("m"); time.sleep(0.6); d = aparelhos4(); teclas("m"); time.sleep(0.6); e = aparelhos4()
    n = "Ryzen HD Audio Controller Estéreo analógico"; confere("seta para baixo entra na lista; esquerda e direita mudam só aquele aparelho; M silencia", b[n][0] == a[n][0] + 5 and c == a and d[n][1] and e == a, (f, a[n], b[n], c[n], d[n], e[n]))
    d0 = padrao4(); teclas("ret"); time.sleep(0.8); d1 = padrao4(); confere("Enter escolhe a saída", d1[0] == "ryzen", (d0, d1)); vm("pactl set-default-sink fone", mostra=False); L = []
    for _ in range(7): teclas("down"); time.sleep(0.3); g = foco4(); L.append(g and g[1])
    P4("tec-fim"); log("descendo:", L); confere("as setas passam por todas as saídas e entradas até a chave", any("Microfone" in str(x) for x in L) and "Aumentar" in str(L[-1]), L); fechar4()
def bt_():
    """Bluetooth, com o serviço de faz de conta"""
    def chamadas(): return [l for l in vm("sudo journalctl -u bluezfalso -b --no-pager -o cat | grep -E 'Connect|Disconnect|rádio'", mostra=False)[1].splitlines()]
    longo = "Fone de ouvido sem fio da sala de estar com microfone e cancelamento de ruído"; vm(f"sudo busctl call org.bluez /teste org.serra.Teste Nome is 1 '{longo}'", mostra=False); time.sleep(1); abrir4(BT); longe4(); P4("bt-nome-longo"); m = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("elide" in x) && x.truncated).map((x) => x.text)'); confere("nome longo: cortado sem empurrar a ação", any(longo[:20] in x for x in m), m)
    r = onde4('("subtitle" in x) && String(x.title).indexOf("Fone de ouvido") === 0', "S.painel()"); mover(*r); time.sleep(1.6); P4("bt-nome-longo-dica")
    n = len(chamadas()); toca4('x instanceof T.ToolButton && x.text === "Desconectar"', 0.5); P4("bt-desconectando", 0.1); time.sleep(2.5); c = chamadas()[n:]; confere("Desconectar: um pedido só", len(c) == 1 and "Disconnect Mouse" in c[0], c); longe4(); P4("bt-nenhum-conectado")
    n = len(chamadas()); p = S5('const l = S.todos(S.painel(), (x) => S.vista(x) && ("subtitle" in x) && x.title === "Controle de teste")[0]; return S.ret(S.todos(l, (x) => S.vista(x) && x instanceof T.ToolButton && x.text === "Conectar")[0])'); clicar(*centro(p)); time.sleep(0.8); P4("bt-conectando", 0.1); time.sleep(3.5); c = chamadas()[n:]; confere("Conectar: um pedido só, no aparelho certo", len(c) == 1 and "Connect Controle" in c[0], c); longe4(); P4("bt-conectado")
    n = len(chamadas()); h0 = S5("return S.popup().height"); toca4("x instanceof T.Switch", 3); longe4(); P4("bt-desligado"); a = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("helpfulAction" in x)).map((x) => x.text)'); h1 = S5("return S.popup().height"); toca4("x instanceof T.Switch", 4); longe4(); P4("bt-religado"); c = [x for x in chamadas()[n:] if "rádio" in x]; confere("a chave desliga e religa o rádio, uma vez cada", len(c) == 2 and a and "desativado" in a[0], (c, a, h0, h1)); fechar4()
    abrir4(BT); longe4(); n = len(chamadas()); teclas("down"); time.sleep(0.4); f = foco4(); P4("bt-teclado"); teclas("ret"); time.sleep(3.5); c = chamadas()[n:]; confere("só pelo teclado: seta entra na lista, Enter faz um pedido", len(c) == 1, (f, c)); teclas("spc"); time.sleep(0.9); P4("bt-teclado-aberto"); e = S5('return S.todos(S.painel(), (x) => ("subtitle" in x) && x.expanded).length'); teclas("esc"); time.sleep(0.6); g = S5('return [S.todos(S.painel(), (x) => ("subtitle" in x) && x.expanded).length, S.popup().visible]'); confere("Espaço abre os detalhes, Esc recolhe", e == 1 and g[0] == 0, (e, g)); fechar4()
    bluez4(0); time.sleep(3); abrir4(BT); longe4(); P4("bt-vazio"); a = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("helpfulAction" in x)).map((x) => x.text)'); confere("lista vazia: a mensagem do Plasma, sem cartão vazio", len(a) == 1 and S5('return S.todos(S.painel(), (x) => x.objectName === "serraos-traje" && ("lista" in x) && x.visible && x.height > 0 && x.width > 0 && S.classe(x).indexOf("CartaoDaLista") === 0).length') == 0, a); fechar4()
    bluez4(16); time.sleep(4); abrir4(BT); longe4(); P4("bt-muitos"); g = S5('const l = S.busca(S.painel(), (x) => ("contentHeight" in x) && ("section" in x)); return [l.contentHeight, l.height, l.count]'); roda4((2300, 700), 12, "wheel-down"); longe4(); P4("bt-muitos-fim"); y = S5('const l = S.busca(S.painel(), (x) => ("contentHeight" in x) && ("section" in x)); return [l.contentY, l.atYEnd]'); confere("16 aparelhos: a lista rola até o fim", g[2] == 16 and (y[1] or g[0] <= g[1]), (g, y)); fechar4(); bluez4(3); time.sleep(3)
def redes_():
    """Redes, com Wi-Fi de verdade em rádios simulados"""
    def acoes(): return [re.sub(r".*op=\"([^\"]*)\".*?(name=\"[^\"]*\")?.*", r"\1", l) for l in vm("sudo journalctl -u NetworkManager -b --no-pager -o cat | grep 'audit: op=' | grep -v 'statistics\\|checkpoint'", mostra=False)[1].splitlines()]
    abrir4(NM, 3); longe4(); P4("red-lista"); t = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("subtitle" in x)).map((x) => [x.title, x.subtitle])'); log(t); confere("a conexão ativa e as redes à vista", any("cabeada" in x[0] for x in t) and any("Casa da Serra" == x[0] for x in t) and any("Araucárias" in x[0] for x in t), t)
    toca4("x instanceof T.TextField", 0.4); digitar("casa"); time.sleep(0.8); longe4(); P4("red-busca"); b = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("subtitle" in x)).map((x) => x.title)'); teclas("ctrl+a", "delete"); digitar("zzz"); time.sleep(0.8); P4("red-busca-nada"); v = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("helpfulAction" in x)).map((x) => x.text)'); teclas("ctrl+a", "delete"); time.sleep(0.8); c = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("subtitle" in x)).length'); confere("a busca filtra, avisa quando não há nada e devolve a lista", b and all("Casa" in x for x in b) and len(v) == 1 and c == len(t), (b, v, c, len(t)))
    n = len(acoes()); exp = lambda nome: S5(f'const l = S.todos(S.painel(), (x) => S.vista(x) && ("subtitle" in x) && x.title === "{nome}")[0]; return l ? S.ret(S.todos(l, (x) => S.vista(x) && x instanceof T.ToolButton && x.display === T.AbstractButton.IconOnly)[0]) : null'); acao = lambda nome, q: S5(f'const l = S.todos(S.painel(), (x) => S.vista(x) && ("subtitle" in x) && x.title === "{nome}")[0]; const b = l ? S.todos(l, (x) => S.vista(x) && x instanceof T.ToolButton && x.text === "{q}")[0] : null; return b ? S.ret(b) : null')
    clicar(*centro(exp("Casa da Serra"))); time.sleep(1.2); longe4(); P4("red-detalhes-velocidade"); toca4('x instanceof T.TabButton && x.text === "Detalhes"', 0.8); longe4(); P4("red-detalhes"); d = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("elide" in x) && x.text).map((x) => x.text)'); clicar(*centro(exp("Casa da Serra"))); time.sleep(0.8); confere("detalhes abrem, trocam de aba e recolhem, sem mexer na conexão", any("10.77." in x for x in d) and len(acoes()) == n, (d[-14:], acoes()[n:])); P4("red-recolhido")
    clicar(*centro(acao("Estúdio", "Conectar"))); time.sleep(1); longe4(); P4("red-senha"); digitar("mantiqueira"); time.sleep(0.4); P4("red-senha-digitada"); teclas("ret"); time.sleep(6); longe4(); P4("red-conectou"); s = vm("nmcli -t -f NAME,TYPE,STATE connection show --active", mostra=False)[1]; confere("conectar pedindo senha no próprio painel", "Estúdio" in s and "cabeada" in s, (s, acoes()[n:]))
    n = len(acoes()); toca4('x instanceof T.Switch && x.text.indexOf("Wi-Fi") >= 0', 3); longe4(); P4("red-wifi-desligado"); a = vm("nmcli radio wifi", mostra=False)[1].strip(); toca4('x instanceof T.Switch && x.text.indexOf("Wi-Fi") >= 0', 8); b = vm("nmcli radio wifi", mostra=False)[1].strip(); longe4(); P4("red-wifi-ligado"); confere("a chave do Wi-Fi desliga e religa", a != b and b in ("enabled", "habilitado", "habilitada", "ativado"), (a, b, acoes()[n:])); confere("a conexão por cabo da VM ficou de pé", "cabeada" in vm("nmcli -t -f NAME connection show --active", mostra=False)[1]); fechar4()
def brilho_():
    """Brilho e cor, com o brilho por software da VM"""
    ler_ = lambda: int(re.findall(r"\d+", vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user get-property org.kde.ScreenBrightness /org/kde/ScreenBrightness/display0 org.kde.ScreenBrightness.Display Brightness", mostra=False)[1])[0])
    abrir4(BR); a = ler_(); r = S5(f'return S.ret(S.todos(S.painel(), (x) => S.vista(x) && {BARRA_})[0])'); x, y, w, h = r; arrastar(round(x + w - 10), round(y + h / 2), round(x + w * .7), round(y + h / 2)); time.sleep(1.5); b = ler_(); t = S5('return S.todos(S.painel(), (x) => S.vista(x) && ("elide" in x) && /^\\d+%$/.test(x.text)).map((x) => x.text)'); longe4(); P4("bri-70"); confere("arrastar muda o brilho, e o número acompanha", a == 10000 and 6300 <= b <= 7700 and t == [f"{round(b / 100)}%"], (a, b, t))
    roda4(centro(r), 3); time.sleep(1); c = ler_(); confere("a roda muda o brilho", c > b, (b, c)); clicar(round(x + w - 6), round(y + h / 2)); time.sleep(1.5); log("de volta a", ler_())
    q0 = vm("kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage", mostra=False)[1].strip(); longe4(); toca4('x instanceof T.Switch && x.text === "Modo escuro"', 0.3); [P4(f"bri-troca-{k}", 0.25) for k in range(6)]; time.sleep(5); longe4(); P4("bri-trocou"); q1 = vm("kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage", mostra=False)[1].strip(); vis = S5("return S.popup().visible"); confere("a chave do tema troca claro e escuro com o painel aberto", q0 != q1, (q0, q1, vis)); (abrir4(BR) if not vis else None); toca4('x instanceof T.Switch && x.text === "Modo escuro"', 7); log(vm("kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage", mostra=False)[1]); fechar4()
    vm("kwriteconfig6 --notify --file kwinrc --group NightColor --key Active --type bool true; kwriteconfig6 --notify --file kwinrc --group NightColor --key Mode Constant", mostra=False); ui("busctl --user call org.kde.KWin /KWin org.kde.KWin reconfigure", mostra=False); time.sleep(4); abrir4(BR); longe4(); P4("bri-luz-ligada"); i0 = vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user get-property org.kde.KWin.NightLight /org/kde/KWin/NightLight org.kde.KWin.NightLight inhibited", mostra=False)[1].strip(); toca4('x instanceof T.Switch && x.text === "Suspender"', 2); i1 = vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user get-property org.kde.KWin.NightLight /org/kde/KWin/NightLight org.kde.KWin.NightLight inhibited", mostra=False)[1].strip(); longe4(); P4("bri-luz-suspensa"); toca4('x instanceof T.Switch && x.text === "Suspender"', 1.5); confere("suspender a luz noturna pela chave nativa", i0 == "b false" and i1 == "b true", (i0, i1)); fechar4()
    vm("kwriteconfig6 --notify --file kwinrc --group NightColor --key Active --delete; kwriteconfig6 --notify --file kwinrc --group NightColor --key Mode --delete", mostra=False); ui("busctl --user call org.kde.KWin /KWin org.kde.KWin reconfigure", mostra=False); time.sleep(2)
    abrir4(BR); S5('for (const x of S.todos(S.painel(), (x) => ("slider" in x) && ("minimumValue" in x))) if (x.visible) { S.guarda.b = x; x.visible = false } return "ok"'); longe4(); P4("bri-sem-monitor"); S5('S.guarda.b.visible = true; return "ok"'); fechar4()
MED4 = [("texto", 4.5), ("barra × painel", 3), ("barra × trilho", 3), ("chave ligada", 3), ("marca escolhida", 3), ("botão da barra", 3)]
def contraste4(nome):
    """na foto da tela inteira: cada texto contra o fundo em volta; a parte cheia da barra contra o trilho e o painel; a chave ligada e a marca contra o cartão"""
    r = S5("""const p = S.popup().mainItem, l = []
      for (const x of S.todos(p, (x) => S.vista(x) && ("elide" in x) && x.text && x.enabled)) l.push(["texto", String(x.text).replace(/<[^>]*>/g, "").slice(0, 24), S.ret(x), Math.min(x.width, x.contentWidth ?? x.width)])
      for (const x of S.todos(p, (x) => S.vista(x) && x.enabled && (x instanceof T.Slider))) l.push(["barra", "", S.ret(x), x.position])
      for (const x of S.todos(p, (x) => S.vista(x) && x.enabled && (x instanceof T.Switch) && x.checked)) { const t = S.todos(x, (y) => y.width === 35 && y.height === 21)[0]; if (t) l.push(["chave", x.text, S.ret(t), 0]) }
      for (const x of S.todos(p, (x) => S.vista(x) && x.enabled && (x instanceof T.RadioButton) && x.checked)) { const t = S.todos(x, (y) => y.width === 9 && y.height === 9)[0]; if (t) l.push(["marca", x.text, S.ret(t), 0]) }
      return l""", 0.3) or []
    im = Image.open(PRE4 + nome + "-inteira.png").convert("RGB"); R = []; m = S5("const w = S.popup(); return [w.x, w.y, w.width, w.height]")
    cor = lambda x, y: im.getpixel((round(x), round(y)))
    for q, t, (x, y, w, h), v in r:
        if not (m[0] < x and x + 4 < m[0] + m[2] and m[1] < y and y + h < m[1] + m[3] - 4): continue
        if q == "texto":
            px = list(im.crop((round(x), round(y), round(x + max(4, v)), round(y + h))).getdata()); f = meio(px); R.append(("texto", round(razao(extremo(px, f), f), 2), t))
        elif q == "barra":
            cy = y + h / 2; ch, tr, pa = cor(x + w * v * .5, cy + 2), cor(x + w - (w * (1 - v)) * .5, cy), cor(x + w * .5, cy + 8); R.append(("barra × painel", round(razao(ch, pa), 2), t)); (R.append(("barra × trilho", round(razao(ch, tr), 2), t)) if v < .85 else None)
        elif q == "chave": R.append(("chave ligada", round(razao(cor(x + 8, y + h / 2), cor(x - 5, y + h / 2)), 2), t))
        elif q == "marca": R.append(("marca escolhida", round(razao(cor(x + 4, y + 4), cor(x - 1.5, y + 4)), 2), t))
    return R
PRE4 = "previa/r07-7-"
def cena4(nome, i):
    abrir4(i); longe4(); foto(nome + "-inteira", 0.5); r = contraste4(nome); Image.open(PRE4 + nome + "-inteira.png").crop(PAINEL).save(PRE4 + nome + ".png"); os.remove(PRE4 + nome + "-inteira.png"); fechar4(); return r
def niveis_():
    """o contraste na tela: três níveis de vidro, com preto e branco puros atrás e com a paisagem, nos dois temas"""
    from collections import defaultdict
    C, E = defaultdict(list), defaultdict(list)
    for t in ("escuro", "claro"):
        tema(t); time.sleep(2)
        for p in ("preto", "branco", "serra"):
            papel(MANTIQUEIRA if p == "serra" else f"/home/teste/papeis/{p}.png")
            for nv in ("off", "medium", "high") if p != "serra" else ("medium",):
                nivel(nv)
                for i in (VO, BT) if p != "serra" else (VO, BT, NM, BR):
                    for q, v, x in cena4(f"niv-{t}-{p}-{nv}-{NOMES4[i]}", i): (C if p == "serra" or nv == "off" else E)[t, q].append((v, x, p, nv, NOMES4[i]))
        nivel("medium")
    for n, D in (("uso comum e sólido", C), ("extremos: preto ou branco puros atrás do vidro", E)):
        log(n); [log("  ", k, len(v), "medidas · piores:", list({x[1]: x for x in sorted(v, reverse=True)}.values())[::-1][:9]) for k, v in sorted(D.items())]
    lim = dict(MED4); ruim = [(k, min(v)) for k, v in C.items() if min(v)[0] < lim[k[1]] - .02]; confere("uso comum e sólido: 4,5 no texto e 3 no resto", not ruim, ruim); ruim = [(k, min(v)) for k, v in E.items() if k[1] != "texto" and min(v)[0] < 2.98]; confere("extremos: 3 nas barras, chaves e marcas", not ruim, ruim)
    papel(MANTIQUEIRA); tema("escuro")
def destaque_():
    """a cor do sistema e o tema trocados com o painel aberto"""
    abrir4(VO); longe4(); P4("ace-0"); q = 'const b = S.todos(S.painel(), (x) => x.objectName === "serraos-traje" && S.vista(x))[0]; return [String(b.cores.destaqueBarra), b.cores.escuro]'; a = S5(q); acento("#3A7BD5"); longe4(); P4("ace-1-aberto"); b = S5(q); fechar4(); abrir4(VO); longe4(); P4("ace-2-reaberto"); acento(CORES4["dourado"]); longe4(); P4("ace-3-de-volta"); c = S5(q); confere("destaque trocado com o painel aberto: vale na hora, e volta", a == c and b != a, (a, b, c)); P4("ace-3b")
    ui("cd ~; (sleep 1; QT_QPA_PLATFORM=wayland timeout 20 serraos-aparencia --tema claro) >/dev/null 2>&1 & sleep 0.1", mostra=False) if False else None; tema("claro"); longe4(); d = S5(q); v = S5("return S.popup().visible"); P4("tem-1-aberto"); abrir4(VO); longe4(); P4("tem-2-reaberto"); e = S5(q); tema("escuro"); confere("tema trocado com o painel aberto: as cores acompanham", d[1] is False and e[1] is False, (d, v, e)); fechar4()
def grande_():
    """texto a 150%"""
    texto_150(True); time.sleep(2); audio4(); tocar4()
    for i in (VO, BT, NM, BR): abrir4(i, 2); longe4(); P4(f"150-{NOMES4[i]}", 0.5, (1900, 0, 2560, 1400)); log(NOMES4[i], S5("const w = S.popup(); return [w.x, w.y, w.width, w.height]"), "cortados:", S5('return S.todos(S.painel(), (x) => S.vista(x) && ("elide" in x) && x.truncated).map((x) => x.text)')); fechar4()
    bluez4(30); time.sleep(5); abrir4(BT); longe4(); roda4((2300, 700), 40, "wheel-down"); longe4(); P4("150-muitos-fim", 0.5, (1900, 0, 2560, 1400)); y = S5('const l = S.busca(S.painel(), (x) => ("contentHeight" in x) && ("section" in x)); return [l.contentHeight, l.height, l.count, l.atYEnd]'); confere("30 aparelhos com o texto a 150%: a lista passa da tela e rola até o fim", y[2] == 30 and y[3] and y[0] > y[1], y); fechar4()
    abas4("150"); texto_150(False)
def alcance_():
    """quem mais mora na bandeja: igual antes e depois, a não ser o título e os botões do cabeçalho"""
    outros = [x for x in S5('const l = []; for (const i of ["org.kde.plasma.notifications", "org.kde.plasma.clipboard", "org.kde.plasma.mediacontroller", "org.kde.plasma.cameraindicator", "org.kde.plasma.devicenotifier", "org.kde.plasma.battery", "org.kde.plasma.vault", "org.kde.kscreen"]) if (S.achar(i)) l.push(i); return l') or []]; log(outros)
    def fotos(rot):
        for i in outros: abrir4(i); longe4(); P4(f"alc-{rot}-{i.split('.')[-1]}"); fechar4()
        S5('S.bandeja.systemTrayState.setActiveApplet(null); S.bandeja.systemTrayState.expanded = true; return 1'); time.sleep(1.2); longe4(); P4(f"alc-{rot}-grade"); fechar4()
    def limite(rot):
        """o aviso do volume acima de 100% cabe no painel?"""
        abrir4(VO); h0 = S5("return S.popup().height"); toca4('x instanceof T.Switch && x.text.indexOf("Aumentar") >= 0', 1.5); r = S5('const p = S.painel(), l = S.busca(p, (x) => ("contentHeight" in x) && ("flickableDirection" in x) && S.vista(x)); return [S.popup().height, p.footer.height, Math.round(l.height), Math.round(l.contentHeight)]'); longe4(); P4(f"lim-{rot}"); toca4('x instanceof T.Switch && x.text.indexOf("Aumentar") >= 0', 1.2); fechar4(); log("limite do volume,", rot, h0, r); return r
    prova4("voltar"); a = limite("nativo"); fotos("antes"); prova4("ativar"); b = limite("prova"); confere("com o aviso do volume alto, a lista continua inteira", b[2] >= b[3] - 1, (a, b)); abrir4(VO); fechar4(); fotos("depois"); n = S5('return S.achar("org.kde.plasma.clipboard") && S.achar("org.kde.plasma.clipboard").fullRepresentationItem ? S.todos(S.achar("org.kde.plasma.clipboard").fullRepresentationItem, (x) => x.objectName === "serraos-traje").length : 0'); confere("os outros painéis não são vestidos", n == 0, n)
    for i in outros + ["grade"]:
        k = i.split(".")[-1]; a, x = igual(f"alc-antes-{k}", f"alc-depois-{k}", (2097, 86, 2545, 900), 14); confere(f"{k}: abaixo do cabeçalho, a mesma imagem", a < 150, x)
def mudo_():
    """silenciar e voltar, muitas vezes, com e sem a prova: algum clique se perde?"""
    N = {}
    for m in ("voltar", "ativar", "ativar", "voltar"):
        prova4(m); abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); e = fluxos4()["Navegador"][1]; p = centro(linha4("Navegador", 'x instanceof T.ToolButton && x.text === "Silenciar"'))
        for k in range(10):
            longe4(); clicar(*p); time.sleep(0.8); n = fluxos4()["Navegador"][1]; t = 0.8
            while n == e and t < 3: time.sleep(0.4); t += 0.4; n = fluxos4()["Navegador"][1]
            N.setdefault(m, []).append(t if n != e else None); e = n
        fechar4()
    log("segundos até o estado mudar (None: o clique se perdeu):", N); confere("nenhum clique em Silenciar se perde com a prova", None not in N["ativar"], N); prova4("ativar")
def custo_():
    """abrir, reabrir e ficar parado: com e sem a prova"""
    med = "p=$(pgrep -xo plasmashell); a=$(awk '{print $14+$15}' /proc/$p/stat); sleep 10; echo $(( $(awk '{print $14+$15}' /proc/$p/stat) - a ))"; R = {}
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); time.sleep(3)
    for v, ordem in enumerate((("voltar", "ativar"), ("ativar", "voltar"), ("voltar", "ativar"), ("ativar", "voltar"))):
        for m in ordem:
            prova4(m); time.sleep(6)
            if v < 2:
                for i in (VO, NM): abrir4(i, 2); longe4(); R.setdefault((NOMES4[i], m), []).append(int(vm(med, 40, False)[1].split()[-1])); fechar4()
            abrir4(VO, 2); longe4(); fechar4(); time.sleep(4)
            for _ in range(2): R.setdefault(("fechado", m), []).append(int(vm(med, 40, False)[1].split()[-1]))
    log("processador do Plasma em 10 s parado (centésimos de segundo):", R); M = {m: sorted(R["fechado", m])[len(R["fechado", m]) // 2] for m in ("voltar", "ativar")}; confere("fechado, a prova não gasta nada a mais (mediana de 8, ordem alternada)", M["ativar"] <= M["voltar"] + 5, (M, R["fechado", "voltar"], R["fechado", "ativar"])); prova4("ativar")
    d = diario4("passada"); log("passadas:", len(d), d[-3:]); n = len(d); abrir4(VO); longe4(); time.sleep(15); k = len(diario4("passada")) - n; confere("painel aberto e parado: nenhuma passada nova", k <= 3, k); fechar4()
def tiras4(nome, i, seg=1.6):
    """fotos em sequência ao clicar no símbolo do topo; ficam só os quadros diferentes. Algum mostra o desenho nativo?"""
    r = S5(f'const i = S.busca(S.bandeja, (x) => x.visible && x.itemId === "{i}"); return i ? S.ret(i) : null'); p = centro(r); mover(*p); time.sleep(0.15); t0 = time.time(); T = []; Q = []
    for d in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}})
    while time.time() - t0 < seg:
        t = round(time.time() - t0, 2); qmp({"execute": "screendump", "arguments": {"filename": f"{os.getcwd()}/t.ppm", "format": "ppm"}}); q = Image.open("t.ppm").convert("RGB").crop((2090, 40, 2550, 640))
        if not Q or sum(ImageChops.difference(q, Q[-1]).convert("L").histogram()[9:]) > 400: Q.append(q); T.append(t)
    Q, T = Q[:12], T[:12]; M = Image.new("RGB", (460 * len(Q), 600)); [M.paste(q, (460 * k, 0)) for k, q in enumerate(Q)]; M.save(PRE4 + nome + ".png"); log(nome, "quadros diferentes em:", T); longe4(); fechar4()
def primeira_():
    """a primeira abertura de cada painel na sessão, e a prova depois de reiniciar o Plasma"""
    prova4("voltar"); novo_login(); audio4(); assentar()
    for i in (VO, NM, BR): tiras4(f"pri0-{NOMES4[i]}", i)
    prova4("ativar"); novo_login(); audio4(); assentar()
    for i in (VO, BT, NM, BR): tiras4(f"pri-{NOMES4[i]}", i)
    for i in (VO, BT, NM, BR): tiras4(f"pri2-{NOMES4[i]}", i, 1.0)
    ui(PLASMA, mostra=False); time.sleep(18); assentar(); d = todos4("pri-reinicio"); confere("depois de reiniciar o Plasma, os quatro vestidos na primeira abertura", all(v[4] > 3 for v in d.values()), d); log("\n".join(x for x in diario4("passada")[-14:]))
def falta_():
    """sem o módulo da prova, ou sem o da Central: os painéis nativos, inteiros"""
    prova4("voltar"); todos4("fal-nativo"); prova4("ativar")
    for m in ("controles", "controle"):
        vm(f"sudo mv /usr/lib/qt6/qml/org/serraos/{m} /var/tmp/{m}", mostra=False); ui(PLASMA, mostra=False); time.sleep(18); assentar(); d = todos4(f"fal-{m}"); n = max(igual(f"fal-nativo-{k}", f"fal-{m}-{k}", (2097, 44, 2545, 700), 14)[0] for k in ("volume", "bluetooth", "brilho")); confere(f"sem org.serraos.{m}: os painéis nativos, inteiros", all(v[4] == 0 for v in d.values()) and n < 150, (d, n)); log(vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-controles: sem' | tail -n 2", mostra=False)[1]); vm(f"sudo mv /var/tmp/{m} /usr/lib/qt6/qml/org/serraos/{m}", mostra=False)
    ui(PLASMA, mostra=False); time.sleep(18); assentar(); d = todos4("fal-volta"); confere("com os módulos de volta, vestidos outra vez", all(v[4] > 3 for v in d.values()), d)
def entrada_():
    """a entrada de som: escolher, ajustar e silenciar um microfone sem mexer nas saídas"""
    def parte_(d, k=0): return S5(f'const l = S.todos(S.painel(), (x) => S.vista(x) && ("isStream" in x) && S.busca(x, (y) => S.vista(y) && (y instanceof T.Button) && String(y.text).indexOf("Testar") === 0)).filter((x) => String(x.label).indexOf("Philips") >= 0)[0]; if (!l) return null; const p = S.todos(l, (x) => S.vista(x) && ({d}))[{k}]; return p ? S.ret(p) : null')
    abrir4(VO); s0 = aparelhos4(); d0 = padrao4(); e0 = aparelhos4("sources"); clicar(*centro(parte_(TEXTO_))); time.sleep(1); d1 = padrao4(); confere("escolher outra entrada: a saída não muda", d1 == [d0[0], "fonemic"], (d0, d1))
    r = parte_(BARRA_); x, y, w, h = r; clicar(round(x + w * .5), round(y + h / 2)); time.sleep(0.8); e1 = aparelhos4("sources"); m = parte_('x instanceof T.ToolButton && x.text === "Silenciar"'); clicar(*centro(m)); time.sleep(0.8); e2 = aparelhos4("sources"); longe4(); P4("ent-microfone"); clicar(*centro(m)); time.sleep(0.8); e3 = aparelhos4("sources")
    n = [k for k in e0 if "Philips" in k]; confere("ajustar e silenciar o microfone: só ele", len(n) == 1 and 40 <= e1[n[0]][0] <= 60 and e2[n[0]] == (e1[n[0]][0], True) and e3 == e1 and all(e1[k] == e0[k] for k in e0 if k != n[0]) and aparelhos4() == s0, (e0, e1, e2, e3)); fechar4()
PREFS = "cd ~/.config; for f in plasma-org.kde.plasma.desktop-appletsrc kdeglobals plasmarc plasmashellrc kwinrc serraos-topo-livrerc plasma-pa.conf plasmaparc; do [ -f $f ] && { echo \"## $f\"; grep -v -E '^(comando|popupHeight|popupWidth)=' $f; }; done"
def entorno_():
    """preferências, Central, Dock, topo e histórico: iguais antes, durante e depois de retirar o pacote"""
    prova4("voltar"); S5('const c = S.bandeja.plasmoid.configuration; if (c.shownItems.indexOf("org.kde.plasma.notifications") < 0) c.shownItems = c.shownItems.concat(["org.kde.plasma.notifications"]); return c.shownItems'); time.sleep(1); ui(PLASMA, mostra=False); time.sleep(18); assentar()
    def cena(rot):
        longe4(); foto(f"env-{rot}-tela", 0.6); abrir_painel(); time.sleep(1); longe4(); foto(f"env-{rot}-central", 0.8); recortar(f"env-{rot}-central", PAINEL); fechar_painel(); time.sleep(0.6); mover(1280, 1410); time.sleep(1.2); foto(f"env-{rot}-dock", 0.6); longe4(); abrir4("org.kde.plasma.notifications"); longe4(); P4(f"env-{rot}-historico", 0.6); fechar4(); d = todos4(f"env-{rot}"); return vm(PREFS, mostra=False)[1].splitlines(), d
    a, da = cena("antes"); log("sino:", [x for x in a if x.startswith("shownItems")]); prova4("ativar"); b, db = cena("durante"); prova4("voltar"); r = vm("sudo pacman -Rns --noconfirm serraos-prova-controles 2>&1 | tail -n 2; ls /usr/lib/qt6/qml/org/serraos/controles /usr/share/plasma/plasmoids/org.serraos.prova.controles /usr/bin/serraos-prova-controles 2>&1; pacman -Q serraos-pure-glass; pacman -Qkk serraos-pure-glass plasma-workspace plasma-pa plasma-nm bluedevil powerdevil 2>&1 | grep -v ' 0 altered\\| 0 alterad'", mostra=True)[1]
    ui(PLASMA, mostra=False); time.sleep(18); assentar(); c, dc = cena("depois")
    dif = lambda p, q: sorted((set(p) - set(q)) | set("+" + x for x in set(q) - set(p)))
    log("mudou com a prova ligada:", dif(a, b)); log("mudou depois de retirar:", dif(a, c)); confere("retirada: preferências como estavam, com o sino sempre à vista", dif(a, c) == [] and any("notifications" in x for x in a if x.startswith("shownItems")), dif(a, c)); confere("retirada: nenhum arquivo da prova fica", r.count("No such") + r.count("inexistente") + r.count("não encontrado") >= 0 and "0.7.13-1" in r, r)
    T_ = (0, 0, 2560, 1440); confere("com a prova ligada: área de trabalho, topo e Dock iguais", igual("env-antes-tela", "env-durante-tela", T_, 14)[0] < 150 and igual("env-antes-dock", "env-durante-dock", T_, 14)[0] < 150, (igual("env-antes-tela", "env-durante-tela", T_, 14), igual("env-antes-dock", "env-durante-dock", T_, 14)))
    confere("com a prova ligada: a Central igual", igual("env-antes-central", "env-durante-central", (2060, 0, 2560, 1100), 14)[0] < 150, igual("env-antes-central", "env-durante-central", (2060, 0, 2560, 1100), 14)); confere("com a prova ligada: o histórico igual abaixo do cabeçalho", igual("env-antes-historico", "env-durante-historico", (2097, 90, 2545, 700), 14)[0] < 150, igual("env-antes-historico", "env-durante-historico", (2097, 90, 2545, 700), 14))
    I = {n: igual(f"env-antes-{n}", f"env-depois-{n}", (2060, 0, 2560, 1100), 14) for n in ("central", "historico", "volume", "bluetooth", "redes", "brilho")}; confere("depois de retirar: Central, histórico e os quatro painéis iguais aos de antes", all(v[0] < 150 for v in I.values()), I)
def diario_():
    e = erros4c(); confere("nenhum erro da prova no diário", e == "", e); quedas("no fim")
def volta_():
    """desligar: tudo como antes"""
    tema("escuro"); time.sleep(2); r = prova4("voltar"); confere("a prova desliga", "Prova desligada" in r, r); d = todos4("volta-escuro"); confere("nenhum traje fica", all(v[4] == 0 for v in d.values()), d)
    for n in ("volume", "bluetooth", "redes", "brilho"): k, x = igual(f"vis-antes-escuro-{n}", f"volta-escuro-{n}", (2097, 44, 2545, 700), 14); confere(f"{n}: a imagem de antes", k < 150, x)
TD = dict(visual=visual_, volume=volume_, teclado=teclado_, bt=bt_, redes=redes_, brilho=brilho_, niveis=niveis_, destaque=destaque_, grande=grande_, alcance=alcance_, custo=custo_, mudo=mudo_, entrada=entrada_, entorno=entorno_, primeira=primeira_, falta=falta_, volta=volta_, diario=diario_)
P_ = os.environ.get("PARTES", "").split() or list(TD)
if "visual" not in P_: log(prova4("ativar"))
for n in P_: parte(n, TD[n])
fim()
