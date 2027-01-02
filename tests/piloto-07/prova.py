#!/usr/bin/env python3
"""Piloto 07, rodada 1: o painel do Tempo com a serra, uma cidade só para o sistema, e o anel da grade só com o teclado. Só na VM.
PARTES: cena (dados de verdade), dados (serviço de mentira), cidade, anel, leitura, repouso, integra."""
import os, sys
AQ7 = os.path.dirname(os.path.abspath(__file__)); D6 = os.path.join(AQ7, "..", "piloto-06", "prova.py"); F6 = open(D6).read(); exec(compile(F6[:F6.index("\ndef cena(rot, arv=True)")], D6, "exec")); exec(compile(F6[F6.index("def nossos6("):F6.index("def letra(")], D6, "exec"))
sys.path.insert(0, AQ7); import falso; from falso import FALSO, SP
QUAIS = (os.environ.get("PARTES") or "cena").split(); BASE = "0.7.17-1"; CLIMA = "0.1.3-1"; WE = "org.kde.plasma.weather"; CANTO = (0, 0, 620, 760)
def fixar():
    """a hora é fixa nas fotos; a temperatura do topo, aqui, é a dos dados"""
    ui("kwriteconfig6 --file serraos-topo-livrerc --group Teste --key Hora --notify -- 20:14; kwriteconfig6 --file serraos-topo-livrerc --group Teste --key Temperatura --notify --delete", mostra=False); time.sleep(2)
LUG = "São Paulo, São Paulo, Brasil||-23.5475||-46.63611"; LUG2 = "São Paulo, São Paulo, Brasil||-23.5475||-46.6361"
J7 = """let c = S.bandeja, A = null; while (c && !A) { for (const f of c.children) if (f.applet && f.applet.plasmoid && f.applet.plasmoid.pluginName === 'org.serraos.topo.clima') A = f.applet; c = c.parent }
const CP = A ? A.compactRepresentationItem : null, L = A ? [...A.children].find((x) => ('sourceComponent' in x) && String(x.source).indexOf('JanelaTempo') >= 0) : null, W = L && L.item ? [...L.item.data].find((x) => x && ('cartao' in x)) : null, P = W ? W.contentItem.children[0] : null, M = A ? [...A.data].find((x) => x && ('provedor' in x)) : null;
"""
def T7(c): return S5(J7 + c)
def topo7(): return T7("return A ? [A.temperaturaCurta, CP.Accessible.name, S.ret(CP)] : null")
def indicador(): return centro(topo7()[2])
def aberto7(): return bool(T7("return W ? W.aberta : A.expanded"))
def abrir7(e=1.0):
    if not aberto7(): clicar(*indicador()); time.sleep(e)
def fechar7():
    if aberto7(): teclas("esc"); time.sleep(0.5)
    if aberto7(): teclas("esc"); time.sleep(0.5)
def textos7(): return T7("return S.todos(P, (x) => S.vista(x) && ('lineCount' in x) && x.text).map((x) => x.text)") or []
def tem7(t): return any(t in x for x in textos7())
def medida7(): return T7("return [P.width, P.height, P.escala, W.topo, W.cartao.width, W.cartao.height]")
def ponto7(cond):
    """o centro de uma peça do painel, na tela: a janela fica a 12 px da borda, menos a sobra da sombra"""
    r = T7(f"const i = S.busca(P, (x) => S.vista(x) && ({cond})); if (!i) return null; const g = i.mapToItem(P, 0, 0); return [12 + g.x + i.width / 2, W.topo + g.y + i.height / 2]"); return (round(r[0]), round(r[1])) if r else None
def toca7(cond, e=0.6): p = ponto7(cond); clicar(*p) if p else log("não achei:", cond); time.sleep(e); return p
ACAO = lambda t: f"('acionado' in x) && x.texto === '{t}'"
def F7(n, e=0.5, cx=CANTO): longe4(); foto(n, e); recortar(n, cx)
def conf7(**k): PL_("panels().forEach(function (p) { p.widgets(\"org.serraos.topo.clima\").forEach(function (w) { w.currentConfigGroup = [\"General\"]; " + " ".join(f"w.writeConfig(\"{a}\", {js_.dumps(b, ensure_ascii=False)});" for a, b in k.items()) + " }); });")
def prev7(): return S5(f"const a = S.achar('{WE}'); if (!a) return null; const g = a.plasmoid.configuration; return [g.provider, g.placeInfo, g.placeDisplayName, a.plasmoid.status]")
def listas7(): return S5("const g = S.bandeja.plasmoid.configuration; return [String(g.hiddenItems), String(g.shownItems)]")
def na_barra(): return S5(f"const l = []; for (let i = 0; i < 80; ++i) {{}} return S.todos(S.bandeja, (x) => ('inVisibleLayout' in x) && ('iconContainer' in x) && x.itemId === '{WE}' && x.inVisibleLayout && S.vista(x)).length")
def sol7(): return vm("cat ~/.config/knighttimerc 2>/dev/null; export XDG_RUNTIME_DIR=/run/user/$(id -u); for k in Latitude Longitude; do kreadconfig6 --file knighttimerc --group Location --key $k; done", mostra=False)[1].split("\n")
def clima7(): return vm(f"cd ~ && curl -fsSO {WEB}/serraos-clima-{CLIMA}-x86_64.pkg.tar.zst && sudo pacman -U --noconfirm serraos-clima-{CLIMA}-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-clima", 120)[1]
def reinicia(): ui(PLASMA, mostra=False); time.sleep(18); assentar()
def espera7(f, t=20):
    t0 = time.time()
    while time.time() - t0 < t:
        if f(): return True
        time.sleep(1)
    return False
