#!/usr/bin/env python3
"""Piloto 04, rodada 2: a candidata 0.7.14-1, com os controles da bandeja no Pure Glass, atualizada sobre a 0.7.13-1. Só na VM. PARTES escolhe os trechos."""
import os
AQ_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ_, "base4.py")).read(), os.path.join(AQ_, "base4.py"), "exec"))
P_ = os.environ.get("PARTES", "").split(); cenario4("integra" not in P_)
def todos4(rot, ordem=(VO, BT, NM, BR)):
    M = {}
    for i in ordem:
        abrir4(i); longe4(); P4(f"{rot}-{NOMES4[i]}", 0.6); M[NOMES4[i]] = S5("const w = S.popup(), p = S.painel(); return [w.x, w.y, w.width, w.height, S.todos(p, (x) => x.objectName === 'serraos-traje').length]"); fechar4()
    log(rot, M); return M
def abas4(rot): abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); longe4(); P4(f"{rot}-volume-aplicativos", 0.4); toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 0.8); fechar4()
def visual_():
    """os quatro painéis antes e depois, nos dois temas"""
    A = {}; prova4("voltar")
    for t in ("escuro", "claro"): tema(t); time.sleep(3); A[t] = todos4(f"vis-antes-{t}"); abas4(f"vis-antes-{t}")
    r = prova4("ativar"); confere("controles ativar", "são os do SerraOS" in r, r)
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
    clicar(*centro(acao("Estúdio", "Conectar"))); time.sleep(1); longe4(); P4("red-senha"); digitar("pinhao-da-serra"); time.sleep(0.4); P4("red-senha-digitada"); teclas("ret"); time.sleep(12); longe4(); P4("red-conectou"); s = vm("nmcli -t -f NAME,TYPE,STATE connection show --active; ip -4 -br addr show wlan0", mostra=False)[1]; confere("conectar com senha no próprio painel, até receber endereço, sem perder o cabo", "Estúdio:802-11-wireless:activated" in s and "10.78.0." in s and "cabeada" in s and len(acoes()[n:]) == 1, (s, acoes()[n:])); confere("a senha não aparece em registro nenhum", vm("journalctl -b --no-pager -o cat | grep -v COMMAND | grep pinhao-da | cut -c1-90; journalctl --user -b --no-pager -o cat | grep -v COMMAND | grep -c pinhao-da", mostra=False)[1].split()[-1] == "0")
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
      for (const x of S.todos(p, (x) => S.vista(x) && (("elide" in x) || ("selectByMouse" in x && !(x instanceof T.TextField))) && x.text && x.enabled)) l.push(["texto", String(x.text).replace(/<[^>]*>/g, "").slice(0, 24), S.ret(x), Math.min(x.width, x.contentWidth ?? x.width)])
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
    for t in os.environ.get("TEMA", "").split() or ("escuro", "claro"):
        tema(t); time.sleep(2)
        for p in ("preto", "branco", "serra"):
            papel(MANTIQUEIRA if p == "serra" else f"/home/teste/papeis/{p}.png")
            for nv in ("off", "medium", "high") if p != "serra" else ("medium",):
                nivel(nv)
                for i in (VO, BT, NM, BR):
                    for q, v, x in cena4(f"niv-{t}-{p}-{nv}-{NOMES4[i]}", i): (C if p == "serra" or nv == "off" else E)[t, q].append((v, x, p, nv, NOMES4[i]))
        nivel("medium")
    for n, D in (("uso comum e sólido", C), ("extremos: preto ou branco puros atrás do vidro", E)):
        log(n); [log("  ", k, len(v), "medidas · piores:", list({x[1]: x for x in sorted(v, reverse=True)}.values())[::-1][:9]) for k, v in sorted(D.items())]
    lim = dict(MED4); ruim = [(k, min(v)) for k, v in C.items() if min(v)[0] < lim[k[1]] - .02]; confere("uso comum e sólido: 4,5 no texto e 3 no resto", not ruim, ruim); ruim = [(k, min(v)) for k, v in E.items() if k[1] != "texto" and min(v)[0] < 2.98]; confere("extremos: 3 nas barras, chaves e marcas", not ruim, ruim); ruim = sorted({x[1]: (x[0],) + x[2:] for x in sorted((x for k, v in E.items() if k[1] == "texto" for x in v if x[0] < 4.48), reverse=True)}.items(), key=lambda x: x[1]); confere("extremos: 4,5 também nos textos", not ruim, ruim)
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
    ui("serraos-pure-glass listas voltar; serraos-pure-glass aparelhos voltar", mostra=False); time.sleep(1.5)      # os dois do Piloto 05 e os três do 06 têm ensaio próprio
    outros = [x for x in S5('const l = []; for (const i of ["org.kde.plasma.notifications", "org.kde.plasma.clipboard", "org.kde.plasma.mediacontroller", "org.kde.plasma.devicenotifier", "org.kde.plasma.battery", "org.kde.plasma.vault", "org.kde.kscreen"]) if (S.achar(i)) l.push(i); return l') or []]; log(outros)
    def fotos(rot):
        A = {}
        for i in outros: abrir4(i); longe4(); A[i] = S5("return S.popup().visible && S.painel() !== null"); P4(f"alc-{rot}-{i.split('.')[-1]}"); fechar4()
        log(rot, A); outros[:] = [i for i in outros if A[i]]; confere(f"{rot}: painéis de verdade à vista", len(outros) >= 6, [i for i in A if not A[i]])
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
    abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 1.2); s0 = aparelhos4(); d0 = padrao4(); e0 = aparelhos4("sources"); clicar(*centro(parte_(TEXTO_))); time.sleep(1); d1 = padrao4(); confere("escolher outra entrada: a saída não muda", d1 == [d0[0], "fonemic"], (d0, d1))
    r = parte_(BARRA_); x, y, w, h = r; clicar(round(x + w * .5), round(y + h / 2)); time.sleep(0.8); e1 = aparelhos4("sources"); m = parte_('x instanceof T.ToolButton && x.text === "Silenciar"'); clicar(*centro(m)); time.sleep(0.8); e2 = aparelhos4("sources"); longe4(); P4("ent-microfone"); clicar(*centro(m)); time.sleep(0.8); e3 = aparelhos4("sources")
    n = [k for k in e0 if "Philips" in k]; confere("ajustar e silenciar o microfone: só ele", len(n) == 1 and 40 <= e1[n[0]][0] <= 60 and e2[n[0]] == (e1[n[0]][0], True) and e3 == e1 and all(e1[k] == e0[k] for k in e0 if k != n[0]) and aparelhos4() == s0, (e0, e1, e2, e3)); fechar4()
