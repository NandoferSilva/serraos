"""Piloto 01, rodada 4: a cor de destaque do sistema nos painéis do SerraOS, com contraste. A cor (serraos-pure-glass 0.7.5.1,
só do ensaio) entra por cima da 0.7.5, com a prova da bandeja ligada. As contas exatas estão em tons.mjs; aqui, os pixels."""
CORES4 = dict(dourado="#b1912c", azul="#287bc7", claro="#f5efc4", branco="#ffffff", preto="#101010", cinza="#808080", amarelo="#ffe600", vermelho="#e01b24")
def rgb4(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def lum4(c): f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4; return sum(k * f(v / 255) for k, v in zip((.2126, .7152, .0722), c))
def razao(a, b): x, y = sorted((lum4(a) + .05, lum4(b) + .05), reverse=True); return x / y
def acento(h, espera=2.5):
    """a escolha manual de Configurações › Cores. O plasma-apply-colorscheme avisa os programas antes de gravar (a cor só valeria
    na troca seguinte); aqui vai o serviço que o próprio Plasma usa, com a opção "do papel de parede" desligada em seguida"""
    k = "kwriteconfig6 --file kdeglobals --group General --key accentColorFromWallpaper "
    ui(f"{k} true; busctl --user call org.kde.plasmashell.accentColor /AccentColor org.kde.plasmashell.accentColor setAccentColor u {0xff000000 + int(h[1:], 16)}; sleep 0.4; {k} false", mostra=False); time.sleep(espera)
def cor_nova():
    """a cor vem no mesmo pacote da bandeja: aqui só se confere"""
    r = vm("pacman -Q serraos-pure-glass", mostra=False)[1]; confere("cor e bandeja num pacote só", "0.7.7-1" in r, r)
def recebido(): r = vm("journalctl --user -b --no-pager -o cat | grep 'serraos-painel: destaque' | tail -n 1", mostra=False)[1].split(); return (r[2], r[4]) if len(r) > 4 else ("", "")
CX, CY = 2560 - 15 - 374, 44                                                                    # a Central
def abre_central(): longe(); clicar(*BOTAO); time.sleep(1.1); parado_painel()
def fecha_central(): fechar_painel(); time.sleep(0.5)
def pega(im, x, y): q = ImageStat.Stat(im.crop((x - 1, y - 1, x + 2, y + 2))); return tuple(round(v) for v in q.mean)
def pixels():
    """as cores de verdade na tela: disco, chave, barra e o que está ao lado, na Central e na Mídia"""
    abre_central(); tiro("p"); im = Image.open("p.ppm").convert("RGB"); fecha_central()
    P = dict(disco=pega(im, CX + 30, CY + 95), vizinho_disco=pega(im, CX + 18, CY + 69), barra=pega(im, CX + 60, CY + 304), trilho=pega(im, CX + 290, CY + 304), vizinho_barra=pega(im, CX + 200, CY + 281), chave=pega(im, CX + 316, CY + 165), vizinho_chave=pega(im, CX + 280, CY + 165))
    cena_t("video", pos=750); abre_(MI); x, y = pt4(cmd("onde", "Reproduzir"))[:2]; rx, ry, rw, _ = pt4(cmd("regua")); longe(); tiro("p"); im = Image.open("p.ppm").convert("RGB"); fecha_()
    P.update(botao=pega(im, x, y - 17), vizinho_botao=pega(im, x - 34, y), posicao=pega(im, rx - rw // 4, ry), trilho_m=pega(im, rx + rw // 4, ry), vizinho_pos=pega(im, rx - rw // 4, ry - 9)); return P
def pares(P, escuro):
    s = (17, 30, 41) if escuro else (255, 255, 255)
    return {"disco × vidro": razao(P["disco"], P["vizinho_disco"]), "chave × vidro": razao(P["chave"], P["vizinho_chave"]), "botão × vidro": razao(P["botao"], P["vizinho_botao"]), "barra × vidro": razao(P["barra"], P["vizinho_barra"]), "posição × vidro": razao(P["posicao"], P["vizinho_pos"]),
            "símbolo × disco": razao(P["disco"], s), "símbolo × botão": razao(P["botao"], s), "barra × trilho": razao(P["barra"], P["trilho"]), "posição × trilho": razao(P["posicao"], P["trilho_m"])}
def np_por(v):
    if np() != v: abre_central(); clicar(CX + 187, CY + 165); time.sleep(1); fecha_central()
def cena4(rot):
    """a mesma cena da prancha PC/04: Central, Mídia e Volume, nos dois temas, em Médio, com o dourado"""
    G = {}
    for t in ("claro", "escuro"):
        tema(t); acento(CORES4["dourado"]); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); np_por(True); tocadores(SERRA); cena_t("video", pos=750)
        abre_central(); F(f"{rot}-central-{t}", DIR); fecha_central(); np_por(False)
        for n, i in (("midia", MI), ("volume", VO), ("bluetooth", BT)): abre_(i); G[t, n] = lugar(medida()); F(f"{rot}-{n}-{t}", DIR); fecha_()
        clicar(1280, 20); time.sleep(1.2); F(f"{rot}-calendario-{t}", (1060, 0, 1500, 460)); teclas("esc"); time.sleep(0.6)
    return G
G4 = {}
def antes4(): G4["antes"] = cena4("p-antes"); tema("escuro")
def depois4():
    cor_nova(); G4["depois"] = cena4("p-depois")
    if "antes" in G4: confere("mesma geometria antes e depois da cor", G4["antes"] == G4["depois"], G4)
    log("geometria:", {" ".join(k): v for k, v in G4["depois"].items()})
    if "antes" not in G4: return
    # fora da cor, o desenho é o mesmo: comparar em cinza as peças que não levam destaque
    q = {t: igual(f"p-antes-volume-{t}", f"p-depois-volume-{t}", (90, 40, 580, 340), 24)[0] for t in ("claro", "escuro")}; confere("o Volume nativo não mudou", all(v < 400 for v in q.values()), q)
def origem():
    """de onde vem o destaque: o que está gravado, o que o Plasma mostra e o que cada painel recebe"""
    for t in ("claro", "escuro"):
        tema(t); acento(CORES4["dourado"]); g = vm("for k in AccentColor; do kreadconfig6 --file kdeglobals --group General --key $k; done; kreadconfig6 --file kdeglobals --group Colors:Window --key DecorationFocus; kreadconfig6 --file kdeglobals --group Colors:Selection --key BackgroundNormal", mostra=False)[1].split("\n")
        p = cmd("paleta"); r = recebido(); abre_(VO); foto("tr", 0.3); im = abrir_img("tr"); x, y, w, h = pt4(cmd("icone", VO)); tr = max((im.getpixel((x, yy)) for yy in range(33, 41)), key=lambda c: (c[0] - c[2])); fecha_()
        log(t, "gravado:", g, "· miniaplicativo nativo vê:", p, "· painéis do SerraOS recebem:", r, "· traço do topo na tela:", "#%02x%02x%02x" % tr)
        confere(f"{t}: a escolha manual foi gravada", g[0] == ",".join(str(v) for v in rgb4(CORES4["dourado"])), g)
        confere(f"{t}: o que os painéis recebem é o destaque escolhido, o mesmo que o Plasma dá aos seus", r[0] == CORES4["dourado"] and "destaque " + r[0] in p, f"{r} {p}")
def leitura():
    """pares medidos na tela, com preto e branco atrás do vidro; dourado nos quatro níveis e sem desfoque, as outras cores em Médio e Alto"""
    M = {}; tocadores(SERRA)
    for t in (os.environ.get("TEMA") or "claro escuro").split():
        tema(t); ui(DESF.format("loadEffect"), mostra=False)
        for fundo in ("branco", "preto", "cinza"):
            papel(f"{PAP}/{fundo}.png"); np_por(True)
            for nome, h in CORES4.items():
                if fundo == "cinza" and nome not in ("dourado", "azul"): continue
                acento(h, 2)
                for nv in ("off", "low", "medium", "high") if nome == "dourado" else ("medium", "high") if nome in ("vermelho", "amarelo", "azul") else ("medium",):
                    nivel(nv); P = pixels(); R = pares(P, t == "escuro"); log(t, fundo, nome, nv, {k: round(v, 3) for k, v in R.items()}, {k: "#%02x%02x%02x" % v for k, v in P.items()})
                    for k, v in R.items(): M.setdefault(k, []).append((v, t, fundo, nome, nv))
                nivel("medium")
            acento(CORES4["dourado"], 2); ui(DESF.format("unloadEffect"), mostra=False); time.sleep(2); P = pixels(); R = pares(P, t == "escuro"); log(t, fundo, "sem desfoque", {k: round(v, 3) for k, v in R.items()}); [M.setdefault(k, []).append((v, t, fundo, "dourado", "sem desfoque")) for k, v in R.items()]; ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5)
    for k, L in M.items(): log("mínimos,", k, [(round(v, 4), *r) for v, *r in sorted(L)[:4]], "de", len(L))
    G = [k for k in M if "× vidro" in k]; confere("barra, botão, disco, chave e posição: pelo menos 3:1 com o vidro em todos os casos", all(min(M[k])[0] >= 3 for k in G), {k: min(M[k]) for k in G})
    log("cenas medidas:", len(next(iter(M.values())))); B = [r for k in ("barra × trilho", "posição × trilho") for r in M[k]]; confere("barra contra o trilho: pelo menos 3:1 em todos os casos, também sobre branco e preto", min(B)[0] >= 3, min(B))
    S = [k for k in M if k.startswith("símbolo")]; confere("símbolo em cima do botão e do disco: pelo menos 4,5:1", all(min(M[k])[0] >= 4.5 for k in S), {k: min(M[k]) for k in S})
    papel(MANTIQUEIRA); tema("escuro"); np_por(False)
def troca4():
    """a cor muda com o painel aberto e na primeira reabertura; manual, do papel de parede, por tema e na troca automática"""
    tocadores(SERRA); cena_t("video", pos=750); tema("claro"); E = {}
    acento(CORES4["dourado"]); abre_(MI); x, y = pt4(cmd("onde", "Reproduzir"))[:2]; longe(); Q = lambda: (tiro("p"), pega(Image.open("p.ppm").convert("RGB"), x, y - 17))[1]
    a = Q(); acento(CORES4["azul"]); b = Q(); F("q-aberto-azul", DIR); fecha_(); abre_(MI); longe(); c = Q(); fecha_(); confere("Mídia aberta: a cor troca na hora, e a reabertura vem igual", a[0] > a[2] and b[2] > b[0] and max(abs(i - j) for i, j in zip(b, c)) <= 2, (a, b, c))
    acento(CORES4["dourado"]); abre_central(); foto("c1", 0.2); acento(CORES4["vermelho"]); foto("c2", 0.2); p1, p2 = (abrir_img(k).getpixel((CX + 30, CY + 95)) for k in ("c1", "c2")); confere("Central aberta: a cor troca na hora", aberta() and p1 != p2 and p2[0] > p2[1] + 60, (p1, p2)); fecha_central()
    # do papel de parede, como vem de fábrica
    ui("kwriteconfig6 --file kdeglobals --group General --key accentColorFromWallpaper --notify true", mostra=False); P = []
    for p in (f"{PAP}/listras.png", MANTIQUEIRA): papel(p); time.sleep(5); P.append((recebido()[0], cmd("paleta").split()[1]))
    confere("destaque tirado do papel de parede: os painéis recebem o mesmo que o Plasma", all(a == b for a, b in P), P)
    for t in ("escuro", "claro"): tema(t); E[t] = (recebido()[0], cmd("paleta").split()[1], estilo()[0]); abre_(MI); F(f"q-papel-{t}", DIR); fecha_()
    confere("troca manual de tema: continua igual ao Plasma", all(a == b for a, b, _ in E.values()), E)
    # a troca automática do KDE, com o relógio adiantado, e um painel aberto
    vm("systemd-run --user --wait --pipe --collect -q -p ExitType=cgroup bash -c 'QT_QPA_PLATFORM=wayland timeout 20 serraos-aparencia --tema auto'; sudo timedatectl set-ntp false; sudo systemctl stop systemd-timesyncd 2>/dev/null; sudo timedatectl set-time '2026-12-29 13:00:00'", mostra=False); time.sleep(25); nivel("high"); A = [(estilo()[0], recebido()[0], cmd("paleta").split()[1])]
    vm("sudo timedatectl set-time '2026-12-29 18:40:00'", mostra=False); time.sleep(25); abre_(MI); vm("sudo timedatectl set-time '2026-12-29 21:00:00'", mostra=False); time.sleep(40); F("q-automatico-noite", DIR); A.append((estilo()[0], recebido()[0], cmd("paleta").split()[1])); fecha_()
    confere("troca automática claro → escuro: estilo no nível certo e a mesma cor do Plasma", A[0][0] == "serraos-dock-claro-high" and A[1][0] == "serraos-dock-escuro-high" and all(b == c for _, b, c in A), A)
    vm(f"sudo date -s @{int(time.time())}; sudo timedatectl set-ntp true; sleep 3; date"); tema("escuro"); nivel("medium")
def simula_saida():
    vm("cat > ~/saida-simulada.sh <<'S'\ndbus-test-tool echo --session --name=org.kde.Shutdown & p=$!\nsleep 2\nnotify-send --wait -t 0 -a KWin -h string:x-kde-eventId:cancellogout 'Saida simulada' 'So do ensaio'\nkill $p\nS\nsystemd-run --user --collect -q --unit=saida-simulada bash /home/teste/saida-simulada.sh", mostra=False); time.sleep(5)
def fim_simula(): vm("systemctl --user stop saida-simulada; pkill -x notify-send; pkill -x dbus-test-tool; true", mostra=False); time.sleep(2)
def estados4():
    """calendário, foco, chave ligada, aviso de saída (simulado, sem encerrar nada) e miniatura com mídia"""
    fx(pag(*A), 20)
    for t, c in (("claro", "dourado"), ("escuro", "dourado"), ("claro", "vermelho")):
        s = f"{t}-{c}"; tema(t); acento(CORES4[c]); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); R = (1060, 0, 1500, 460)
        clicar(1280, 20); time.sleep(1.2); F(f"s-cal-hoje-{s}", R); teclas("right", "right"); F(f"s-cal-foco-{s}", R); teclas("esc"); time.sleep(0.6)
        np_por(True); abre_central(); teclas("tab", "tab", "tab"); F(f"s-central-foco-{s}", DIR); fecha_central(); np_por(False)
        simula_saida(); abre_central(); F(f"s-saida-{s}", DIR); log("aviso de saída:", ultima()); fecha_central(); fim_simula(); teclas("esc")
        W = icone("Oceano"); pairar(W, 2.2); n = f"s-mini-{s}"; foto(n, 0.3); recortar(n, (W[0] - 300, 1090, W[0] + 300, 1440)); longe()
    fx_fim(); tema("escuro"); acento(CORES4["dourado"])
