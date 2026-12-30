#!/usr/bin/env python3
"""Piloto 01: liga, mede, usa e desliga a prova. A ordem segue a tabela de evidências do roteiro."""
import os
AQ0 = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ0, "base.py")).read(), os.path.join(AQ0, "base.py"), "exec"))
instalar_tudo(); tocadores(SERRA)
def copia_area(): [ui(f"busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper setClipboardContents s '{x}'", mostra=False) for x in ("Roteiro da Mantiqueira", "https://exemplo.test/serra", "Esboços do calendário")]
copia_area()

def alcance(rot):
    """quem também usa o material: KRunner, área de transferência pelo atalho, aviso, OSD, Tempo"""
    longe(); teclas("alt+spc"); time.sleep(1.5); digitar("sys"); time.sleep(2); F(f"{rot}-krunner", (780, 0, 1780, 760)); teclas("esc", "esc"); time.sleep(0.8)
    [ui(f"busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper setClipboardContents s '{x}'", mostra=False) for x in ("Roteiro da Mantiqueira", "https://exemplo.test/serra")]
    mover(1000, 600); teclas("meta_l+v"); time.sleep(1.5); F(f"{rot}-area-atalho", (700, 300, 1800, 1300)); teclas("esc"); time.sleep(0.8); longe()
    ui("notify-send -t 12000 -a 'Serra Filmes' -i firefox -A ver=Abrir 'Novo vídeo' 'Luz da manhã na Mantiqueira'", mostra=False) if False else vm("systemd-run --user --collect -q notify-send -t 9000 -a 'Serra Filmes' -i firefox -A ver=Abrir 'Novo vídeo' 'Luz da manhã na Mantiqueira'", mostra=False)
    time.sleep(1.5); F(f"{rot}-aviso", (1960, 1000, 2560, 1440), 0); time.sleep(9)
    ui("busctl --user call org.kde.plasmashell /org/kde/osdService org.kde.osdService volumeChanged i 50", mostra=False); time.sleep(0.4); F(f"{rot}-osd", (900, 800, 1660, 1100), 0.05); time.sleep(2)
    clicar(60, 20); time.sleep(1.6); F(f"{rot}-tempo", (0, 0, 860, 620)); teclas("esc"); longe()
def tamanho_na_mao():
    """como o usuário faria: arrastando a borda de baixo, com a prova desligada"""
    abre_(VO); m = medida(); log("nativo:", m); y = m["y"] + m["h"] - 3; x = m["x"] + 200; arrastar(x, y, x, y + 141); time.sleep(1); m2 = medida(); fecha_(); time.sleep(1); log("depois de arrastar:", m2, gravado()); return m, m2
def antes_():
    for n, i in (("midia", MI), ("bluetooth", BT), ("volume", VO)): abre_(i); F(f"0-{n}", ALTA); log(n, medida())
    cmd("grade"); time.sleep(1.2); F("0-grade", ALTA); log("grade", medida()); fecha_(); alcance("0"); tamanho_na_mao()
def ligar():
    log(prova_b("estado")); r = prova_pacote(); confere("a candidata entra sem ligar a bandeja sozinha", "0.7.10-1" in r and "do Plasma (" in prova_b("estado"), r[-200:]); vm("echo 'serraos.painel.debug=true' >> ~/.config/QtProject/qtlogging.ini", mostra=False)
    guardar("antes"); log("gravado antes:", gravado()); r = prova_b("ativar"); confere("ativar", "Pronto: os painéis da bandeja" in r, r); vm("cat ~/.local/share/serraos-pure-glass/bandeja-antes-0.7.6; tail -n 30 ~/.config/plasma-org.kde.plasma.desktop-appletsrc | head -3")
    log("\n".join(registro_b()[-12:])); confere("a moldura se ligou à janela da bandeja", any("moldura ligada" in x for x in registro_b())); tocadores(SERRA); cena_t("video"); log("\n".join(registro_b()[-6:]))