PREFS = "cd ~/.config; for f in plasma-org.kde.plasma.desktop-appletsrc kdeglobals plasmarc plasmashellrc kwinrc serraos-topo-livrerc plasma-pa.conf plasmaparc; do [ -f $f ] && { echo \"## $f\"; grep -v -E '^(comando|popupHeight|popupWidth)=' $f; }; done"
def critico_():
    """a primeira cena: o pior caso de leitura, com o aviso aberto e um cabeçalho de fora dos quatro"""
    papel("/home/teste/papeis/branco.png"); T = []
    for nv in ("high", "medium"):
        nivel(nv); [T.append((v, x, q, NOMES4[i], nv)) for i in (VO, BT, NM, BR) for q, v, x in cena4(f"cri-{nv}-{NOMES4[i]}", i)]
        abrir4(VO); aumentar4(); longe4(); foto(f"cri-{nv}-aviso-inteira", 0.6); [T.append((v, x, q, "aviso", nv)) for q, v, x in contraste4(f"cri-{nv}-aviso")]; Image.open(PRE4 + f"cri-{nv}-aviso-inteira.png").crop(PAINEL).save(PRE4 + f"cri-{nv}-aviso.png"); aumentar4(); fechar4()
        abrir4("org.kde.plasma.clipboard"); longe4(); foto(f"cri-{nv}-transf-inteira", 0.6); [T.append((v, x, q, "transferência", nv)) for q, v, x in contraste4(f"cri-{nv}-transf")]; Image.open(PRE4 + f"cri-{nv}-transf-inteira.png").crop(PAINEL).save(PRE4 + f"cri-{nv}-transf.png"); fechar4()
    for k in sorted(T)[:40]: log("  ", k)
    ruim = [k for k in sorted(T) if k[0] < (4.48 if k[2] == "texto" else 2.98) and k[3] != "transferência"]; confere("escuro sobre branco puro, Alto e Médio: 4,5 nos textos e 3 no resto", not ruim, ruim); nivel("medium"); papel(MANTIQUEIRA)