def externo():
    """um estilo de fora escolhido com a prova ligada: a automação cede, e a volta não apaga a escolha"""
    n = vm("for d in ~/.local/share/plasma/desktoptheme/serraos-dock-*; do python3 -c \"import json,sys; k=json.load(open(sys.argv[1]+'/metadata.json'))['KPlugin']; print(k['Id'], '·', k['Name'])\" $d; done; plasma-apply-desktoptheme --list-themes", mostra=False)[1]; log(n); confere("as oito variantes têm nome próprio", len({l.split(" · ", 1)[1] for l in n.splitlines() if l.startswith("serraos-dock-") and " · " in l}) == 8, n)
    ui("plasma-apply-desktoptheme breeze-dark"); time.sleep(3); chave = lambda: vm("grep -A3 '^.Theme' ~/.config/plasmarc", mostra=False)[1]; k0 = chave(); d0 = estilo()[0]
    for nv in ("off", "high"): nivel(nv)
    p = cmd("paleta"); r = recebido(); confere("com estilo externo: a automação cede e não reescreve nada", "name=breeze-dark" in chave() and chave() == k0 and estilo()[0] == d0, f"{chave()} {d0} → {estilo()[0]}"); log("com breeze-dark, o Plasma vê:", p, "e os painéis recebem:", r); abre_(MI); F("t-externo-midia", DIR); fecha_(); abre_central(); F("t-externo-central", DIR); fecha_central()
    r = prova_b("voltar"); confere("voltar mantém o estilo escolhido pelo usuário", "voltaram a ser os do Plasma" in r and "name=breeze-dark" in chave() and "serraos-dock-" not in vm("ls ~/.local/share/plasma/desktoptheme 2>/dev/null", mostra=False)[1], f"{r} {chave()}"); F("t-externo-depois", DIR)
    nivel("medium"); vm("kwriteconfig6 --file plasmarc --group Theme --key name --delete"); reabrir(); r = prova_b("ativar"); confere("ligar de novo depois disso", "Pronto: os painéis da bandeja" in r, r)