def material():
    M = {}
    for t in ("escuro", "claro"):
        tema(t); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1); cena_t("video")
        for n, i in (("midia", MI), ("bluetooth", BT)):
            abre_(i); m = medida(); M[t, n] = m; F(f"1-{n}-{t}", DIR); log(t, n, lugar(m), "útil", m["uw"], m["uh"], "margens", m["pads"], cmd("quem", MI) if i == MI else "")
            confere(f"{t}, {n}: alto 44, direita 15, útil 432", lugar(m)[:2] == (44, 15) and m["uw"] == 432, m)
        for nv in ("off", "low", "high"):
            nivel(nv); [(abre_(i), F(f"1-{n}-{t}-{nv}", DIR), fecha_()) for n, i in (("midia", MI), ("bluetooth", BT))]
        nivel("medium")
    tema("escuro"); ui(DESF.format("loadEffect"), mostra=False); cena_t("video")
def opacidade():
    """a força real do material em cada nível, sobre papel preto e branco, igual à do calendário"""
    R = {}
    for p in ("preto", "branco"):
        papel(f"{PAP}/{p}.png")
        for nv in ("off", "low", "medium", "high"):
            nivel(nv); abre_(BT); m = medida(); foto("op", 0.3); R[p, nv] = abrir_img("op").getpixel((m["x"] + m["w"] // 2, m["y"] + m["h"] - 12)); fecha_(); clicar(1280, 20); time.sleep(1.2); foto("op", 0.3); R[p, nv, "cal"] = abrir_img("op").getpixel((1280, 60)); teclas("esc"); time.sleep(0.6)
    V = {nv: (round(1 - (R["branco", nv][0] - R["preto", nv][0]) / 255, 2), round(1 - (R["branco", nv, "cal"][0] - R["preto", nv, "cal"][0]) / 255, 2)) for nv in ("off", "low", "medium", "high")}
    nivel("medium"); papel(MANTIQUEIRA); confere("os quatro níveis: a mesma força do calendário", all(abs(a - b) <= 0.03 for a, b in V.values()) and V["off"][0] == 1 and V["low"][0] > V["high"][0], f"(bandeja, calendário) {V} · {R}")
def sem_desfoque():
    papel(f"{PAP}/listras.png"); abre_(MI); m = medida(); cx = (m["x"] + 30, m["y"] + m["h"] - 9, m["x"] + 330, m["y"] + m["h"] - 3); foto("d1", 0.3); a = vidro_em(abrir_img("d1"), cx)
    ui(DESF.format("unloadEffect"), mostra=False); time.sleep(1.2); F("1-midia-sem-desfoque", DIR); foto("d2"); b = vidro_em(abrir_img("d2"), cx); q = abrir_img("d2").getpixel((m["x"] + 200, m["y"] + m["h"] - 6)); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.2); foto("d3"); c = vidro_em(abrir_img("d3"), cx)
    F("1-midia-desfoque-voltou", DIR); confere("sem desfoque o fundo fica sólido, e o vidro volta com ele", b < 0.05 and a < 1.5 and abs(a - c) < 0.3, f"listras lidas: com {a}, sem {b}, de novo {c}; cor sólida {q}"); papel(MANTIQUEIRA)
def conteudo():
    H = {}
    for n in CENAS:
        if n == "semtempo": tocadores(SIMPLES)
        cena_t(n); abre_(MI); m = medida(); H[n] = m["h"]; F(f"2-{n}", DIR); log(n, lugar(m), cmd("nomes"), "‖", cmd("textos")); fecha_()
    log("alturas de fora:", H); confere("as alturas seguem o conteúdo", H["video"] > H["quadrada"] > H["semcapa"] > H["semtempo"], H)
    cena_t("semtempo"); abre_(MI); n, t = cmd("nomes"), cmd("textos"); confere("sem duração: sem linha do tempo, sem tempos e sem 'ao vivo'", cmd("regua") == "não achei" and "0:00" not in t and "ao vivo" not in t.lower() and n.startswith("Reproduzir"), f"{n} ‖ {t}")
    cena_t("semacoes"); n = cmd("nomes"); confere("ações que o tocador não tem: apagada a passageira, ausentes as outras", "Próximo (apagado)" in n and "Anterior" in n and "Velocidade" not in n and "Aleatório" not in n, n)
    tocadores(SERRA); cena_t("longuissimo"); abre_(MI); x = cmd("textos"); p = medida(); mover(p["x"] + 150, p["y"] + 285); time.sleep(1.4); F("2-longuissimo-dica", ALTA); confere("título que não cabe: cortado com reticências, inteiro na dica", "…" in x, x)
def comandos_():
    """cada gesto dá uma ordem, e só ao tocador escolhido"""
    tocadores(SERRA, MUSICA); cena_t("video", "serraA"); cena_t("quadrada", "serraB"); abre_(MI); log(cmd("nomes")); F("3-duas-fontes", DIR); ordens_t()
    b = [x for x in cmd("nomes").split(" | ") if x.startswith("Fonte de mídia")]; confere("com dois tocadores aparece a escolha da fonte", len(b) == 1, b); toca("onde", b[0]); F("3-escolher", DIR); L = cmd("nomes"); log(L)
    toca("onde", "Tocador A, Caminho dos ipês"); confere("escolher a fonte não manda nada ao tocador", ordens_t() == [])
    for nome, quer in (("Reproduzir", "serraA Play"), ("Pausar", "serraA Pause"), ("Próximo", "serraA Next"), ("Anterior", "serraA Previous"), ("Aleatório", "serraA Set Shuffle 1"), ("Aleatório ligado", "serraA Set Shuffle 0"), ("Repetir", "serraA Set LoopStatus Playlist"), ("Repetindo a lista", "serraA Set LoopStatus Track"), ("Repetindo a faixa", "serraA Set LoopStatus None")):
        toca("onde", nome); r = ordens_t(); confere(f"{nome}: uma ordem, só na fonte escolhida", r == [quer], r)
    x, y, w, h = pt4(cmd("regua")); clicar(x, y); time.sleep(0.8); r = ordens_t(); confere("clicar no meio da linha do tempo: um pedido de posição", len(r) == 1 and abs(int(r[0].split()[-1]) - 750.5e6) < 4e6, r)
    arrastar(x, y, x + w // 4, y); time.sleep(0.8); r = ordens_t(); confere("arrastar: um pedido só, no fim", len(r) == 1 and abs(int(r[0].split()[-1]) - 1130e6) < 12e6, r); F("3-depois-de-arrastar", DIR)
    longe(); mover(x - 60, y + 200); T = {}
    for t, quer in (("spc", "Play"), ("k", "Pause"), ("n", "Next"), ("p", "Previous"), ("l", "SetPosition"), ("j", "SetPosition"), ("5", "SetPosition 750500000"), ("home", "SetPosition 0"), ("s", "Stop")): teclas(t); time.sleep(0.7); T[t] = ordens_t(); 
    log(T); cena_t("video", "serraA"); abre_(MI); ordens_t()
    for t, quer in (("spc", "serraA Play"), ("k", "serraA Pause"), ("n", "serraA Next"), ("p", "serraA Previous"), ("5", "serraA SetPosition 750500000")): teclas(t); time.sleep(0.7); r = ordens_t(); confere(f"tecla {t}, com o foco no painel", r == [quer], r)
    toca("onde", "Velocidade de reprodução: 1×"); F("3-velocidade", ALTA); teclas("down", "down"); teclas("ret"); time.sleep(0.8); log("velocidade:", ordens_t()); toca("onde", "Ações do tocador"); F("3-acoes", ALTA); teclas("esc"); time.sleep(0.5); confere("fechar o menu não fecha o painel", medida()["vis"])
    ordens_t(); teclas("ctrl+tab"); time.sleep(0.8); a = cmd("textos"); teclas("ctrl+tab"); time.sleep(0.8); b = cmd("textos"); teclas("alt+2"); time.sleep(0.8); c = cmd("textos"); confere("Ctrl+Tab e Alt+número trocam de fonte sem mandar ordem", ordens_t() == [] and len({a, b, c}) >= 2, f"{a} ‖ {b} ‖ {c}")
    toca("onde", next(x for x in cmd("nomes").split(" | ") if x.startswith("Fonte"))); log(cmd("nomes")); toca("onde", next(x for x in cmd("nomes").split(" | ") if x.startswith("Música, "))); a = cmd("textos"); toca("onde", "Reproduzir"); r = ordens_t(); confere("a outra fonte: a ordem vai só para ela", r == ["serraB Play"] and "Maré alta" in a, f"{r} {a}")
    toca("onde", "Ações do tocador"); teclas("down", "down", "down", "ret"); time.sleep(3); r = ordens_t(); t = cmd("textos"); n = cmd("nomes"); F("3-encerrada", DIR); confere("encerrar a fonte escolhida: a outra assume e a escolha some", r and r[-1] == "serraB Quit" and "Caminho dos ipês" in t and "Fonte" not in n, f"{r} {t} {n}")
    q = cmd("quem", MI); x, y, _, _ = pt4(cmd("icone", MI)); fecha_(); ordens_t(); meio((x, y)); r = ordens_t(); confere("botão do meio no símbolo do topo continua tocando e pausando", r in (["serraA PlayPause"], ["serraA Play"]), r)
    mover(x, y); time.sleep(0.4); qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "wheel-up"}}, {"type": "btn", "data": {"down": False, "button": "wheel-up"}}]}}); time.sleep(1); r = ordens_t(); confere("a roda no símbolo continua mudando o volume do tocador", len(r) == 1 and "Volume" in r[0], r)