AUM_ = 'x instanceof T.Switch && x.text.indexOf("Aumentar") >= 0'
AVISO_ = '("showCloseButton" in x)'
def aumentar4(): return toca4(AUM_, 1.6)
def aviso4():
    """o aviso, a chave e a lista: onde estão, e se cabem no painel"""
    return S5("""const p = S.painel(), w = S.popup(), m = S.busca(p, (x) => ("showCloseButton" in x)), c = S.busca(p, (x) => x instanceof T.Switch && x.text.indexOf("Aumentar") >= 0), l = S.busca(p, (x) => ("contentHeight" in x) && ("flickableDirection" in x) && S.vista(x))
      return {janela: [w.x, w.y, w.width, w.height], aviso: m && m.visible ? S.ret(m) : null, texto: m ? m.text : "", chave: S.ret(c), rodape: Math.round(p.footer.height), lista: [Math.round(l.height), Math.round(l.contentHeight)], fundo: m ? m.background.opacity : -1, trajes: m ? S.todos(m, (x) => x.objectName === "serraos-traje").length : 0}""")
def aviso_():
    """o aviso de volume aumentado: abrir, fechar, reabrir; texto normal e a 150%; e com a altura no limite"""
    def dentro(a): j = a["janela"]; return all(r is None or (r[1] >= j[1] and r[1] + r[3] <= j[1] + j[3]) for r in (a["aviso"], a["chave"]))
    def volta(rot):
        abrir4(VO, 2); a0 = aviso4(); s0 = (aparelhos4(), aparelhos4("sources"), padrao4()); aumentar4(); a1 = aviso4(); longe4(); P4(f"avi-{rot}-aberto", 0.5); q = onde4('x instanceof T.ToolButton', 'S.busca(S.painel(), (x) => ("showCloseButton" in x))'); mover(*q); time.sleep(0.6); P4(f"avi-{rot}-fechar", 0.2); clicar(*q); time.sleep(1.2); a2 = aviso4(); longe4(); P4(f"avi-{rot}-fechado", 0.4); aumentar4(); aumentar4(); a3 = aviso4(); fechar4(); abrir4(VO, 2); a4 = aviso4(); aumentar4(); a5 = aviso4(); s1 = (aparelhos4(), aparelhos4("sources"), padrao4()); fechar4()
        log(rot, a0, a1, a2, a3, a4, a5); confere(f"{rot}: o aviso aparece vestido, inteiro no painel, com a chave", a0["aviso"] is None and a1["aviso"] is not None and a1["fundo"] == 0 and a1["trajes"] >= 2 and dentro(a1) and "alto-falantes" in a1["texto"], a1)
        confere(f"{rot}: a lista continua inteira com o aviso, ou rola", a1["lista"][0] >= a1["lista"][1] - 1 or a1["janela"][1] + a1["janela"][3] > 1340, a1["lista"]); confere(f"{rot}: o × fecha só o aviso; desligar e religar o traz de volta", a2["aviso"] is None and a2["chave"] is not None and a2["janela"][3] < a1["janela"][3] and a3["aviso"] == a1["aviso"], (a2, a3)); confere(f"{rot}: desligado, volta à altura de antes, e os níveis não mudaram", a5["janela"][3] == a0["janela"][3] and s1 == s0, (a5["janela"], a0["janela"], s0, s1))
    volta("100"); prova4("voltar"); abrir4(VO, 2); aumentar4(); n = aviso4(); longe4(); P4("avi-nativo", 0.5); aumentar4(); fechar4(); confere("com os controles do Plasma, o aviso é o nativo e o painel também cresce", n["fundo"] == 1 and n["trajes"] == 0 and n["lista"][0] >= n["lista"][1] - 1, n); prova4("ativar")
    tema("claro"); abrir4(VO, 2); aumentar4(); longe4(); P4("avi-claro", 0.5); aumentar4(); fechar4(); tema("escuro")
    texto_150(True); time.sleep(2); audio4(); volta("150"); vm("for k in 1 2 3 4 5 6 7 8; do pactl load-module module-null-sink sink_name=x$k \"sink_properties='device.description=\\\"Saída de teste $k\\\" node.virtual=false'\"; done | tail -n 1", mostra=False); time.sleep(1.5); volta("150-cheio"); abrir4(VO, 2); aumentar4(); roda4((2300, 500), 60, "wheel-down"); a = aviso4(); longe4(); P4("avi-150-cheio-fim", 0.5, (1900, 0, 2560, 1440)); y = S5('const l = S.busca(S.painel(), (x) => ("contentHeight" in x) && ("flickableDirection" in x) && S.vista(x)); return [Math.round(l.contentY + l.height), Math.round(l.contentHeight + (l.bottomMargin || 0)), l.atYEnd]'); confere("no limite da tela: aviso e chave à vista, e a lista rola até o fim", y[2] and dentro(a) and a["lista"][0] < a["lista"][1], (y, a)); aumentar4(); fechar4(); texto_150(False); audio4()