def fonte_falsa(liga=True):
    """a mesma fonte, compilada com os dois endereços apontando para o serviço de mentira"""
    vm(f"curl -fsS {WEB}/serraos_ensaio.so -o /tmp/e.so && sudo install -m755 /tmp/e.so /usr/lib/qt6/plugins/plasma/weather_ions/serraos_ensaio.so"); conf7(provedor="serraos_ensaio", lugar=LUG, nomeLugar="São Paulo, SP"); time.sleep(3)
def rede7(liga): vm("i=$(ip -o route get 1.1.1.1 | sed 's/.*dev \\([^ ]*\\).*/\\1/'); " + ("sudo nmcli device set $i managed yes; sleep 6; nmcli -t -f DEVICE,STATE device | head -3" if liga else "sudo nmcli device disconnect wlan0; sudo nmcli device set $i managed no; sleep 4; nmcli -t -f STATE general; ping -c1 -W2 10.0.2.2 | tail -n 2"), 60)
def atualiza7(): T7("M.atualizar(); return 1"); time.sleep(2.5)

def cena_():
    """da publicada para a candidata, com o serviço de verdade e a previsão da bandeja configurada como no PC"""
    for n, q in (("como era", ""), ("com as horas", "&hourly=temperature_2m,weather_code,is_day&forecast_hours=8")): log("CONSULTA", n, vm("curl -s -o /tmp/c.json -w '%{http_code} %{size_download} bytes, %{time_total} s' 'https://api.open-meteo.com/v1/forecast?latitude=-23.5475&longitude=-46.63611&daily=weather_code,temperature_2m_max,temperature_2m_min,wind_direction_10m_dominant,precipitation_probability_mean&current=temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,relative_humidity_2m,apparent_temperature,is_day,wind_gusts_10m,surface_pressure&timezone=auto&timeformat=unixtime" + q + "'; echo; curl -s --compressed -o /dev/null -w 'comprimida %{size_download} bytes' 'https://api.open-meteo.com/v1/forecast?latitude=-23.5475&longitude=-46.63611&daily=weather_code,temperature_2m_max,temperature_2m_min,wind_direction_10m_dominant,precipitation_probability_mean&current=temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,relative_humidity_2m,apparent_temperature,is_day,wind_gusts_10m,surface_pressure&timezone=auto&timeformat=unixtime" + q + "'", 60, False)[1])
    log("horas de verdade:", vm("python3 -c \"import json;d=json.load(open('/tmp/c.json'));print(d.get('hourly'), d['current']['time'], d['timezone'])\"", mostra=False)[1])
    conf7(provedor="serraos_openmeteo", lugar=LUG, nomeLugar="São Paulo, SP"); S5(f"const g = S.achar('{WE}').plasmoid.configuration; g.provider = 'serraos_openmeteo'; g.placeDisplayName = 'São Paulo'; g.placeInfo = '{LUG2}'; return 1"); time.sleep(8); log("antes:", topo7(), prev7(), listas7()); espera7(lambda: (topo7() or ["—"])[0] != "—", 200); confere("na publicada, a nuvem aparece na barra, como no PC", na_barra() == 1, na_barra()); longe4(); foto("ant-topo", 0.5); recortar("ant-topo", (0, 0, 2560, 44)); foto("ant-barra", 0.3); recortar("ant-barra", (2060, 0, 2560, 300))
    for c in ("escuro", "claro"): tema(c); time.sleep(2); abrir7(); F7(f"ant-{c}", 0.8); fechar7()
    tema("escuro"); a = vm(PREFS, mostra=False)[1].splitlines(); log(clima7()); r = candidata4(); confere(f"{BASE} → {CAND4}, com o clima {CLIMA}", f"serraos-pure-glass {CAND4}" in r, r); sessao4(); log("o serviço de verdade respondeu:", espera7(lambda: (topo7() or ["—"])[0] != "—", 260)); time.sleep(3)
    b = vm(PREFS, mostra=False)[1].splitlines(); d = sorted((set(a) - set(b)) | {"+" + x for x in set(b) - set(a)}); log("PREFERÊNCIAS QUE MUDARAM", d); confere("só muda o lugar da previsão do Plasma", all(any(k in x for k in ("hiddenItems", "previsaoForaDaBarra", "extraItems", "knownItems")) for x in d) and any("hiddenItems" in x for x in d), d)
    log("depois:", topo7(), prev7(), listas7()); confere("a nuvem saiu da barra", na_barra() == 0, na_barra()); p = prev7(); confere("e a previsão do Plasma continua com a cidade, sem ser reescrita", p and p[1] == LUG2, p); foto("dep-barra", 0.3); recortar("dep-barra", (2060, 0, 2560, 300)); grade_(); longe4(); P4("dep-grade"); confere("ela está na lista da seta", S5(f"return S.todos(S.bandeja.hiddenLayout, (x) => ('iconContainer' in x) && x.itemId === '{WE}').length") == 1); fechar4()
    for c in ("escuro", "claro"): tema(c); time.sleep(2); abrir7(); F7(f"dep-{c}", 0.8); log(c, medida7(), textos7()); fechar7()
    tema("escuro"); abrir7(); t = textos7(); h = T7("return P.horas.map((x) => [x.hora, x.temperatura, x.condicao])"); n = int(vm("TZ=America/Sao_Paulo date +%H", mostra=False)[1]); confere("dados de verdade: Agora e as quatro próximas horas cheias", "Agora" in t and [x[0] for x in h] == [f"{(n + k) % 24:02d}h" for k in (1, 2, 3, 4)], (n, h, t))
    q = T7("return [A.temperaturaCurta, Math.round(M.temperatura), M.condicao, M.maxima, M.minima]"); confere("o painel diz o mesmo que o topo", str(q[1]) in t and q[0] == f"{q[1]}°", (q, t[:6])); m = medida7(); confere("368 px, a 12 px da borda", m[0] == 368 and m[3] == 44, m)
    im = Image.open("previa/r07-7-dep-escuro.png").convert("RGB"); fechar7()
    # abrir, fechar, teclado, um painel por vez
    abrir7(); clicar(1300, 700); time.sleep(0.6); confere("clique fora fecha", not aberto7()); clicar(*indicador()); time.sleep(0.8); a1 = aberto7(); clicar(*indicador()); time.sleep(0.8); confere("o símbolo abre e fecha", a1 and not aberto7(), (a1, aberto7()))
    abrir7(); clicar(1280, 20); time.sleep(1); confere("abrir o calendário fecha o Tempo", not aberto7()); teclas("esc"); time.sleep(0.5)
    abrir7(); ring = "return S.todos(P, (x) => ('acionado' in x) && x.activeFocus).map((x) => [x.nome, P.peloTeclado])"; r0 = T7(ring); teclas("tab"); time.sleep(0.3); r1 = T7(ring); F7("dep-tab", 0.3); confere("pelo mouse, sem anel; com o Tab, aparece", r0 and not r0[0][1] and r1 and r1[0][1], (r0, r1)); tema("claro"); time.sleep(2.5); confere("troca de tema com o painel aberto", aberto7() and T7("return P.escuro") is False); F7("dep-troca", 0.5); tema("escuro"); time.sleep(1); teclas("esc"); time.sleep(0.5); confere("Esc fecha", not aberto7())
    # a volta
    log(modo("tempo", "voltar")); time.sleep(1); abrir7(); F7("volta-simples", 0.8); confere("tempo voltar: o painel simples", T7("return [A.novo, A.expanded]") == [False, True], T7("return [A.novo, A.expanded]")); fechar7(); log(modo("tempo", "ativar")); time.sleep(1); abrir7(); confere("tempo ativar: a serra de volta", T7("return [A.novo, W.aberta]") == [True, True] and "Agora" in textos7()); fechar7(); log(ui("serraos-pure-glass estado", 60)[1])
    texto_150(True); abrir7(); F7("dep-150", 0.8, (0, 0, 760, 900)); m = medida7(); confere("150%: cabe na tela e nada é cortado", m[2] == 1.5 and not T7("return S.busca(P, (x) => S.vista(x) && x.truncated === true) ? 1 : 0"), m); fechar7(); texto_150(False)