def ciclo(rot, voltas=3):
    copia_area(); ORD = [("midia", MI), ("bluetooth", BT), ("area", AT), ("volume", VO), ("grade", None), ("midia", MI)]; H = {}
    for v in range(voltas):
        for n, i in ORD:
            abre_(i, 0.9) if i else (cmd("grade"), time.sleep(0.9)); m = medida(); confere(f"{rot}: abriu {n}", m["qual"] == (i or "grade") and m["vis"], m) if v == 0 else None; H.setdefault(n, set()).add(lugar(m)); 
            if v == 0: F(f"4-{rot}-{n}", DIR)
    g0 = gravado(); fecha_(); time.sleep(1); confere(f"{rot}: cada painel com a sua altura, sempre a mesma, e o canto parado", all(len(x) == 1 and list(x)[0][:2] == (44, 15) for x in H.values()), H); confere(f"{rot}: nada é gravado", gravado() == g0, f"{g0} → {gravado()}"); return H
def janela_comum():
    cena_t("video"); ciclo("100"); 
    abre_(BT); x = toca("nativo", "Voltar") if "não" not in cmd("nativo", "Voltar") else toca("nativo", "Go Back"); m = medida(); confere("voltar leva à grade", m["qual"] == "grade" and m["vis"], m); fecha_()
    abre_(MI); T = []
    for _ in range(16): teclas("tab"); time.sleep(0.25); T.append(cmd("foco", espera=0.3))
    F("4-foco", DIR); log("Tab:", T); confere("Tab percorre os comandos com anel de foco", sum("anel true" in t for t in T) >= 5 and any("Reproduzir" in t for t in T), T)
    teclas("esc"); time.sleep(0.8); confere("Esc fecha", not medida()["vis"]); abre_(MI); clicar(900, 700); time.sleep(0.8); confere("clique fora fecha", not medida()["vis"])
    abre_(BT); p = "Manter aberta"; toca("nativo", p); clicar(900, 700); time.sleep(0.8); a = medida()["vis"]; toca("nativo", p); clicar(900, 700); time.sleep(0.8); confere("fixar mantém aberto; soltar volta ao normal", a and not medida()["vis"], a)