def vivo_():
    """a linha do nível ao vivo: a leitura é a do Plasma, e com o painel fechado ninguém ouve nada"""
    esc = lambda: len([l for l in vm("pactl list short source-outputs", mostra=False)[1].splitlines() if l.strip()]); R = {}
    for m in ("voltar", "ativar"):
        prova4(m); time.sleep(2); f0 = esc(); abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); a = esc(); toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 1); d = esc(); fechar4(); time.sleep(2); R[m] = (f0, a, d, esc())
    confere("mesmo número de leituras do som que o Plasma, abertas e fechadas", R["voltar"] == R["ativar"], R)
    abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); q = 'const l = S.todos(S.painel(), (x) => S.vista(x) && ("isStream" in x) && String(x.label).indexOf("Navegador") >= 0)[0]; const b = S.todos(l, (x) => x instanceof T.Slider)[0], t = S.todos(b, (x) => x.objectName === "serraos-traje")[0], c = S.todos(t, (x) => x.height === 2)[0]; return [c ? c.visible : null, c ? Math.round(c.width) : 0, Math.round(b.position * 100), b.volume]'
    L = [S5(q) for _ in range(6)]; longe4(); P4("viv-tocando"); m = centro(linha4("Navegador", 'x instanceof T.ToolButton && x.text === "Silenciar"')); clicar(*m); time.sleep(1.5); longe4(); M = [S5(q) for _ in range(3)]; P4("viv-mudo"); clicar(*m); time.sleep(1); e = fluxos4(); confere("tocando: a linha acompanha e o valor não se mexe; em mudo: o valor fica guardado", any(x[0] and x[1] > 0 for x in L) and len({x[2] for x in L + M}) == 1 and e["Navegador"][1] is False, (L, M, e)); fechar4()
