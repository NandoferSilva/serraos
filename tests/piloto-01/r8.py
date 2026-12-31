"""Piloto 01, rodada 8 (0.7.7): o botão redondo em todas as fontes, os destaques sem fundo próprio e a passagem da 0.7.6 com a
bandeja já ligada, sem ligar nada de novo."""
def unica():
    """uma ação só, sem duração: o botão é o redondo, com símbolo, dica, nome e foco"""
    T = {}
    for nome, fonte in (("uma-acao", SIMPLES), ("completa", SERRA)):
        tocadores(fonte); cena_t("semtempo" if fonte == SIMPLES else "video"); abre_(MI); x, y, w, h = pt4(cmd("onde", "Reproduzir")); T[nome] = (w, h); F(f"u-{nome}-parada", DIR)
        if fonte == SIMPLES:
            t = cmd("textos"); confere("uma ação: nenhum texto de botão, sem linha do tempo e sem 'ao vivo'", not any(k in t for k in ("Reproduzir", "Pausar", "0:00")) and "ao vivo" not in t.lower() and cmd("regua") == "não achei", t); ordens_t()
        mover(x, y); time.sleep(1.4); F(f"u-{nome}-dica", DIR, 0.05); ordens_t(); clicar(x, y); time.sleep(1); r = ordens_t(); n = cmd("nomes"); x2, y2, w2, h2 = pt4(cmd("onde", "Pausar")); longe(); F(f"u-{nome}-tocando", DIR)
        confere(f"{nome}: clicar toca; o nome passa a Pausar, no mesmo lugar e tamanho", r == ["serraA Play"] and "Pausar" in n and (x2, y2, w2, h2) == (x, y, w, h), f"{r} {n} {(x, y, w, h)} {(x2, y2, w2, h2)}")
        for _ in range(12):
            teclas("tab"); time.sleep(0.25); foto("d1", 0.1); im = abrir_img("d1"); a = [im.getpixel((x + dx, y)) for dx in range(24, 30)]
            if len(set(a)) > 2: break
        F(f"u-{nome}-foco", DIR); fecha_()
    confere("o botão tem 46 × 46 nas duas", T["uma-acao"] == T["completa"] == (46, 46), T); tocadores(SERRA); cena_t("video")
P76 = "serraos-pure-glass-0.7.8-1-x86_64.pkg.tar.zst"
def integra():
    """como no PC: 0.7.8-1 com a bandeja ligada → 0.7.11-1 → 0.7.8-1, sem ligar nada"""
    poe_ = lambda f: vm(f"cd ~ && curl -fsSO http://10.0.2.2:8099/{f} && sudo pacman -U --noconfirm ~/{f} 2>&1 | tail -n 2; pacman -Q serraos-pure-glass", 200)[1]
    r = poe_(P76); confere("a base é a 0.7.8-1 publicada", "serraos-pure-glass 0.7.8-1" in r, r); r = prova_b("ativar"); confere("bandeja ligada na 0.7.8-1", "Pronto: os painéis" in r, r)
    acento(CORES4["dourado"]); nivel("high"); tema("escuro"); reabrir(); tocadores(SIMPLES); cena_t("semtempo"); abre_(MI); F("v-076-midia", DIR); fecha_(); abre_central(); F("v-076-central", DIR); fecha_central(); guardar("v76"); T = no_topo(); D = vm("cat ~/.local/share/serraos-pure-glass/bandeja-antes-0.7.6; ls ~/.local/share/serraos-pure-glass", mostra=False)[1]; E0 = estilo()
    def ligada(rot, quer):
        q = (abre_(MI), cmd("quem", MI))[1]; m = lugar(medida()); F(f"v-{quer}-midia", DIR); fecha_(); abre_(BT); b = medida(); F(f"v-{quer}-bluetooth", DIR); fecha_(); abre_central(); F(f"v-{quer}-central", DIR); fecha_central(); e = prova_b("estado"); s = estilo(); guardar("v" + quer); d = "\n".join(l for l in compara("v76", "v" + quer).splitlines() if not re.search(r": [<>] comando=", l))       # a linha da sonda, que é do ensaio
        confere(f"{rot}: a bandeja continua ligada, sem nova ativação", "serraos-midia" in q and "Painéis da bandeja: do SerraOS" in e and m[:2] == (44, 15) and b["qual"] == BT, f"{q} {m} {e}")
        confere(f"{rot}: escolhas, topo, estilo e anotações intactos", d == "" and no_topo() == T and s == E0 and vm("cat ~/.local/share/serraos-pure-glass/bandeja-antes-0.7.6; ls ~/.local/share/serraos-pure-glass", mostra=False)[1] == D, f"{d} {s} {E0}")
        confere(f"{rot}: arquivos do pacote íntegros", "0 altered files" in vm("LC_ALL=C pacman -Qkk serraos-pure-glass 2>&1 | tail -n 1", mostra=False)[1])
    r = prova_pacote(); confere("0.7.8-1 → a candidata", "serraos-pure-glass 0.7.8-1" not in r and "serraos-pure-glass 0.7." in r, r); reabrir(); ligada("depois da atualização e de reabrir o Plasma", "77"); novo_login(); som(); time.sleep(3); tocadores(SIMPLES); cena_t("semtempo"); ligada("numa sessão nova", "77s")
    r = poe_(P76); confere("0.7.11-1 → 0.7.8-1", "0.7.8-1" in r, r); reabrir(); ligada("de volta à 0.7.8-1", "76v")
    r = prova_pacote(); reabrir(); r = prova_b("voltar"); confere("na 0.7.11-1, desfazer a bandeja ligada pela 0.7.8-1", "voltaram a ser os do Plasma" in r and "serraos-dock-" not in vm("ls ~/.local/share/plasma/desktoptheme 2>/dev/null", mostra=False)[1], r); r = prova_b("ativar"); confere("e ligar outra vez", "Pronto: os painéis" in r, r); nivel("medium")
EXTRAS8 = [("unica", unica), ("integra", integra)]