def bluetooth_():
    H = {}
    for n in (3, 0, 14, 3):
        bluez(n); time.sleep(3); abre_(BT); m = medida(); x = cmd("textos"); F(f"5-bt-{n}", ALTA if n > 9 else DIR); log(n, "aparelhos:", lugar(m), x[:600]); H.setdefault(n, []).append(m["h"]); fecha_(); abre_(BT); H[n].append(medida()["h"]); fecha_()
        confere(f"{n} aparelhos: o adaptador simulado é coerente, sem aviso por cima da lista", "Nenhum adaptador" not in x and ("Controle de teste" in x) == (n > 0), x[:300])
    confere("a altura acompanha a lista e não muda ao reabrir", all(len(set(v)) == 1 for v in H.values()) and H[14][0] > H[3][0], H)
    abre_(BT); a = medida(); bt("Chega"); time.sleep(1.5); b = medida(); F("5-bt-chegou", DIR); confere("aparelho que chega com o painel aberto: o painel cresce no lugar", b["h"] > a["h"] and lugar(b)[:2] == (44, 15), f"{a['h']} → {b['h']}")
    x, y, w, h = pt4(cmd("nativo", "Conectar")); clicar(x, y); time.sleep(1); F("5-bt-conectando", DIR); time.sleep(3); log("conectar:", cmd("textos")[:400], medida()["h"]); 
    x, y, w, h = pt4(cmd("nativo", "Habilitar o Bluetooth")); clicar(x - w // 2 + 20, y); time.sleep(3); m = medida(); t1 = cmd("textos"); F("5-bt-desligado", DIR); clicar(x - w // 2 + 20, y); time.sleep(4); m2 = medida(); t2 = cmd("textos"); F("5-bt-religado", DIR); confere("desligar e religar pela chave nativa", "Controle de teste" not in t1 and "desativado" in t1 and "Controle de teste" in t2 and lugar(m)[:2] == lugar(m2)[:2] == (44, 15), f"{m['h']} {t1[:200]} ‖ {m2['h']} {t2[:200]}"); fecha_()
def recriacao():
    tocadores(); time.sleep(4); log("sem tocador:", cmd("quem", MI)); R = []
    for k in range(4):
        tocadores(SERRA); cena_t("video"); abre_(MI, 1.0); q = cmd("quem", MI); m = medida(); R.append(("serraos-midia" in q, m["h"])); F(f"6-abertura-{k}", DIR) if k in (0, 3) else None; abre_(BT, 0.8); abre_(MI, 0.8); R.append(("serraos-midia" in cmd("quem", MI), medida()["h"])); fecha_(); tocadores(); time.sleep(4)
    confere("quatro tocadores novos: sempre o nosso painel, na altura certa, também ao trocar e voltar", all(a for a, _ in R) and len({h for _, h in R}) == 1, R); log("\n".join(registro_b()[-10:]))
    tocadores(SERRA); cena_t("video"); abre_(MI); tocadores(); time.sleep(4); m = medida(); F("6-morreu-aberto", DIR); log("o tocador morreu com o painel aberto:", m, cmd("textos")[:200]); fecha_(); tocadores(SERRA); cena_t("video"); abre_(MI); confere("depois disso, o próximo abre certo", "serraos-midia" in cmd("quem", MI) and medida()["vis"], cmd("quem", MI)); fecha_()
    vm("sudo systemctl stop bluezfalso", mostra=False); time.sleep(4); log("serviço parado:", cmd("quem", BT)); bluez(3); time.sleep(4)
    for k in range(6):
        if abre_(BT): break
        time.sleep(4)
    log("tentativas até o miniaplicativo voltar:", k + 1); m = medida(); F("6-bt-servico-voltou", DIR); confere("serviço de Bluetooth reiniciado: o painel volta com a lista", "Controle de teste" in cmd("textos") and lugar(m)[:2] == (44, 15), f"{m} {cmd('textos')[:300]}")
def transicoes():
    """fotos em sequência ao trocar de painel sobre listras: nenhum quadro sem desfoque, sem fundo ou fora do lugar"""
    papel(f"{PAP}/listras.png"); cena_t("video"); ruim = []; abre_(MI); tiro("s"); P0 = {}
    for rot, i in (("bluetooth", BT), ("midia", MI), ("volume", VO), ("midia2", MI), ("bluetooth2", BT)):
        x, y, _, _ = pt4(cmd("icone", i)); mover(x, y); time.sleep(0.6); t0 = time.time(); T = []
        for d in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}})
        while time.time() - t0 < 1.4: a = round(time.time() - t0, 2); tiro("s"); im = Image.open("s.ppm").convert("RGB"); T.append((a, vidro_em(im, (2120, 49, 2520, 53)), im.getpixel((2300, 43)) == im.getpixel((2300, 42))))
        log(rot, T); ruim += [(rot, *t) for t in T if t[1] > 0.6]
    fecha_(); abrindo = []
    for rot, i in (("abrir midia", MI), ("abrir bluetooth", BT)):
        x, y, _, _ = pt4(cmd("icone", i)); mover(x, y); time.sleep(0.6); t0 = time.time(); T = []
        for d in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}})
        k = 0
        while time.time() - t0 < 1.2: a = round(time.time() - t0, 2); tiro("s"); im = Image.open("s.ppm").convert("RGB"); T.append((a, vidro_em(im, (2120, 49, 2520, 53)))); im.crop(DIR).save(f"{PRE}7-{rot.split()[1]}-q{k:02d}.png") if k < 8 else None; k += 1
        log(rot, T); fecha_()
    papel(MANTIQUEIRA); confere("ao trocar de painel, nenhum quadro sem o desfoque", not ruim, ruim)