def janela_():
    """a mesma janela para todos: um painel curto, o Volume com aviso, Notificações, Área de transferência e a grade, várias vezes"""
    AT = "org.kde.plasma.clipboard"; NO = "org.kde.plasma.notifications"; MED = {}
    est = lambda: S5("""const w = S.popup(), c = w.mainItem.plasmoidContainer.parent.children[0], t = S.busca(c, (x) => ("level" in x) && ("elide" in x)); const b = S.todos(c, (x) => S.vista(x) && x instanceof T.ToolButton).map((x) => [String(x.text), S.ret(x)]); return {j: [w.x, w.y, w.width, w.height], t: t ? [t.text, t.font.weight] : null, b: b, soltos: S.todos(w.mainItem, (x) => x.objectName === "serraos-traje" && x.enabled).length}""")
    def passa(k):
        for nome, i in (("bluetooth", BT), ("aviso", VO), ("notificacoes", NO), ("transferencia", AT), ("grade", None), ("volume", VO)):
            if i is None: S5('S.bandeja.systemTrayState.setActiveApplet(null); S.bandeja.systemTrayState.expanded = true; return 1'); time.sleep(1)
            else: abrir4(i, 1.2)
            if nome == "aviso": aumentar4()
            longe4(); e = est(); MED.setdefault(nome, []).append((e["j"], e["t"], [x[0] for x in e["b"]], e["soltos"])); P4(f"jan-{k}-{nome}", 0.4)
            if nome == "aviso": aumentar4()
    for k in range(3): passa(k)
    fechar4(); [log(n, v) for n, v in MED.items()]; confere("mesma altura, título e botões nas três voltas", all(all(x == v[0] for x in v) for v in MED.values()), MED); confere("mesmo canto e mesma largura em todos; título com o peso da Central", len({(v[0][0][0], v[0][0][1], v[0][0][2]) for v in MED.values()}) == 1 and all(v[0][1] and v[0][1][1] == 625 for v in MED.values()), MED); confere("nenhum desenho recebe clique ou foco", all(x[3] == 0 for v in MED.values() for x in v))
    abrir4(BT); longe4(); b = est()["b"]; clicar(*centro(b[0][1])); time.sleep(1); g = S5("return [S.popup().visible, S.bandeja.systemTrayState.activeApplet === null]"); confere("a seta volta à grade", g == [True, True], (b[0], g)); abrir4(BT); longe4(); fx = [x for x in est()["b"] if "ixar" in x[0] or "anter" in x[0]] or est()["b"][-1:]; clicar(*centro(fx[-1][1])); time.sleep(0.6); longe4(); P4("jan-fixado"); clicar(900, 700); time.sleep(1); v1 = S5("return S.popup().visible"); clicar(*centro(fx[-1][1])); time.sleep(0.6); clicar(900, 700); time.sleep(1); v2 = S5("return S.popup().visible"); confere("fixar segura o painel aberto; soltar deixa fechar com um clique fora", v1 is True and v2 is False, (fx, v1, v2))
    inib = lambda: vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited", mostra=False)[1].strip()
    abrir4(NO); longe4(); i0 = inib(); p = onde4('x instanceof T.Switch || x instanceof T.CheckBox'); log("não perturbe:", i0, p); clicar(*p); time.sleep(0.8); P4("jan-nao-perturbe-menu", 0.1); teclas("up", "ret"); time.sleep(1.5); i1 = inib(); longe4(); P4("jan-nao-perturbe"); clicar(*p); time.sleep(1.5); i2 = inib(); fechar4(); confere("a chave de Não perturbe do histórico liga e desliga", i0 == "b false" and i1 == "b true" and i2 == "b false", (i0, i1, i2))
    abrir4(BT); teclas("down"); time.sleep(0.4); f = foco4(); teclas("esc"); time.sleep(0.8); confere("teclado: a seta entra na lista e Esc fecha o painel", f is not None and S5("return S.popup().visible") is False, f)