def dados_():
    """o que acontece quando os dados não vêm como deviam"""
    fonte_falsa(); confere("a fonte de mentira responde", espera7(lambda: topo7()[0] == "24°"), topo7()); FALSO["dia"] = 0; atualiza7(); abrir7(); F7("da-horas", 0.6); confere("com as horas", tem7("Agora") and T7("return P.horas.length") == 4, textos7()); u = FALSO["pedidos"][-1]; log("PEDIDO", u); confere("as horas vêm na mesma consulta", u[2].get("forecast_hours") == "8" and "hourly" in u[2], u); fechar7(); N = len(FALSO["pedidos"]); [(abrir7(0.5), fechar7()) for _ in range(4)]; confere("abrir o painel não consulta nada", len(FALSO["pedidos"]) == N, FALSO["pedidos"][N:])
    for m in ("furo", "salto"): FALSO["modo"] = m; atualiza7(); abrir7(); confere(f"{m} nas horas: só agora, sem inventar", not tem7("Agora") and tem7("°C") and tem7("24"), textos7()); (F7("da-so-agora", 0.5) if m == "furo" else None); fechar7()
    FALSO["modo"] = "bom"; FALSO["horas"] = 0; atualiza7(); abrir7(); confere("serviço sem as horas: só agora", not tem7("Agora") and tem7("24"), textos7()); fechar7(); FALSO["horas"] = 8; atualiza7()
    for m in ("erro", "erro200", "portal"): FALSO["modo"] = m; atualiza7(); abrir7(); t = textos7(); confere(f"{m}: a última leitura fica, com o aviso, e nada de 0°", topo7()[0] == "24°" and tem7("Não foi possível atualizar") and not tem7("Agora") and "0" not in t, (topo7()[0], t)); fechar7()
    FALSO["modo"] = "bom"; atualiza7(); abrir7(); confere("e volta ao normal", tem7("Agora")); fechar7()
    # a virada de hora com o painel aberto, e as horas que já passaram
    r = T7("const g = Date.now; const h = Math.floor(Date.now() / 3600000) * 3600; return [M.proximas().map((x) => x.hora), h]"); log("horas", r)
    # cidade trocada com a resposta da outra ainda no ar
    FALSO["demora"]["São Paulo"] = 6; T7("M.atualizar(); return 1"); time.sleep(0.5); conf7(lugar="São José dos Campos, São José dos Campos, São Paulo, Brasil||-23.1794||-45.8869"); time.sleep(3); a = topo7()[0]; time.sleep(6); b = topo7()[0]; abrir7(); confere("a resposta atrasada de São Paulo não vira a de São José dos Campos", a == b == "27°" and tem7("São José dos Campos · SP"), (a, b, textos7())); fechar7(); FALSO["demora"].clear(); conf7(lugar=LUG); time.sleep(3)
    # uma cidade nova que não responde
    FALSO["modo"] = "erro"; conf7(lugar="San José, San José, San José, Costa Rica||9.93333||-84.0833"); time.sleep(3); abrir7(); F7("da-sem-dados", 0.5); confere("cidade sem dados: o nome certo e nenhum número", tem7("San José · Costa Rica") and tem7("indisponível") and topo7()[0] == "—" and not any("24" in x or "0°" in x for x in textos7()), (topo7()[0], textos7())); fechar7(); FALSO["modo"] = "bom"; atualiza7(); abrir7(); h = T7("return P.horas.map((x) => x.hora)"); n = int(vm("TZ=America/Costa_Rica date +%H", mostra=False)[1]); confere("as horas são as do fuso da cidade", h == [f"{(n + k) % 24:02d}h" for k in (1, 2, 3, 4)], (n, h)); fechar7(); conf7(lugar=LUG); time.sleep(3)
    # sem rede de verdade para o sistema, com a sonda ainda ligada
    abrir7(); rede7(False); time.sleep(2); c = T7("return [M.semRede, M.atrasado]"); F7("da-sem-rede", 0.6); confere("sem rede: o aviso entra com o painel aberto", c and c[0] and tem7("Sem conexão") and not tem7("Agora"), (c, textos7())); tema("claro"); time.sleep(2); F7("da-sem-rede-claro", 0.6); tema("escuro"); rede7(True); confere("a rede volta: as horas também, e a cidade é a mesma", espera7(lambda: tem7("Agora")) and tem7("São Paulo · SP"), textos7()); fechar7()
    # leitura de mais de 2 h: o relógio anda, e o serviço não responde
    FALSO["modo"] = "erro"; vm("sudo timedatectl set-ntp false; sudo date -s '+3 hours'", mostra=False); atualiza7(); abrir7(); F7("da-velha", 0.5); confere("3 h depois: indisponível, com a hora da última leitura", tem7("indisponível") and tem7("Última leitura") and topo7()[0] == "—", (topo7()[0], textos7())); fechar7(); vm("sudo date -s '+21 hours'", mostra=False); atualiza7(); abrir7(); confere("no dia seguinte: diz que foi ontem", tem7("ontem às"), textos7()); fechar7(); vm("sudo date -s '-24 hours'; sudo timedatectl set-ntp true", mostra=False); FALSO["modo"] = "bom"; atualiza7(); time.sleep(2)
    # os desenhos do céu
    for cod, dia in ((0, 1), (0, 0), (2, 1), (45, 1), (65, 1), (95, 0), (73, 1)): FALSO.update(codigo=cod, dia=dia, codigos=[cod] * 8); atualiza7(); abrir7(0.7); F7(f"da-ceu-{cod}-{dia}", 0.4); fechar7()
    FALSO.update(codigo=2, dia=None, codigos=[2, 2, 3, 3, 61, 95, 0, 0])