def grande():
    texto_150(True); tocadores(SERRA); cena_t("video"); H = ciclo("150", 2); m = list(H["midia"])[0]; confere("texto a 150%: respeita a largura mínima que a fonte pede", m[2] >= 448, m); texto_150(False)
def parado_():
    cena_t("video"); fecha_(); n = len(registro_b()); time.sleep(20); confere("fechada e parada, a prova não faz nada", len(registro_b()) == n, registro_b()[n:]); custo("plasmashell parado, prova ligada")
def erros_():
    e = avisos_qml(); confere("nenhum erro do QML da prova no diário", not [l for l in e.splitlines() if re.search(r"Error|rror:|undefined|null|Unable|loop|not a", l)], e)
def desligar_():
    r = prova_b("voltar"); confere("voltar", "voltaram a ser os do Plasma" in r, r); guardar("depois"); d = "\n".join(l for l in compara("antes", "depois").splitlines() if "comando=" not in l and "Transparencia=" not in l); confere("configuração igual à de antes de ligar", d == "", d); log("gravado:", gravado()); q = vm("ls -A ~/.local/share/plasma/desktoptheme ~/.local/share/serraos-pure-glass 2>&1", mostra=False)[1]; log(q)
    tocadores(SERRA); cena_t("video"); 
    for n, i in (("midia", MI), ("bluetooth", BT), ("volume", VO)): abre_(i); F(f"9-{n}", ALTA); m = medida(); log(n, m); q = cmd("quem", MI)
    confere("o painel nativo de mídia voltou", "serraos-midia" not in q, q); confere("a janela voltou ao tamanho que o usuário tinha escolhido", (m["uw"], m["uh"]) == TAM[0], f"{m} esperado {TAM[0]}")