def quadros_():
    """Redes aberto: quem pede tantos quadros, e em que parte do Plasma o tempo é gasto"""
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null; systemd-run --user --collect -q --unit=trafego bash -c 'while true; do ping -q -i 0.05 -s 900 10.0.2.2 >/dev/null; done'", mostra=False)
    liga = 'const w = S.popup(); if (!S.guarda.q) { S.guarda.q = {n: 0}; w.frameSwapped.connect(() => { S.guarda.q.n++ }) } S.guarda.q.n = 0; return 0'
    def q(t=3): S5(liga); time.sleep(t); return round(S5("return S.guarda.q.n") / t, 1)
    fios = "p=$(pgrep -xo plasmashell); f() { for t in /proc/$p/task/*; do echo \"$(sed 's/[0-9:]*$//;s/ /_/g' $t/comm) $(awk '{print $(NF-38)+$(NF-37)}' $t/stat)\"; done; }; f > /tmp/fa; sleep 20; f > /tmp/fb; cat /tmp/fa | awk '{a[$1]-=$2} END{for(k in a) print k, a[k]}' > /tmp/fc; cat /tmp/fb | awk '{a[$1]+=$2} END{for(k in a) print k, a[k]}' >> /tmp/fc; awk '{a[$1]+=$2} END{for(k in a) if (a[k]>3) print k\"=\"a[k]}' /tmp/fc | tr '\\n' ' '"
    for m in ("ativar", "voltar", "voltar", "ativar", "ativar", "voltar"):
        mover(900, 600); longe4(); prova4(m); time.sleep(4); abrir4(NM, 3); longe4(); a = q(); log(m, "quadros por segundo", a, "· tempo por parte do Plasma em 20 s (cs):", vm(fios, 60, False)[1].strip()); fechar4()
    prova4("voltar"); abrir4(NM, 3); longe4(); log("nativo, com a busca em foco:", q(), "quadros por segundo"); S5("const i = S.popup().activeFocusItem; if (i) i.focus = false; return 1"); log("sem foco no campo:", q())
    # desce até a peça que, escondida, faz os quadros pararem
    S5('S.guarda.onde = S.popup().mainItem; return 1')
    for k in range(24):
        n = S5('return S.guarda.onde.children.length'); achou = None; base = q(2)
        if base < 4: log("parou de pedir quadros:", base); break
        for j in range(n or 0):
            if not S5(f'const c = S.guarda.onde.children[{j}]; if (!c || !c.visible || !(c.width > 0)) return false; S.guarda.v = c; S.guarda.p = c.parent; c.opacity = 0; c.visible = false; return true'): continue
            v = q(1.5); S5('S.guarda.v.visible = true; S.guarda.v.opacity = 1; return 1')
            if v < base * .4: achou = j; break
        if achou is None: break
        log(" " * k, S5(f'const c = S.guarda.onde.children[{achou}]; S.guarda.onde = c; return S.classe(c) + " " + S.ret(c).join() + " " + ["text", "source", "running", "objectName"].map((p) => p in c ? p + "=" + String(c[p]).slice(0, 60) : "").join(" ")'))
    log("fica em:", S5('return S.arvore(S.guarda.onde, 6)')); fechar4(); ui(PLASMA, mostra=False); time.sleep(18); assentar(); vm("systemctl --user stop trafego", mostra=False); prova4("ativar"); confere("levantamento feito", True)
def zero_():
    """nível zero e mudo são coisas diferentes; e o × do aviso pelo teclado"""
    tocar4(); n = vm("pactl list sink-inputs short | head -n 1 | cut -f1", mostra=False)[1].strip(); abrir4(VO); toca4('x instanceof T.TabButton && x.text === "Aplicativos"', 1.2); q = lambda: S5('const l = S.todos(S.painel(), (x) => S.vista(x) && (x instanceof T.Slider)); return l.map((x) => [Math.round(x.position * 100), x.opacity, x.muted])')
    a = q(); vm(f"pactl set-sink-input-volume {n} 0%", mostra=False); time.sleep(1); b = q(); longe4(); P4("zer-zero"); vm(f"pactl set-sink-input-volume {n} 60%; pactl set-sink-input-mute {n} 1", mostra=False); time.sleep(1); c = q(); P4("zer-mudo"); vm(f"pactl set-sink-input-mute {n} 0; pactl set-sink-input-volume {n} 100%", mostra=False); time.sleep(1); log(a, b, c); confere("zero: barra vazia e inteira; mudo: esmaecida, com o nível guardado", any(x[0] == 0 and x[1] == 1 for x in b) and any(x[0] == 60 and x[1] < 1 for x in c), (b, c))
    toca4('x instanceof T.TabButton && x.text === "Dispositivos"', 1); aumentar4(); longe4(); S5('const m = S.busca(S.painel(), (x) => ("showCloseButton" in x)); S.busca(m, (x) => x instanceof T.ToolButton).forceActiveFocus(Qt.TabFocusReason); return 1'); time.sleep(0.5); f = foco4(); P4("zer-foco-fechar"); teclas("spc"); time.sleep(1); g = aviso4(); confere("o × do aviso pelo teclado: anel à vista, e Espaço fecha", f is not None and f[3] is True and g["aviso"] is None, (f, g["aviso"])); aumentar4(); fechar4()