def finos():
    """texto e símbolos finos em destaque, com preto e branco atrás: hoje (com outro dia escolhido), Não perturbe ligado e repetir ligado"""
    M = {}; tocadores(SERRA)
    def par(im, cx, n=6):
        """a cor do fundo da peça (a mais comum) e a do traço (a mais distante dela)"""
        q = im.crop(cx).convert("RGB"); L = q.getcolors(100000); f = max(L)[1]; d = lambda c: sum(abs(a - b) for a, b in zip(c, f)); t = sorted((c for _, c in L), key=d)[-n:]; return max(razao(c, f) for c in t), "#%02x%02x%02x" % f, "#%02x%02x%02x" % max(t, key=lambda c: razao(c, f))
    for t in (os.environ.get("TEMA") or "claro escuro").split():
        tema(t); ui(DESF.format("loadEffect"), mostra=False)
        for fundo in ("branco", "preto", "cinza", "paisagem"):
            papel(MANTIQUEIRA if fundo == "paisagem" else f"{PAP}/{fundo}.png"); np_por(True)
            for cor_, nv in (("dourado", "off"), ("dourado", "low"), ("dourado", "medium"), ("dourado", "high"), ("azul", "medium"), ("azul", "high"), ("vermelho", "high")):
                acento(CORES4[cor_], 1.5); nivel(nv); s = f"{t}-{fundo}-{cor_}-{nv}"
                clicar(1280, 20); time.sleep(1.1); teclas("right" if fundo == "branco" else "left"); tiro("p"); im = Image.open("p.ppm").convert("RGB"); teclas("esc"); time.sleep(0.5); im.crop((1060, 0, 1500, 460)).save(f"{PRE}f-cal-{s}.png")
                x, y = HOJE(); M["hoje", s] = par(im, (x - 11, y - 9, x + 11, y + 9))
                abre_central(); tiro("p"); im = Image.open("p.ppm").convert("RGB"); fecha_central(); im.crop((CX, CY, CX + 374, CY + 400)).save(f"{PRE}f-central-{s}.png"); M["não perturbe", s] = par(im, (CX + 29, CY + 155, CX + 51, CY + 175))
                cena_t("video", pos=750); abre_(MI); nomes = cmd("nomes")
                if "Repetindo" not in nomes: toca("onde", "Repetir")
                r = cmd("onde", "Repetindo a faixa" if "Repetindo a faixa" in cmd("nomes") else "Repetindo a lista"); x, y = pt4(r)[:2]; longe(); tiro("p"); im = Image.open("p.ppm").convert("RGB"); fecha_(); im.crop(DIR).save(f"{PRE}f-midia-{s}.png"); M["repetir", s] = par(im, (x - 10, y - 10, x + 10, y + 10))
                log(s, {k: (round(v[0], 3), *v[1:]) for k, v in ((k, M[k, s]) for k in ("hoje", "não perturbe", "repetir"))})
    for k in ("hoje", "não perturbe", "repetir"):
        L = sorted((v[0], s) for (q, s), v in M.items() if q == k); log("mínimos,", k, [(round(a, 3), b) for a, b in L[:4]], "de", len(L)); U, X = [x for x in L if "-branco-" not in x[1] and "-preto-" not in x[1]], [x for x in L if "-branco-" in x[1] or "-preto-" in x[1]]
        # sem fundo próprio (0.7.7): nos extremos fica o que dá sem perder a cor; por nível, para o relatório
        log(k, "por condição:", {f"{t_} {nv_} {e_}": round(min([x[0] for x in L if x[1].startswith(t_) and x[1].endswith(nv_) and (("-branco-" in x[1] or "-preto-" in x[1]) == (e_ == "extremo"))] or [0]), 2) for t_ in ("claro", "escuro") for nv_ in ("off", "low", "medium", "high") for e_ in ("comum", "extremo") if any(x[1].startswith(t_) for x in L)})
        confere(f"{k}: em fundos comuns, pelo menos {'4,2' if k == 'repetir' else '4,5'}:1", U[0][0] >= (4.2 if k == "repetir" else 4.5), U[0]); confere(f"{k}: com branco ou preto puros atrás, pelo menos 3:1", X[0][0] >= 3, X[0])
    nivel("medium"); papel(MANTIQUEIRA); tema("escuro"); np_por(False)