def busca7(t, e=2.0): toca7(ACAO("Mudar local")); [teclas("spc" if k == " " else k) for k in t]; teclas("ret"); time.sleep(e)
def cidade_():
    """a cidade do topo vale para o sistema"""
    fonte_falsa(); espera7(lambda: topo7()[0] == "24°"); S5(f"const g = S.achar('{WE}').plasmoid.configuration; g.provider = ''; g.placeInfo = ''; return 1"); time.sleep(1); reinicia(); p = prev7(); confere("previsão da bandeja sem cidade: recebe a do topo ao entrar", p and p[1] == LUG, p); log("sol:", sol7())
    log(PL_('var d = desktops()[0]; var a = d.addWidget("org.kde.plasma.weather", 900, 300, 400, 300); a.currentConfigGroup = ["WeatherStation"]; a.writeConfig("provider", "serraos_ensaio"); a.writeConfig("placeInfo", "San José, San José, San José, Costa Rica||9.93333||-84.0833");')); time.sleep(1); PL_('desktops()[0].addWidget("org.kde.plasma.weather", 1400, 300, 400, 300);'); time.sleep(3)
    LER = "const r = []; let c = S.bandeja.plasmoid.containment; return 0"; dt_ = lambda: vm("awk '/^\\[/{g=$0} /^placeInfo=/{print g, $0}' ~/.config/plasma-org.kde.plasma.desktop-appletsrc", mostra=False)[1]; time.sleep(8); x = dt_(); log("todas as previsões:", x); confere("uma previsão nova na área de trabalho já nasce com a cidade; a que tem outra fica", x.count("São Paulo") >= 2 and x.count("Costa Rica") == 1, x)
    abrir7(); busca7("sao jose"); F7("ci-busca", 0.5); confere("a busca mostra o estado de cada uma", tem7("São José dos Campos · SP") and tem7("São José do Vale do Rio Preto · RJ"), textos7()); teclas("esc"); time.sleep(0.4); confere("cancelar não muda nada", tem7("São Paulo · SP") and topo7()[0] == "24°", textos7())
    busca7("sao jose"); toca7("x.text === 'São José do Vale do Rio Preto · RJ'", 3); F7("ci-nova", 0.6); confere("trocou: o painel e o topo", tem7("São José do Vale do Rio Preto · RJ") and topo7()[0] == "23°", (topo7()[0], textos7())); fechar7(); time.sleep(8); x, s, p = dt_(), sol7(), prev7(); confere("a da bandeja e a nova acompanham; a de outra cidade não", "Vale do Rio Preto" in p[1] and x.count("Vale do Rio Preto") >= 2 and x.count("Costa Rica") == 1, (p, x)); confere("o nascer e o pôr do sol também", "-22.15" in str(s) and "-42.92" in str(s), s)
    log("o KDE recebeu:", vm("export XDG_RUNTIME_DIR=/run/user/$(id -u); busctl --user --no-pager introspect org.kde.NightTime /org/kde/NightTime 2>&1 | head -30; cat ~/.local/state/knighttimestaterc 2>/dev/null", mostra=False)[1])
    reinicia(); espera7(lambda: topo7()[0] == "23°"); abrir7(); confere("depois de recomeçar, a mesma cidade", tem7("São José do Vale do Rio Preto · RJ"), textos7()); fechar7(); texto_150(True); abrir7(); F7("ci-150", 0.8, (0, 0, 760, 900)); confere("nome comprido a 150%: inteiro", not T7("return S.busca(P, (x) => S.vista(x) && x.truncated === true) ? 1 : 0"), textos7()); fechar7(); texto_150(False)
    # escolhas que não são nossas
    vm("kwriteconfig6 --file knighttimerc --group Location --key Automatic --type bool true", mostra=False); s0 = sol7(); abrir7(); busca7("sao paulo"); toca7("x.text === 'São Paulo · SP'", 3); fechar7(); time.sleep(1); confere("localização automática do dia e da noite: fica como está", sol7() == s0, (s0, sol7())); vm("kwriteconfig6 --file knighttimerc --group Location --key Automatic --delete", mostra=False)
    log(ui(f"serraos-pure-glass bandeja mostrar {WE}", 60)[1]); time.sleep(3); n1 = na_barra(); reinicia(); time.sleep(4); confere("quem quiser a nuvem de volta na barra consegue, e ela não some de novo", n1 == 1 and na_barra() == 1, (n1, na_barra(), listas7()))
    abrir7(); toca7(ACAO("Mudar local")); rede = FALSO["modo"]; FALSO["modo"] = "erro"; [teclas(k) for k in "xyz"]; teclas("ret"); time.sleep(2.5); confere("busca sem resposta: diz isso, e não que a cidade não existe", tem7("Não foi possível buscar"), textos7()); F7("ci-falha", 0.4); FALSO["modo"] = "bom"; teclas("ret"); time.sleep(2); confere("nenhuma cidade", tem7("Nenhuma cidade encontrada"), textos7()); teclas("esc", "esc"); time.sleep(0.5)
    conf7(lugar="", nomeLugar=""); time.sleep(1.5); abrir7(); F7("ci-nenhuma", 0.5); confere("sem cidade: oferece escolher", tem7("Escolha uma cidade") and tem7("Escolher local"), textos7()); teclas("tab", "ret"); time.sleep(0.5); confere("pelo teclado: Tab e Enter abrem a busca", T7("return P.escolhendo") is True); [teclas(k) for k in "sao"]; teclas("ret"); time.sleep(2); teclas("down", "down"); time.sleep(0.3); F7("ci-teclado", 0.4); teclas("ret"); time.sleep(3); confere("e escolhem a cidade", T7("return [P.escolhendo, A.plasmoid.configuration.lugar !== '']") == [False, True], topo7()); fechar7(); conf7(lugar=LUG)