def rede_():
    """Redes aberto, com a mesma troca de dados: onde está o custo"""
    med = "p=$(pgrep -xo plasmashell); k=$(pgrep -xo kwin_wayland); l() { awk '{print $14+$15}' /proc/$1/stat; }; a=$(l $p); b=$(l $k); sleep 20; echo $(( $(l $p) - a )) $(( $(l $k) - b ))"; vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null; systemd-run --user --collect -q --unit=trafego bash -c 'while true; do ping -q -i 0.05 -s 900 10.0.2.2 >/dev/null; done'", mostra=False); R = {}
    conta = 'const w = S.popup(); if (!S.guarda.q) { S.guarda.q = {n: 0}; w.frameSwapped.connect(() => { S.guarda.q.n++ }) } const v = S.guarda.q.n; S.guarda.q.n = 0; return v'
    for k_, m in enumerate(("ativar", "voltar", "voltar", "ativar", "ativar", "voltar", "ativar", "voltar", "voltar", "ativar")):
        mover(900, 600); longe4(); prova4("voltar" if m == "voltar" else "ativar"); time.sleep(5); abrir4(NM, 3); longe4(); m = m if k_ > 1 else "aquecimento, " + m      # a tela não pode apagar no meio; as duas primeiras não contam
        if m == "sem desenho": S5('for (const t of S.todos(S.painel(), (x) => x.objectName === "serraos-traje")) t.visible = false; return 1'); time.sleep(1)
        if m not in R: log(m, "em movimento:", S5('return S.todos(S.popup().mainItem, (x) => S.vista(x) && (x.running === true || x.busy === true || x.playing === true || x.cursorVisible === true)).map((x) => S.classe(x) + " " + S.ret(x).join())'))
        S5(conta); n = len(diario4("passada")); a = [int(x) for x in vm(med, 60, False)[1].split()[-2:]]; q = S5(conta); R.setdefault(m, []).append((a[0], a[1], q, len(diario4("passada")) - n)); fechar4(); time.sleep(4); R.setdefault("fechado, " + m, []).append(tuple(int(x) for x in vm(med, 60, False)[1].split()[-2:]))
    log("Redes aberto, 20 s com tráfego: (Plasma, KWin em centésimos de segundo, quadros do painel, passadas)"); [log("  ", k, v) for k, v in R.items()]
    confere("a velocidade nova não refaz a lista: nenhuma passada", all(x[3] == 0 for x in R["ativar"]), R["ativar"]); confere("não há quadros a mais que no Plasma", sum(x[2] for x in R["ativar"]) <= sum(x[2] for x in R["voltar"]) * 1.25 + 4, {k: [x[2] for x in v] for k, v in R.items() if "fechado" not in k}); vm("systemctl --user stop trafego", mostra=False); prova4("ativar")