def rastro_b():
    """a conversa do Plasma com o KWin, quadro a quadro: em cada quadro da bandeja, a região de desfoque tem o tamanho da janela?"""
    d = "~/.config/systemd/user/plasma-plasmashell.service.d"
    vm(f"rm -f ~/rastro.txt; printf '[Service]\\nEnvironment=WAYLAND_DEBUG=client\\nStandardError=file:/home/teste/rastro.txt\\nStandardOutput=null\\n' > {d}/rastro.conf; systemctl --user daemon-reload", mostra=False); reabrir(24)
    # a sonda responde pelo diário, que aqui vai para o arquivo: os lugares dos ícones vêm de antes
    vm("wc -l < ~/rastro.txt > ~/inicio", mostra=False)
    for i in (MI, BT, AT, VO, MI, BT, VO, MI): clicar(*LUG[i]); time.sleep(1.1)
    teclas("esc"); time.sleep(1); clicar(*LUG[BT]); time.sleep(1.2); teclas("esc"); time.sleep(1)
    vm(f"rm {d}/rastro.conf; systemctl --user daemon-reload; grep -aE 'background_effect|wl_region|commit|create_region|set_window_geometry|xdg_surface|get_xdg|attach|configure' ~/rastro.txt | gzip > ~/r.gz; ls -l ~/r.gz", mostra=False)
    subprocess.run("ssh -p 2222 -i chave -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR teste@127.0.0.1 cat r.gz | gunzip > previa/rastro.txt", shell=True); reabrir()
    r = subprocess.run([sys.executable, os.path.join(AQ0, 'rastro.py'), 'previa/rastro.txt'], text=True, capture_output=True); log(r.stdout, r.stderr); L = [l for l in r.stdout.splitlines() if 'quadros' in l]; confere('em todos os quadros da bandeja o desfoque tem o tamanho da janela', L and all('tamanho: 0' in l for l in L), len(L)); subprocess.run('gzip -f previa/rastro.txt', shell=True)