def aparelhos():
    """a página Bluetooth da Central: "Conectar" e "Desconectar" em destaque, com preto e branco atrás"""
    bluez(3); time.sleep(3); M = {}
    for t in ("claro", "escuro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False)
        for fundo in (f"{PAP}/branco.png", f"{PAP}/preto.png", MANTIQUEIRA):
            papel(fundo); f = os.path.basename(fundo).split(".")[0]
            for cor_, nv in (("dourado", "off"), ("dourado", "medium"), ("dourado", "high"), ("azul", "high")) if fundo != MANTIQUEIRA else (("dourado", "medium"),):
                acento(CORES4[cor_], 1.5); nivel(nv); abre_central(); clicar(CX + 270, CY + 96); time.sleep(1.2); mover(1200, 900); time.sleep(0.6); tiro("p"); im = Image.open("p.ppm").convert("RGB"); fecha_central(); n = f"{t}-{f}-{cor_}-{nv}"; im.crop((CX, CY, CX + 374, CY + 420)).save(f"{PRE}g-aparelhos-{n}.png")
                # a cor do texto em destaque é conhecida pela conta; o fundo é o mais comum em volta dela
                a = Counter_(im, (CX + 250, CY + 100, CX + 359, CY + 300)); M[n] = a; log(n, a)
    tema("escuro"); nivel("medium"); papel(MANTIQUEIRA)
def Counter_(im, cx):
    """linhas de texto na coluna da direita: para cada uma, o contraste do traço mais forte com o fundo mais comum da linha"""
    R = []; x0, y0, x1, y1 = cx
    for y in range(y0, y1 - 14, 2):
        q = im.crop((x0 + 20, y, x1 - 18, y + 14)); L = q.getcolors(100000); f = max(L)[1]; c = max((c for _, c in L), key=lambda c: razao(c, f)); r = razao(c, f)
        if r > 2 and max(L)[0] > 300: R.append((round(r, 3), y - y0, "#%02x%02x%02x" % f, "#%02x%02x%02x" % c))
    return sorted(R, reverse=True)[:6]
def HOJE():
    """o centro da casa de hoje, na grade do calendário (sete colunas a partir do domingo)"""
    import datetime as D_
    h = D_.date.fromisoformat(vm("date +%F", mostra=False)[1].strip()); p = D_.date(h.year, h.month, 1); n = (p.weekday() + 1) % 7 + h.day - 1
    return round(1280 - 176 + 40 + n % 7 * 45.3), round(150 + n // 7 * 37)
def pacote_():
    """a atualização como no PC: entra o pacote; sem ligar nada, só a cor muda; depois a bandeja, num passo; e a volta"""
    guardar("base6"); tema("claro"); acento(CORES4["dourado"]); abre_central(); F("p-075-central", DIR); fecha_central(); guardar("base6"); r = prova_pacote(); confere("0.7.5-1 → 0.7.7-1, sem componente de prova", "0.7.7-1" in r and "prova" not in vm("pacman -Qlq serraos-pure-glass | grep -i prova; pacman -Qq | grep prova", mostra=False)[1], r); vm("echo 'serraos.painel.debug=true' >> ~/.config/QtProject/qtlogging.ini", mostra=False); reabrir()
    tocadores(SERRA); cena_t("video", pos=750); abre_(MI); F("p-so-pacote-midia", DIR); q = cmd("quem", MI); fecha_(); confere("só com o pacote novo a Mídia é a do Plasma, inteira", "serraos-midia" not in q, q); e = prova_b("estado"); confere("o estado diz como ligar", "bandeja ativar" in e, e)
def fora_de_ordem():
    """voltar o pacote antes de desligar a bandeja (como ao iniciar uma cópia antiga do sistema): a cópia do comando desfaz"""
    r = prova_b("ativar"); confere("ligada de novo", "Pronto: os painéis" in r, r); nivel("high"); T0 = gravado(); x = antiga(); reabrir(); abre_(VO); F("v-fora-de-ordem", ALTA); log("sem desligar antes:", x, medida(), estilo()); fecha_()
    r = ui("bash ~/.local/share/serraos-pure-glass/volta-da-bandeja bandeja voltar", 120)[1]; time.sleep(18); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); nivel("medium"); tema("claro"); novo_login(); som(); guardar("depois"); d = limpa6("base6", "depois"); confere("desfeita com o pacote antigo já instalado: tudo como no começo", "voltaram a ser os do Plasma" in r and d == [] and estilo()[0] == "serraos-dock-claro" and "serraos-dock-" not in vm("ls ~/.local/share/plasma/desktoptheme 2>/dev/null", mostra=False)[1], f"{r} {d} {estilo()}")
def antiga(): return vm("sudo pacman -U --noconfirm ~/serraos-pure-glass-0.7.5-1-x86_64.pkg.tar.zst 2>&1 | tail -n 1; pacman -Q serraos-pure-glass; ls /usr/lib/qt6/qml/org/serraos /usr/share/serraos/pure-glass", mostra=False)[1]
def limpa6(a, b): return [l for l in compara(a, b).splitlines() if not any(x in l for x in ("comando=", "Transparencia", "accentColor", "][Configuration][General]", "[Materiais]", "AccentColor", "LookAndFeelPackage"))]
def volta4():
    """a volta normal: desliga a bandeja, reinstala a 0.7.5-1 e confere"""
    acento(CORES4["dourado"]); custo("parado, com a cor e a bandeja"); conta = lambda: len(vm("journalctl --user -b --no-pager -o cat | grep 'serraos-painel: destaque'", mostra=False)[1].splitlines()); n = conta(); time.sleep(20); confere("parado, nada é relido", n == conta(), n)
    r = prova_b("voltar"); e = prova_b("estado"); abre_central(); F("u-so-cor-central", DIR); fecha_central(); confere("bandeja desligada: os painéis são os do Plasma, sem sobras", "voltaram a ser os do Plasma" in r and "do Plasma (" in e and vm("ls ~/.local/share/plasma/desktoptheme 2>/dev/null; ls ~/.local/share/serraos-pure-glass | grep bandeja", mostra=False)[1].strip() == "", f"{r} {e}")
    x = antiga(); tema("claro"); reabrir(); guardar("depois"); d = limpa6("base6", "depois"); confere("volta à 0.7.5-1, com a configuração do começo", "0.7.5-1" in x and "bandeja" not in x and "estilos" not in x and d == [], f"{x} {d}"); abre_central(); F("u-volta-central", DIR); P = abrir_img("u-volta-central").getpixel((CX + 30 - 1980, CY + 95)); fecha_central(); confere("a Central volta ao azul da 0.7.5", P[2] > P[0], P); erros("volta"); prova_pacote(); reabrir()
def mesma_cara():
    """uma cena por tema na candidata: destaque e opacidade em pixels, logo no começo"""
    R = {}
    for t in ("claro", "escuro"):
        tema(t); acento(CORES4["dourado"]); ui(DESF.format("loadEffect"), mostra=False); np_por(True); tocadores(SERRA); P = pixels(); R[t] = {k: round(v, 2) for k, v in pares(P, t == "escuro").items()}; log(t, R[t], {k: "#%02x%02x%02x" % v for k, v in P.items()}); quer = (0x73, 0x5e, 0x1d) if t == "claro" else (0xde, 0xc7, 0x7c)
        confere(f"{t}: disco e botão no tom A aprovado, cheios", all(max(abs(a - b) for a, b in zip(P[k], quer)) <= 1 for k in ("disco", "botao")), P["disco"])
    np_por(False); tema("escuro")
EXTRAS4 = [("base4", lambda: guardar("base4")), ("antes4", antes4), ("cor", cor_nova), ("depois4", depois4), ("origem", origem), ("leitura", leitura), ("troca4", troca4), ("estados4", estados4), ("externo", externo), ("volta4", volta4), ("finos", finos), ("pacote", pacote_), ("fora", fora_de_ordem), ("cara", mesma_cara), ("aparelhos", aparelhos)]