def integra_():
    """da 0.7.13-1 publicada para a candidata, com sessão nova, desligar, religar e voltar à 0.7.13-1"""
    S5('const c = S.bandeja.plasmoid.configuration; if (c.shownItems.indexOf("org.kde.plasma.notifications") < 0) c.shownItems = c.shownItems.concat(["org.kde.plasma.notifications"]); return c.shownItems'); time.sleep(1); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar(); ALC = ("notifications", "clipboard", "battery")
    def cena(rot):
        longe4(); foto(f"env-{rot}-tela", 0.6); abrir_painel(); time.sleep(1); longe4(); foto(f"env-{rot}-central", 0.8); recortar(f"env-{rot}-central", PAINEL); fechar_painel(); time.sleep(0.6); mover(1280, 1410); time.sleep(1.2); foto(f"env-{rot}-dock", 0.6); longe4()
        for i in ALC: abrir4("org.kde.plasma." + i); longe4(); (None if S5("return S.popup().visible && S.painel() !== null") else confere(f"{rot}: {i} abriu", False)); P4(f"env-{rot}-{i}", 0.6); fechar4()
        S5('S.bandeja.systemTrayState.setActiveApplet(null); S.bandeja.systemTrayState.expanded = true; return 1'); time.sleep(1.2); longe4(); P4(f"env-{rot}-grade"); fechar4(); return todos4(f"env-{rot}")
    prefs = lambda: vm(PREFS + "; [ -f serraos-pure-glassrc ] && { echo '## pg'; cat serraos-pure-glassrc; }", mostra=False)[1].splitlines(); dif = lambda p, q: sorted((set(p) - set(q)) | set("+" + x for x in set(q) - set(p)))
    cena("antes"); a = prefs(); log("sino:", [x for x in a if x.startswith("shownItems")]); r = candidata4(); confere("0.7.13-1 → 0.7.14-1, sem pacote de prova", f"serraos-pure-glass {CAND4}" in r and "prova" not in r, r); log(vm("pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", mostra=False)[1]); sessao4(); d = cena("depois"); b = prefs(); confere("sessão nova: os quatro vestidos sem ativar nada", all(v[4] > 3 for v in d.values()), d); confere("a atualização não mexe nas preferências", dif(a, b) == [], dif(a, b)); log(ui("serraos-pure-glass estado", 60)[1])
    prova4("voltar"); e = cena("nativo"); confere("controles voltar: nenhum desenho fica, na hora", all(v[4] == 0 for v in e.values()), e); prova4("ativar"); f = todos4("env-religado"); confere("controles ativar: vestidos outra vez, sem reiniciar nada", all(v[4] > 3 for v in f.values()), f); confere("a escolha não deixa rastro", dif(a, prefs()) == [], dif(a, prefs()))
    r = vm(f"sudo pacman -U --noconfirm {WEB}/serraos-pure-glass-0.7.13-1-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass; ls /usr/lib/qt6/qml/org/serraos/controles 2>&1; pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", 120)[1]; confere("de volta à 0.7.13-1 pelo pacman, sem arquivo da candidata", "serraos-pure-glass 0.7.13-1" in r and ("No such" in r or "não encontrado" in r or "inexistente" in r), r); sessao4(); cena("volta"); c = prefs(); confere("depois da volta: preferências iguais, com o sino sempre à vista", dif(a, c) == [] and any("notifications" in x for x in a if x.startswith("shownItems")), dif(a, c))
    T_ = (120, 0, 2560, 1440); C_ = (2060, 0, 2560, 1100); P_AB = (2097, 90, 2545, 900)
    for q in ("tela", "dock"): k, x = igual(f"env-antes-{q}", f"env-depois-{q}", T_, 14); confere(f"com a candidata: {q} igual (fora o clima)", k < 150, x)
    k, x = igual("env-antes-central", "env-depois-central", C_, 14); confere("com a candidata: a Central igual", k < 150, x)
    for q in ALC + ("grade",): k, x = igual(f"env-antes-{q}", f"env-depois-{q}", P_AB, 14); confere(f"com a candidata: {q} igual abaixo do cabeçalho", k < 150, x)
    for q in ("volume", "bluetooth", "redes", "brilho"): k, x = igual(f"env-antes-{q}", f"env-nativo-{q}", (2097, 44, 2545, 700), 14); confere(f"controles voltar: {q} como na 0.7.13-1", k < 150, x)
    I = {n: igual(f"env-antes-{n}", f"env-volta-{n}", C_, 14) for n in ("central", "volume", "bluetooth", "redes", "brilho", "grade") + ALC}; confere("depois da volta à 0.7.13-1: tudo igual ao de antes", all(v[0] < 150 for v in I.values()), I)
def diario_():
    e = erros4c(); confere("nenhum erro da prova no diário", e == "", e); quedas("no fim")
def volta_():
    """desligar: tudo como antes"""
    tema("escuro"); time.sleep(2); r = prova4("voltar"); confere("controles voltar", "voltaram a ser os do Plasma" in r, r); abrir4(BT); S5('S.todos(S.painel(), (x) => ("defaultActionButtonAction" in x) && ("expanded" in x) && x.expanded).forEach((x) => x.collapse()); return 1'); time.sleep(0.6); fechar4(); d = todos4("volta-escuro"); confere("nenhum traje fica", all(v[4] == 0 for v in d.values()), d)
    for n in ("volume", "bluetooth", "redes", "brilho"): k, x = igual(f"vis-antes-escuro-{n}", f"volta-escuro-{n}", (2097, 130 if n == "redes" else 44, 2545, 700), 14); confere(f"{n}: a imagem de antes", k < 150, x)
TD = dict(visual=visual_, volume=volume_, teclado=teclado_, bt=bt_, redes=redes_, brilho=brilho_, niveis=niveis_, destaque=destaque_, grande=grande_, alcance=alcance_, custo=custo_, mudo=mudo_, entrada=entrada_, integra=integra_, critico=critico_, aviso=aviso_, vivo=vivo_, janela=janela_, rede=rede_, quadros=quadros_, zero=zero_, primeira=primeira_, falta=falta_, volta=volta_, diario=diario_)
P_ = P_ or list(TD)
for n in P_: parte(n, TD[n])
fim()