def primeira():
    """a primeira abertura depois de iniciar o Plasma, quadro a quadro"""
    for rot, i in (("midia", MI), ("bluetooth", BT)):
        reabrir(); cena_t("video"); x, y, _, _ = pt4(cmd("icone", i)); mover(x, y); time.sleep(1); t0 = time.time(); Q = []
        for d in (True, False): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}})
        while time.time() - t0 < 1.6: Q.append(round(time.time() - t0, 2)); tiro(f"q{len(Q) - 1}")
        S = [Image.open(f"q{k}.ppm").convert("RGB").crop((2080, 0, 2560, 560)) for k in range(len(Q))]; dif_ = [round(ImageStat.Stat(ImageChops.difference(a, S[-1]).convert("L")).mean[0], 1) for a in S]; log(rot, list(zip(Q, dif_))); u = [k for k in range(1, len(S)) if ImageChops.difference(S[k], S[k - 1]).getbbox()][:10]
        for k in [0] + u: S[k].save(f"{PRE}7-primeira-{rot}-{k:02d}.png")
        fecha_()
LUG = {}
def lugares():
    copia_area(); [LUG.__setitem__(i, pt4(cmd("icone", i))[:2]) for i in (MI, BT, AT, VO)]; log(LUG)
def reais():
    """Haruna e Firefox de verdade, com o vídeo de teste"""
    tocadores(); abrir_haruna("/home/teste/oceano/1-Oceano.webm"); abre_(MI); F("2-real-haruna", DIR); log("Haruna:", cmd("tocador"), medida(), cmd("nomes"), "‖", cmd("textos")); a = tocando(); toca("onde", "Pausar" if "Playing" in a else "Reproduzir"); b = tocando(); confere("Haruna de verdade: o botão alterna o vídeo uma vez", a != b, f"{a} {b}"); x, y, w, h = pt4(cmd("regua")); clicar(x + w // 4, y); time.sleep(1); log(cmd("textos")); fecha_(); haruna_fim()
    fx(pag(*A), 18); abre_(MI); F("2-real-firefox", DIR); log("Firefox:", cmd("tocador"), medida(), cmd("nomes"), "‖", cmd("textos")); n = cmd("nomes"); p0 = pagina("A"); toca("onde", "Pausar" if "Pausar" in n else "Reproduzir"); time.sleep(1); p1 = pagina("A"); confere("Firefox de verdade: o botão pausa e toca a página certa", p0["parado"] != p1["parado"], f"{p0} {p1}"); fecha_(); fx_fim(); tocadores(SERRA)
def longa():
    """lista maior que a área útil: a janela para no limite, o cabeçalho fica e a lista rola até o fim"""
    bluez(40); time.sleep(4); abre_(BT); m = medida(); F("5-bt-40", ALTA); baixo = 1440 - m["y"] - m["h"]; confere("40 aparelhos: a janela para dentro da área útil", lugar(m)[:2] == (44, 15) and 700 < m["h"] < 1390 and baixo >= 60, f"{lugar(m)}, {baixo} px até a borda de baixo")
    c0 = pt4(cmd("nativo", "Voltar")); mover(m["x"] + 200, m["y"] + 600); time.sleep(0.4)
    for _ in range(45): qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "wheel-down"}}, {"type": "btn", "data": {"down": False, "button": "wheel-down"}}]}}); time.sleep(0.04)
    time.sleep(1); F("5-bt-40-fim", ALTA); m2 = medida(); c1 = pt4(cmd("nativo", "Voltar")); d = igual("5-bt-40", "5-bt-40-fim", (430, 200, 800, 1200), 20)[0]; confere("a roda leva ao fim da lista, com o cabeçalho e a janela no lugar", d > 3000 and c0 == c1 and lugar(m2) == lugar(m), f"{d} pixels mudaram; {c0} {c1} {lugar(m2)}"); log(cmd("textos")[-300:])
    abre_(MI); m3 = medida(); confere("a janela longa não deixa altura para o próximo painel", m3["h"] < 500, m3); fecha_(); bluez(3)