MARCA = "const h = S.bandeja.hiddenLayout.highlightItem, t = h ? S.todos(h, (x) => x.objectName === 'serraos-traje')[0] : null; return t ? [t.teclado, t.sobre, S.bandeja.hiddenLayout.currentIndex, S.bandeja.hiddenLayout.activeFocus, S.todos(t, (x) => ('border' in x) && x.border.width === 2 && S.vista(x)).length] : [false, false, -1, S.bandeja.hiddenLayout.activeFocus, 0]"
def anel_():
    """o contorno da grade: só com o teclado"""
    CE = 'S.todos(S.bandeja.hiddenLayout, (x) => ("iconContainer" in x) && S.vista(x)).sort((a, b) => a.index - b.index)'; cel = lambda: S5(f"return {CE}.map((x) => S.ret(x))"); MAIS = 'S.todos(S.bandeja, (x) => x instanceof T.AbstractButton)'
    for volta in range(3):
        grade_(); c = cel(); m0 = S5(MARCA); passos = [centro(c[0]), centro(c[1]), centro(c[min(3, len(c) - 1)]), centro(c[1])]
        for p in passos: mover(*p); time.sleep(0.25)
        m1 = S5(MARCA); (P4("an-ponteiro", 0.2) if volta == 0 else None); mover(1700, 700); time.sleep(0.1); mover(1650, 720); time.sleep(0.5); m2 = S5(MARCA); (P4("an-saiu", 0.2) if volta == 0 else None); teclas("tab"); time.sleep(0.3); m3 = S5(MARCA); (P4("an-tab", 0.2) if volta == 0 else None); teclas("left"); time.sleep(0.3); m4 = S5(MARCA); mover(*centro(c[1])); time.sleep(0.15); mover(centro(c[1])[0] + 5, centro(c[1])[1]); time.sleep(0.3); m5 = S5(MARCA)
        confere(f"volta {volta}: ao abrir e com o ponteiro, sem contorno", m0[4] == 0 and m1[4] == 0 and m1[1], (m0, m1)); confere(f"volta {volta}: o ponteiro sai do painel: nenhum contorno", m2[4] == 0 and not m2[0], m2); confere(f"volta {volta}: Tab: o contorno aparece no item em que se estava", m3[4] == 1 and m3[2] == m1[2], (m1, m3)); confere(f"volta {volta}: seta anda; o ponteiro apaga", m4[4] == 1 and m4[2] != m3[2] and m5[4] == 0, (m4, m5)); fechar4()
    grade_(); teclas("tab"); time.sleep(0.3); a = S5(MARCA); teclas("tab"); time.sleep(0.3); b = S5(MARCA); f = S5("const i = S.popup().activeFocusItem; return [String(i).slice(0, 40), i.text || '']"); confere("o segundo Tab segue adiante, como no Plasma", a[4] == 1 and not b[3], (a, b, f)); teclas("shift+tab"); time.sleep(0.3); confere("e o Shift+Tab volta à grade, com o contorno", S5(MARCA)[4] == 1, S5(MARCA)); teclas("ret"); time.sleep(1); confere("Enter abre o item", S5("return S.bandeja.systemTrayState.activeApplet !== null"), None); fechar4()
    # as listas dos outros painéis seguem a mesma regra
    LI = "const r = S.todos(S.painel(), (x) => x.objectName === 'serraos-traje' && ('sobre' in x) && ('grade' in x) && x.lista); return r.map((x) => [x.teclado, x.sobre, x.lista.activeFocus, x.lista.currentIndex])"
    for n, i in (("volume", VO), ("bluetooth", BT), ("redes", NM)): abrir4(i); w = janela_(); [(mover(w[1] + 200, w[2] + y), time.sleep(0.2)) for y in (110, 150, 190)]; mover(1700, 700); time.sleep(0.1); mover(1650, 720); time.sleep(0.4); a = S5(LI); teclas("down"); time.sleep(0.4); b = S5(LI); P4(f"an-{n}", 0.2); log(n, a, b); confere(f"{n}: a seta mostra onde se está", any(x[0] for x in b) or not b, b); confere(f"{n}: sair com o ponteiro não deixa contorno", not any(x[0] for x in a), a); fechar4()
