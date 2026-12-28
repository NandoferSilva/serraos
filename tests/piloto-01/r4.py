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
    r = vm("cd ~ && curl -fsSO http://10.0.2.2:8099/serraos-pure-glass-cor.pkg.tar.zst && sudo pacman -U --noconfirm ~/serraos-pure-glass-cor.pkg.tar.zst 2>&1 | tail -n 2; pacman -Q serraos-pure-glass; grep -q serraos.painel ~/.config/QtProject/qtlogging.ini || echo 'serraos.painel.debug=true' >> ~/.config/QtProject/qtlogging.ini")[1]
    confere("a cor entra por cima da 0.7.5", "0.7.5.1" in r, r[-200:]); reabrir()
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
    for t in ("claro", "escuro"):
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
    B = [r for k in ("barra × trilho", "posição × trilho") for r in M[k] if r[4] in ("off", "sem desfoque") or r[2] == "cinza"]; confere("barra contra o trilho: pelo menos 3:1 no sólido e sobre cinza", min(B)[0] >= 3, min(B))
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
    r = prova_b("voltar"); confere("voltar mantém o estilo escolhido pelo usuário", "Prova desligada" in r and "name=breeze-dark" in chave() and "serraos-dock-" not in vm("ls ~/.local/share/plasma/desktoptheme 2>/dev/null", mostra=False)[1], f"{r} {chave()}"); F("t-externo-depois", DIR)
    nivel("medium"); vm("kwriteconfig6 --file plasmarc --group Theme --key name --delete"); reabrir(); r = prova_b("ativar"); confere("ligar de novo depois disso", "Prova ligada" in r, r)
def volta4():
    """a volta normal: desliga a prova, reinstala a 0.7.5 e confere"""
    acento(CORES4["dourado"]); custo("parado, com a cor e a prova"); n = len(vm("journalctl --user -b --no-pager -o cat | grep 'serraos-painel: destaque'", mostra=False)[1].splitlines()); time.sleep(20); m = len(vm("journalctl --user -b --no-pager -o cat | grep 'serraos-painel: destaque'", mostra=False)[1].splitlines()); confere("parado, nada é relido", n == m, (n, m))
    r = prova_b("voltar"); x = vm("sudo pacman -Rns --noconfirm serraos-prova-bandeja 2>&1 | tail -n 1; sudo pacman -U --noconfirm ~/serraos-pure-glass-0.7.5-1-x86_64.pkg.tar.zst 2>&1 | tail -n 1; pacman -Q serraos-pure-glass; ls /usr/lib/qt6/qml/org/serraos/painel")[1]; reabrir(); guardar("depois"); d = [l for l in compara("base4", "depois").splitlines() if "comando=" not in l and "Transparencia" not in l and "accentColor" not in l and "][Configuration][General]" not in l and "[Materiais]" not in l]
    confere("volta à 0.7.5-1, com a configuração do começo", "0.7.5-1" in x and "derivar.js" not in x and d == [], f"{x} {d}"); abre_central(); F("u-volta-central", DIR); P = abrir_img("u-volta-central").getpixel((CX + 30 - 1980, CY + 95)); fecha_central(); confere("a Central volta ao azul da 0.7.5", P[2] > P[0], P); erros("volta")
EXTRAS4 = [("base4", lambda: guardar("base4")), ("antes4", antes4), ("cor", cor_nova), ("depois4", depois4), ("origem", origem), ("leitura", leitura), ("troca4", troca4), ("estados4", estados4), ("externo", externo), ("volta4", volta4)]
