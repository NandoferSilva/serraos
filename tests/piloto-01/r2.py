"""Piloto 01, rodada 2: a transparência fora da bandeja, a ação de um aviso, a volta e os rótulos a 150%.
Entra em prova.py, depois das partes da rodada 1. Os pontos medidos ficam longe de texto, borda e sombra."""
SUP = ("krunner", "area", "aviso", "osd", "tempo")
PONTO = dict(krunner=(1077, 168), area=(1326, 1064), aviso=(2282, 1300), osd=(1273, 946), tempo=(120, 205))
CORTE = dict(krunner=(900, 0, 1660, 620), area=(980, 580, 1980, 1320), aviso=(2140, 1160, 2560, 1440), osd=(1100, 880, 1460, 1000), tempo=(0, 0, 620, 440))
SOLIDO = dict(claro=(0xF0, 0xF4, 0xF7), escuro=(0x26, 0x33, 0x3F))
ESPERADO = dict(escuro=dict(off=1, low=.844, medium=.792, high=.74), claro=dict(off=1, low=.844, medium=.753, high=.714))
def avisa(titulo="Novo vídeo", tempo=0, extra="-A ver=Abrir"): vm(f"systemd-run --user --collect -q --unit=aviso-{N[0]}-{int(time.time())} notify-send -t {tempo} -a 'Serra Filmes' -i firefox {extra} '{titulo}' 'Luz da manhã na Mantiqueira'", mostra=False)
def sem_avisos(): ui("for i in $(seq 1 150); do busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $i; done", mostra=False)
def poe(s):
    if s == "krunner": longe(); teclas("alt+spc"); time.sleep(1.2); digitar("sys"); time.sleep(1.8)
    elif s == "area": mover(1000, 600); time.sleep(0.6); mover(1002, 601); time.sleep(0.4); teclas("meta_l+v"); time.sleep(1.4)
    elif s == "aviso": longe(); avisa(); time.sleep(1.6)
    elif s == "osd": ui("busctl --user call org.kde.plasmashell /org/kde/osdService org.kde.osdService volumeChanged i 50", mostra=False); time.sleep(0.7)
    elif s == "tempo": clicar(60, 20); time.sleep(1.4)
def tira(s):
    if s in ("krunner",): teclas("esc", "esc")
    elif s in ("area", "tempo"): teclas("esc")
    elif s == "aviso": sem_avisos()
    elif s == "osd": time.sleep(1.8)
    time.sleep(0.7)
def cor(s):
    """a cor no ponto da superfície, e se ali não há texto nem borda (5×5 px iguais)"""
    x, y = PONTO[s]
    if s == "area":         # ela nasce junto do ponteiro: o ponto sai do lugar em que a janela está de fato
        j = consulta('for (const w of workspace.stackingOrder) if (w.caption.indexOf("transferência") >= 0) SAI(Math.round(w.frameGeometry.x) + " " + Math.round(w.frameGeometry.y));')
        if j: x, y = (int(v) + d for v, d in zip(j[-1].split()[-2:], (326, 464)))
    tiro("p"); im = Image.open("p.ppm").convert("RGB"); q = ImageStat.Stat(im.crop((x - 2, y - 2, x + 3, y + 3))); return tuple(round(v) for v in q.mean), max(q.stddev) < 2.5