def leitura_():
    """o pior fundo: escuro sobre branco puro e claro sobre preto, e a paisagem"""
    fonte_falsa(); espera7(lambda: topo7()[0] == "24°"); T = []
    def le(n, *q):
        longe4(); foto(n + "-inteira", 0.5); r = T7("return S.todos(P, (x) => S.vista(x) && ('lineCount' in x) && x.text && x.mapToItem(P, 0, x.height).y < P.height - 10).map((x) => { const g = x.mapToItem(P, 0, 0); return [x.text.slice(0, 26), 12 + g.x + (x.horizontalAlignment === Text.AlignHCenter ? (x.width - x.contentWidth) / 2 : 0), W.topo + g.y, x.contentWidth, x.contentHeight] })".replace("Text.AlignHCenter", "4")) or []; im = Image.open(PRE4 + n + "-inteira.png").convert("RGB")
        for t, x, y, w, h in r: px = list(im.crop((round(x), round(y), round(x + max(w, 4)), round(y + h))).getdata()); f = meio(px); T.append((round(razao(extremo(px, f), f), 2), t, "texto", *q))
        im.crop(CANTO).save(PRE4 + n + ".png"); os.remove(PRE4 + n + "-inteira.png")
    for cor, pp in (("escuro", "branco"), ("claro", "preto"), ("escuro", MANTIQUEIRA), ("claro", MANTIQUEIRA)):
        tema(cor); papel(pp if "/" in pp else f"/home/teste/papeis/{pp}.png"); time.sleep(2); r = pp if "/" not in pp else "serra"
        for nv in ("high", "medium", "low", "off"): nivel(nv); abrir7(); le(f"lt-{cor}-{r}-{nv}", cor, r, nv); fechar7()
        nivel("high"); FALSO["modo"] = "erro"; atualiza7(); abrir7(); le(f"lt-{cor}-{r}-aviso", cor, r, "aviso"); toca7(ACAO("Mudar local")); FALSO["modo"] = "bom"; [teclas(k) for k in "sao"]; teclas("ret"); time.sleep(2); le(f"lt-{cor}-{r}-busca", cor, r, "busca"); fechar7(); atualiza7()
    juiz6(T, "painel do Tempo"); nivel("medium"); tema("escuro"); papel(MANTIQUEIRA)