TAM = [None]; BJ = [""]
def tam_antes():
    abre_(VO); m = medida(); TAM[0] = (m["uw"], m["uh"]); fecha_(); log("tamanho do usuário:", TAM[0], gravado())
def ausente():
    """o mesmo ciclo num perfil sem tamanho gravado. O Plasma grava 432 sozinho ao iniciar, mesmo sem a prova; por isso o valor é
    apagado com ele já aberto, logo antes de ligar"""
    BJ[0] = vm("awk '/^\\[/{g=$0} /^plugin=org.kde.plasma.systemtray$/{print g}' " + APP, mostra=False)[1].splitlines()[0]; meus = lambda: [x for x in gravado() if x.startswith(BJ[0] + " ")]
    apaga = "python3 - <<'P'\nimport re,os\np=os.path.expanduser('" + APP + "'); s=open(p).read(); a,b=s.split('" + BJ[0] + "\\n',1); i=b.find('\\n['); open(p,'w').write(a+'" + BJ[0] + "\\n'+re.sub(r'(?m)^popup(Width|Height)=.*\\n','',b[:i])+b[i:])\nP"
    vm(apaga, mostra=False); c0 = meus(); reabrir(); c1 = meus(); log("controle, sem a prova: apagado", c0, "→ depois de o Plasma iniciar", c1)
    vm(apaga, mostra=False); g0 = meus(); r0 = prova_b("ativar"); a = vm("cat ~/.local/share/serraos-pure-glass/bandeja-antes-0.7.6", mostra=False)[1].split(); confere("perfil sem tamanho gravado: a cópia anota a ausência", g0 == [] and a[-2:] == ["ausente", "ausente"], f"{g0} {a}")
    tocadores(SERRA); cena_t("video"); abre_(MI); abre_(BT); fecha_(); reabrir(); abre_(BT); fecha_(); log("com a prova, depois de usar e reabrir:", meus())
    r = ui("serraos-pure-glass bandeja voltar", 120)[1]; time.sleep(18); g1 = meus(); confere("voltar deixa o tamanho ausente; o que aparece depois é o mesmo do controle", "voltaram a ser os do Plasma" in r and g1 == c1, f"{r} · depois de o Plasma nativo iniciar: {g1}, controle {c1}"); fixar(); ui(DESF.format("loadEffect"), mostra=False)
    abre_(VO); m = medida(); F("9-volume-ausente", ALTA); confere("e a janela nativa abre no tamanho de fábrica", (m["uw"], m["uh"]) == (432, 432), m); fecha_()
EXTRAS = []; exec(compile(open(os.path.join(AQ0, "r2.py")).read(), os.path.join(AQ0, "r2.py"), "exec"))
QUAIS = os.environ.get("PARTES", "").split()
TODAS = [("antes", antes_), ("tam", tam_antes), ("ligar", ligar), ("material", material), ("opacidade", opacidade), ("desfoque", sem_desfoque), ("conteudo", conteudo), ("comandos", comandos_), ("janela", janela_comum), ("bluetooth", bluetooth_), ("recriacao", recriacao), ("transicoes", transicoes), ("lugares", lugares), ("rastro", rastro_b), ("longa", longa), ("primeira", primeira), ("reais", reais), ("alcance", lambda: alcance("8")), ("grande", grande), ("parado", parado_), ("erros", erros_), ("desligar", desligar_), ("ausente", ausente)] + EXTRAS
exec(compile(open(os.path.join(AQ0, "r4.py")).read(), os.path.join(AQ0, "r4.py"), "exec")); TODAS += EXTRAS4; exec(compile(open(os.path.join(AQ0, "r8.py")).read(), os.path.join(AQ0, "r8.py"), "exec")); TODAS += EXTRAS8
for n in QUAIS or [n for n, _ in TODAS]: parte(n, dict(TODAS)[n])
import glob
for f in glob.glob(PRE + "*.png"):
    if any(k in f for k in ("agora", "tab-", "-op.", "-d1", "-d2", "-d3")): os.remove(f)
fim()