def cor_ao_abrir(s): poe(s); c = cor(s); tira(s); return c[0]
def solido(c, t): return max(abs(a - b) for a, b in zip(c, SOLIDO[t])) <= 1
def estilo(): return vm("kreadconfig6 --file ~/.config/kdedefaults/plasmarc --group Theme --key name; grep -c '^name=' ~/.config/plasmarc", mostra=False)[1].split()
def escolha(): return vm("kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia", mostra=False)[1].strip()
def forcas():
    """a força do material em cada superfície, nível e tema: a mesma região sobre papel branco e preto"""
    copia_area(); R = {}; ruim = []
    for t in ("escuro", "claro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False)
        for p in ("branco", "preto"):
            papel(f"{PAP}/{p}.png")
            for nv in ("off", "low", "medium", "high"):
                nivel(nv)
                for s in SUP:
                    poe(s); c, limpo = cor(s); tira(s); R[t, p, nv, s] = c
                    if not limpo: ruim.append((t, p, nv, s, c))
            log(t, p, estilo())
    for t in ("escuro", "claro"):
        for s in SUP:
            V = {nv: round(1 - sum(a - b for a, b in zip(R[t, "branco", nv, s], R[t, "preto", nv, s])) / 765, 3) for nv in ("off", "low", "medium", "high")}
            confere(f"{t}, {s}: Desativado sólido desde a abertura, com o desfoque ligado", V["off"] == 1 and solido(R[t, "branco", "off", s], t), f"{V} cor {R[t, 'branco', 'off', s]}")
            confere(f"{t}, {s}: Baixo, Médio e Alto com a força da bandeja", all(abs(V[n] - ESPERADO[t][n]) <= .02 for n in ("low", "medium", "high")), V)
    log("pontos com variação:", ruim); nivel("medium"); tema("escuro"); papel(MANTIQUEIRA)
def retratos():
    """as mesmas janelas sobre o papel detalhado"""
    for t in ("escuro", "claro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); copia_area()
        for nv in ("off", "low", "medium", "high"):
            nivel(nv)
            for s in SUP: poe(s); F(f"a-{s}-{t}-{nv}", CORTE[s], 0.05); tira(s)
    nivel("medium"); tema("escuro")
def ciclos():
    """Médio → Desativado → Alto com a janela aberta, quando ela continua aberta; nas outras, a primeira reabertura"""
    papel(f"{PAP}/branco.png"); copia_area(); nivel("medium")
    for s in ("krunner", "aviso", "tempo"):
        poe(s); C = [cor(s)[0]]
        for nv in ("off", "high"): nivel(nv); C.append(cor(s)[0])
        F(f"b-{s}-aberto", CORTE[s]); tira(s); C.append(cor_ao_abrir(s)); nivel("medium"); C.append(cor_ao_abrir(s))
        confere(f"{s} aberto: Médio → Desativado → Alto na hora", solido(C[1], "escuro") and not solido(C[0], "escuro") and C[2][0] > C[0][0] + 5 and max(abs(a - b) for a, b in zip(C[2], C[3])) <= 2 and max(abs(a - b) for a, b in zip(C[0], C[4])) <= 2, C)
    for s in ("area", "osd"):
        C = []
        for nv in ("medium", "off", "high"):
            nivel(nv); poe(s); C.append(cor(s)[0]); Image.open("p.ppm").save(f"{PRE}b-{s}-{nv}.png"); log(s, nv, C[-1], "janelas:", consulta('for (const w of workspace.stackingOrder) SAI(w.resourceClass + " " + w.caption + " " + w.frameGeometry + (w.active ? " *" : ""));')); tira(s)
            if s == "area" and nv == "medium": log("segunda abertura:", cor_ao_abrir(s))
        confere(f"{s}: a primeira abertura depois de cada troca já vem certa", solido(C[1], "escuro") and C[2][0] > C[0][0] + 5 and not solido(C[0], "escuro"), C)
    # quanto tempo leva, com a janela aberta
    poe("aviso"); nivel("medium"); vm("systemd-run --user --collect -q --unit=troca timeout 20 serraos-aparencia --transparencia off", mostra=False); t0 = time.time(); T = []
    while time.time() - t0 < 3: a = round(time.time() - t0, 2); T.append((a, cor("aviso")[0]))
    log("troca com o aviso aberto:", T); tira("aviso"); nivel("medium"); papel(MANTIQUEIRA)
def perda():
    """o desfoque some e volta; a escolha não muda"""
    papel(f"{PAP}/branco.png")
    for nv in ("high", "off"):
        nivel(nv); e0 = (escolha(), estilo()); a = {s: cor_ao_abrir(s) for s in SUP}; poe("aviso"); aberto = [cor("aviso")[0]]
        ui(DESF.format("unloadEffect"), mostra=False); time.sleep(2); aberto.append(cor("aviso")[0]); tira("aviso"); b = {s: cor_ao_abrir(s) for s in SUP}; e1 = (escolha(), estilo())
        if nv == "high": [(poe(s), F(f"c-{s}-sem-desfoque", CORTE[s], 0.05), tira(s)) for s in ("krunner", "aviso")]
        poe("aviso"); ui(DESF.format("loadEffect"), mostra=False); time.sleep(2); aberto.append(cor("aviso")[0]); tira("aviso"); c = {s: cor_ao_abrir(s) for s in SUP}; e2 = (escolha(), estilo())
        vidro = nv == "high"
        confere(f"{nv}: sem desfoque, tudo sólido", all(solido(x, "escuro") for x in b.values()) and solido(aberto[1], "escuro"), b)
        confere(f"{nv}: o desfoque volta e respeita a escolha", all(solido(x, "escuro") != vidro for x in list(a.values()) + list(c.values())) and a == c and aberto[0] == aberto[2], f"antes {a} depois {c} aviso aberto {aberto}")
        confere(f"{nv}: a preferência continua a mesma", e0 == e1 == e2 and e0[0] == nv, (e0, e1, e2))
    nivel("medium"); papel(MANTIQUEIRA)
def temas():
    """claro ↔ escuro com Desativado escolhido: a troca de tema grava o nome-base; aparece vidro no meio?"""
    papel(f"{PAP}/listras.png"); nivel("off")
    for t in ("claro", "escuro"):
        poe("aviso"); vm(f"systemd-run --user --collect -q -p ExitType=cgroup --unit=tema-{t} -E QT_QPA_PLATFORM=wayland timeout 20 serraos-aparencia --tema {t}", mostra=False); t0 = time.time(); T = []
        while time.time() - t0 < 9: a = round(time.time() - t0, 2); T.append((a, cor("aviso")[0]))
        U = [T[0]] + [y for x, y in zip(T, T[1:]) if x[1] != y[1]]; log("aviso aberto durante a troca para", t, U); F(f"d-troca-{t}", CORTE["aviso"]); tira("aviso")
        C = {s: cor_ao_abrir(s) for s in SUP}; confere(f"Desativado continua valendo depois da troca para o {t}", all(solido(x, t) for x in C.values()) and estilo()[0] == f"serraos-dock-{t}-off", f"{C} {estilo()}")
    log(vm("journalctl --user -b --no-pager -o cat | grep 'serraos-bandeja: estilo' | tail -n 8")[1]); nivel("medium"); papel(MANTIQUEIRA)
def entrada():
    """entrar na sessão com Desativado já salvo: a primeira abertura de cada janela"""
    papel(f"{PAP}/branco.png"); nivel("off"); novo_login(); som(); time.sleep(3); log("estilo ao entrar:", estilo()); copia_area(); C = {}
    for s in SUP: C[s] = cor_ao_abrir(s)
    abre_(BT); m = medida(); tiro("p"); C["bandeja"] = Image.open("p.ppm").convert("RGB").getpixel((m["x"] + m["w"] // 2, m["y"] + m["h"] - 12)); fecha_()
    confere("sessão nova com Desativado salvo: a primeira abertura já é sólida", all(solido(x, "escuro") for x in C.values()), C)
    nivel("high"); novo_login(); som(); time.sleep(3); C = {s: cor_ao_abrir(s) for s in SUP}; confere("sessão nova com Alto salvo: vidro na primeira abertura", not any(solido(x, "escuro") for x in C.values()) and estilo()[0].endswith("-high"), f"{C} {estilo()}"); nivel("medium"); papel(MANTIQUEIRA)
def aviso_(rot):
    """Abrir leva ao destino uma vez só; o X não leva a lugar nenhum. O destino é uma pasta de teste no Dolphin e uma linha num arquivo"""
    vm("mkdir -p ~/'Luz da manhã' ~/'Maré alta'; cat > ~/avisa.sh <<'S'\n#!/bin/bash\nr=$(notify-send -t 0 -a 'Serra Filmes' -i firefox -A \"abrir=Abrir\" \"$1\" 'Novo vídeo na Mantiqueira')\necho \"resposta $1: ${r:-nenhuma}\" >> /tmp/respostas.txt\n[ \"$r\" = abrir ] && { echo \"$1\" >> /tmp/aberturas.txt; dolphin --new-window \"$HOME/$1\"; }\nS\nchmod +x ~/avisa.sh", mostra=False)
    def lido(): return vm("cat /tmp/respostas.txt 2>/dev/null; echo ---; cat /tmp/aberturas.txt 2>/dev/null; echo ---; " + ATIVA, mostra=False)[1]
    def zera(): vm("rm -f /tmp/respostas.txt /tmp/aberturas.txt; pkill dolphin; true", mostra=False); time.sleep(1)
    def manda(n): vm(f"systemd-run --user --collect -q ~/avisa.sh '{n}'", mostra=False); time.sleep(1.8)
    zera(); longe(); manda("Luz da manhã"); F(f"e-{rot}-aviso", CORTE["aviso"], 0.05); clicar(2494, 1300); time.sleep(4); r = lido(); F(f"e-{rot}-destino", (0, 0, 2560, 1440)); confere(f"{rot}: um clique em Abrir, uma abertura, no destino certo", r.split("---")[0].count("resposta") == 1 and r.split("---")[1].split("\n")[1:-1] == ["Luz da manhã"] and "Luz da manhã" in r.split("---")[2], r)
    foto("av", 0.2); zera(); manda("Luz da manhã"); clicar(2508, 1210); time.sleep(2.5); r = lido(); F(f"e-{rot}-fechado", CORTE["aviso"], 0.05); confere(f"{rot}: fechar pelo X não dispara a ação", "resposta Luz da manhã: nenhuma" in r and r.split("---")[1].strip() == "", r)
    zera(); manda("Luz da manhã"); manda("Maré alta"); F(f"e-{rot}-dois", (2140, 900, 2560, 1440), 0.05); clicar(2494, 1300); time.sleep(4); r = lido(); confere(f"{rot}: com dois avisos, só o clicado abre", len([x for x in r.split("---")[1].split("\n") if x.strip()]) == 1 and r.split("---")[0].count("resposta") == 1, r); sem_avisos(); time.sleep(1); zera()
def rotulos():
    """texto a 150%: o que fica cortado e por onde se lê inteiro"""
    texto_150(True); bluez(3); time.sleep(3)
    for n, i in (("bluetooth", BT), ("grade", None)):
        abre_(i) if i else (cmd("grade"), time.sleep(1.2)); r = cmd("cortados"); log(n, "cortados:", r); confere(f"150%, {n}: todo rótulo cortado tem o nome inteiro para leitor de tela", r == "nenhum" or "sem nome" not in r, r)
        F(f"f-{n}", ALTA)
        for k, p in enumerate(re.findall(r"@(\d+),(\d+),", r)): longe() if False else mover(int(p[0]), int(p[1])); time.sleep(1.6); F(f"f-{n}-dica-{k}", ALTA, 0.05)
        fecha_()
    # cada rótulo cortado da grade tem o conteúdo inteiro ao abrir o item: fica anotado pela foto acima
    texto_150(False)
def volta():
    """ativar de novo não troca a cópia do original; o estado diz o estilo em uso"""
    a = vm("cat ~/.local/share/serraos-pure-glass/bandeja-antes-0.7.6", mostra=False)[1]; nivel("off"); r = ui("serraos-pure-glass bandeja ativar", 60)[1]; e = ui("serraos-pure-glass estado", 60)[1]; b = vm("cat ~/.local/share/serraos-pure-glass/bandeja-antes-0.7.6; ls -la ~/.local/share/plasma/desktoptheme", mostra=False)[1]
    confere("ativar outra vez não muda nada", "já estão com o vidro" in r and b.startswith(a.strip()), r); confere("estado mostra a prova ligada e o estilo do nível", "Painéis da bandeja: do SerraOS" in e and "serraos-dock-escuro-off" in e, e); log(b)
    papel(f"{PAP}/branco.png"); log("KRunner com Desativado:", cor_ao_abrir("krunner")); papel(MANTIQUEIRA)
def depois():
    """desligada a prova: o estilo volta ao nome do tema e o KRunner, que não reinicia, volta ao desenho do Plasma"""
    e = estilo(); v = escolha(); confere("o nome do estilo volta ao do tema, e a preferência fica", e[0] == "serraos-dock-escuro" and v == "off", f"{e} {v}")
    copia_area(); [(poe(s), F(f"g-{s}", CORTE[s], 0.05), tira(s)) for s in SUP]; nivel("medium"); x = vm("ls ~/.local/share/plasma/desktoptheme 2>&1", mostra=False)[1]; log(x)
SETA = {"100": (2471, 20), "150": (2442, 20)}        # a seta da bandeja, em cada tamanho de texto
def grade_():
    """a grade aberta com a bandeja fechada, depois de cada painel: pelo clique na seta do topo, como o usuário faz"""
    for rot, texto in (("100", False), ("150", True)):
        if texto: texto_150(True); cena_t("video")
        H = {}
        for n, i in (("mídia", MI), ("bluetooth", BT), ("volume", VO), ("nada", None)):
            if i: abre_(i); fecha_()
            clicar(*SETA[rot]); time.sleep(1.2); m = medida(); H[n] = (m["qual"], m["vis"], *lugar(m)); F(f"h-grade-{rot}-{n}", DIR); fecha_()
        cmd("grade"); time.sleep(1); H["vindo de outro"] = None; abre_(BT); cmd("grade"); time.sleep(1.2); m = medida(); H["vindo de outro"] = (m["qual"], m["vis"], *lugar(m)); fecha_()
        confere(f"{rot}%: a grade tem a mesma altura venha de onde vier", len(set(H.values())) == 1 and H["nada"][:4] == ("grade", True, 44, 15), H)
    texto_150(False)
def outras():
    """o que não passa pelo material dos painéis: a dica de um símbolo do topo e o Alt+Tab"""
    vm("systemd-run --user --collect -q konsole; systemd-run --user --collect -q dolphin", mostra=False); time.sleep(5); x, y = pt4(cmd("icone", VO))[:2]
    for t in ("escuro", "claro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False)
        for nv in ("off", "medium"):
            nivel(nv); mover(x, y); time.sleep(1.8); F(f"i-dica-{t}-{nv}", (2100, 0, 2560, 200), 0.05); longe(); time.sleep(0.8)
            K = lambda d, k: qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "key", "data": {"down": d, "key": {"type": "qcode", "data": k}}}]}})
            K(True, "alt"); time.sleep(0.1); K(True, "tab"); K(False, "tab"); time.sleep(1.2); F(f"i-alt-{t}-{nv}", (0, 0, 2560, 1440), 0.05); K(False, "alt"); time.sleep(0.8)
    vm("pkill konsole; pkill dolphin", mostra=False); tema("escuro"); D = {}
    for nv in ("off", "medium"):
        for p in ("branco", "preto"): nivel(nv); papel(f"{PAP}/{p}.png"); mover(x, y); time.sleep(1.8); tiro("p"); D[nv, p] = Image.open("p.ppm").convert("RGB").getpixel((x + 60, 130)); longe(); time.sleep(0.8)
    log("dica de símbolo, mesma região:", D, {nv: round(1 - (D[nv, "branco"][0] - D[nv, "preto"][0]) / 255, 3) for nv in ("off", "medium")}); nivel("medium"); papel(MANTIQUEIRA)