def repouso_():
    vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); fonte_falsa(); time.sleep(3); med = "p=$(pgrep -xo plasmashell); a=$(awk '{print $14+$15}' /proc/$p/stat); sleep 10; echo $(( $(awk '{print $14+$15}' /proc/$p/stat) - a ))"; R = {}
    for m in ("voltar", "ativar", "ativar", "voltar", "voltar", "ativar"): modo("tempo", m); time.sleep(4); longe4(); R.setdefault(("fechado", m), []).append(int(vm(med, 40, False)[1].split()[-1])); abrir7(); longe4(); time.sleep(1); R.setdefault(("aberto", m), []).append(int(vm(med, 40, False)[1].split()[-1])); fechar7()
    log("REPOUSO, centésimos de segundo em 10 s:", R); md = lambda q, m: sorted(R[q, m])[1]; confere("parado, nada a mais que o painel simples", all(md(q, "ativar") <= md(q, "voltar") + 5 for q in ("fechado", "aberto")), R); modo("tempo", "ativar"); n = len(FALSO["pedidos"]); time.sleep(60); confere("fechado por um minuto: nenhuma consulta", len(FALSO["pedidos"]) == n, FALSO["pedidos"][n:])
def integra_():
    """os outros painéis não mudam, e a volta à publicada devolve tudo"""
    OU = ("volume", "bluetooth", "redes", "brilho", "transf", "discos", "energia", "telas", "central"); calar = lambda: vm("pkill paplay; systemctl --user stop 'run-*.service' 2>/dev/null", mostra=False); prefs = lambda: vm(PREFS, mostra=False)[1].splitlines()
    def cena(rot):
        longe4(); foto(f"env-{rot}-topo", 0.5); recortar(f"env-{rot}-topo", (130, 0, 2560, 44)); abrir_painel(); time.sleep(1); longe4(); foto(f"env-{rot}-central", 0.8); recortar(f"env-{rot}-central", PAINEL); fechar_painel(); time.sleep(0.6)
        for n, i in (("transf", "org.kde.plasma.clipboard"), ("discos", DD), ("energia", EN), ("telas", TE)): abrir4(i); fechar4(); abrir4(i); longe4(); P4(f"env-{rot}-{n}", 0.6); fechar4()
        grade_(); longe4(); P4(f"env-{rot}-grade"); fechar4(); return todos4(f"env-{rot}")
    def ig(a, b, rot): C = {n: igual(f"env-{a}-{n}", f"env-{b}-{n}", PAINEL, 14) for n in OU}; confere(rot, all(v[0] < 150 for v in C.values()), C)
    transf4(); calar(); ui(PLASMA, mostra=False); time.sleep(18); audio4(); assentar(); calar(); cena("antes"); a = prefs(); log(clima7()); r = candidata4(); confere(f"{BASE} → {CAND4}", f"serraos-pure-glass {CAND4}" in r, r); sessao4(); calar(); cena("depois"); ig("antes", "depois", "os outros painéis e a Central são iguais aos da publicada"); confere("o resto do topo também", igual("env-antes-topo", "env-depois-topo", None, 14)[0] < 2500, igual("env-antes-topo", "env-depois-topo", None, 14))
    r = vm(f"sudo pacman -U --noconfirm {WEB}/serraos-pure-glass-{BASE}-x86_64.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass serraos-clima; pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", 120)[1]; confere(f"de volta à {BASE} pelo pacman, com o clima novo", f"serraos-pure-glass {BASE}" in r and ("0 altered" in r or "0 arquivos alterados" in r or "0 arquivo alterado" in r), r); sessao4(); calar(); cena("volta"); ig("antes", "volta", "depois da volta: tudo igual ao de antes"); abrir7(); F7("volta-tempo", 0.8); fechar7(); b = prefs(); d = sorted((set(a) - set(b)) | {"+" + x for x in set(b) - set(a)}); confere("e das preferências fica só a previsão fora da barra", all(any(k in x for k in ("hiddenItems", "previsaoForaDaBarra", "WeatherStation", "placeInfo", "provider", "placeDisplayName", "source")) for x in d), d); log(d)
def diario_(): e = vm("journalctl --user -b --no-pager -o cat | grep -a -E 'plasmoids/org.serraos.topo.clima|serraos-topo: sem o painel|JanelaTempo|Realce.qml|SerraOS clima: não' | grep -v -a -E 'SONDA5|loaded library|checking directory|looking at|Found metadata|keys|systemd|COMMAND|pacman' | sort | uniq -c | sort -rn | head -25", mostra=False)[1].strip(); log("DIÁRIO DO TEMPO", vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-topo:' | sort | uniq -c | tail -n 15", mostra=False)[1]); confere("nenhum erro do painel no diário", e == "", e); x = erros4c(); confere("nem dos controles", x == "", x); quedas("no fim")
falso.ligar(); cenario4(QUAIS[0] not in ("cena", "integra")); (log(clima7()), reinicia()) if QUAIS[0] not in ("cena", "integra") else None
for n, f in (("cena", cena_), ("dados", dados_), ("cidade", cidade_), ("anel", anel_), ("leitura", leitura_), ("repouso", repouso_), ("integra", integra_)):
    if n in QUAIS: parte(n, f)
(parte("diario", diario_) if "integra" not in QUAIS else None)
fim()