def cidade(rot):
    """de onde vem a cidade do Tempo, com e sem a prova"""
    log(rot, "cidade:", vm("grep -nE '^(lugar|provedor|\\[Containments.*28)' ~/.config/plasma-org.kde.plasma.desktop-appletsrc; cat ~/.config/serraos-topo-livrerc", mostra=False)[1]); poe("tempo"); F(f"j-tempo-{rot}", CORTE["tempo"], 0.05); tira("tempo")
def cidade0(): cidade("0-antes"); reabrir(); cidade("0-reinicio"); novo_login(); som(); time.sleep(3); cidade("0-sessao")
def primeiras(rot):
    """a primeira abertura do Tempo depois de cada início do Plasma: a cidade gravada aparece?"""
    for k in range(5): reabrir(16); poe("tempo"); F(f"k-tempo-{rot}-{k}", (0, 0, 420, 300), 0.05); tira("tempo")
EXTRAS = [("prim0", lambda: primeiras("sem")), ("prim1", lambda: primeiras("com")), ("arrasta", lambda: tamanho_na_mao()), ("cidade0", cidade0), ("cidade1", lambda: cidade("1-com-a-prova")), ("cidade2", lambda: cidade("2-depois")), ("grade", grade_), ("outras", outras), ("forcas", forcas), ("retratos", retratos), ("ciclos", ciclos), ("perda", perda), ("temas", temas), ("entrada", entrada), ("aviso0", lambda: aviso_("sem-a-prova")), ("aviso1", lambda: aviso_("com-a-prova")), ("rotulos", rotulos), ("volta", volta), ("depois", depois)]
