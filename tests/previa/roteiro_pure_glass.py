"""Prévia em VM: roteiro do protótipo Pure Glass (0.4 a 0.5.2 r3; critérios da direção criativa).

Chamado pelo fotografar.py com ROTEIRO=pure-glass, depois do login.
"""
import time

ponteiro = None  # eventos do tablet USB pelo QMP (o fotografar.py preenche)


def rodar(hmp, foto, digitar, rajada):
    def krunner(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(3)
        digitar(comando)
        hmp("sendkey ret")
        time.sleep(espera)

    def super_():
        hmp("sendkey meta_l 40")

    # Ativar (com a saída do comando na tela)
    krunner("konsole --hold -e serraos-pure-glass ativar", 25)
    foto("20-ativar")
    hmp("sendkey alt-f4")
    time.sleep(4)
    foto("21-desktop")
    krunner("konsole --hold -e previa-diag-pg", 8)
    foto("21b-diag")
    hmp("sendkey alt-f4")
    time.sleep(3)
    # a VM desenha sem GPU e o KWin pode deixar o desfoque desligado: liga para as capturas
    krunner("previa-desfoque ligar", 4)

    def capturar(nome):
        super_()
        time.sleep(3)
        foto(nome)
        hmp("sendkey esc")
        time.sleep(2)

    # Digitação rápida no KRunner (uma conexão só) para os muitos comandos deste roteiro
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def area_livre():
        hmp("sendkey meta_l-d")
        time.sleep(2)

    # ---- 0.5.2 r3: transparência
    # primeiro uso (VM nova, sem preferência salva): deve ser Média
    capturar("t00-primeiro-uso-padrao")
    rodar_cmd("konsole --hold -e serraos-pure-glass estado", 8)
    foto("t01-estado-primeiro-uso")
    hmp("sendkey alt-f4")
    time.sleep(3)

    # seletor na Central de Aparência (e troca pelo teclado: Tab até o grupo, seta para a direita)
    rodar_cmd("serraos-aparencia", 10)
    hmp("sendkey meta_l-pgup")
    time.sleep(3)
    foto("t02-seletor")
    for _ in range(6):
        hmp("sendkey tab")
        time.sleep(0.4)
    foto("t03-seletor-foco")
    hmp("sendkey right")
    time.sleep(2)
    foto("t04-seletor-teclado")
    hmp("sendkey alt-f4")
    time.sleep(3)

    # as 8 combinações de tema e nível, sobre o papel de parede
    for tema in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        area_livre()
        for nivel in ("off", "low", "medium", "high"):
            rodar_cmd(f"previa-nivel {nivel}", 3)
            capturar(f"t1-{tema}-{nivel}")

    # Média e Alta sobre fundos difíceis, nos dois temas
    for tema in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        for fundo in ("branco", "preto", "misto", "editor"):
            rodar_cmd(f"previa-fundo {fundo}", 5)
            for nivel in ("medium", "high"):
                rodar_cmd(f"previa-nivel {nivel}", 3)
                capturar(f"t2-{tema}-{fundo}-{nivel}")
            hmp("sendkey alt-f4")
            time.sleep(2)

    # tema claro: apoio de leitura desligado x ligado (só para comparar)
    rodar_cmd("serraos-aparencia --tema claro", 15)
    rodar_cmd("previa-apoio desligar", 3)
    for fundo in ("preto", "misto", "editor"):
        rodar_cmd(f"previa-fundo {fundo}", 5)
        for nivel in ("medium", "high"):
            rodar_cmd(f"previa-nivel {nivel}", 3)
            capturar(f"t3-claro-{fundo}-{nivel}-sem-apoio")
        hmp("sendkey alt-f4")
        time.sleep(2)
    rodar_cmd("previa-apoio ligar", 3)

    # Alta com o desfoque do KWin desligado: fundo sólido; ao religar, volta a Alta
    area_livre()
    rodar_cmd("previa-nivel high", 3)
    rodar_cmd("previa-desfoque desligar", 4)
    capturar("t4-alta-sem-desfoque")
    rodar_cmd("previa-desfoque ligar", 4)
    capturar("t4-alta-desfoque-de-volta")
    # Desativada com o desfoque ligado para o resto do sistema
    rodar_cmd("previa-nivel off", 3)
    capturar("t4-desativada-com-desfoque-no-kwin")
    # escolha explícita persiste: reinicia a Central e confere (Alta)
    rodar_cmd("previa-nivel high", 3)
    rodar_cmd("previa-central-sair", 3)
    capturar("t5-alta-depois-de-reiniciar")
    rodar_cmd("konsole --hold -e serraos-pure-glass estado", 8)
    foto("t5-estado")
    hmp("sendkey alt-f4")
    time.sleep(3)

    # Texto maior (12 pt), Média, sobre o editor de alto contraste
    rodar_cmd("previa-nivel medium", 3)
    rodar_cmd("serraos-aparencia --texto 12", 8)
    rodar_cmd("previa-fundo editor", 5)
    super_()
    time.sleep(3)
    digitar("co")
    time.sleep(1)
    foto("t6-texto-12-media-editor")
    hmp("sendkey esc")
    time.sleep(2)
    hmp("sendkey alt-f4")
    time.sleep(2)
    rodar_cmd("serraos-aparencia --texto 10", 8)

    # Print com a central aberta: a seleção do Spectacle deve receber o mouse/teclado
    area_livre()
    super_()
    time.sleep(3)
    hmp("sendkey print")
    time.sleep(6)
    foto("c10-print-com-central")
    hmp("sendkey esc")
    time.sleep(2)
    hmp("sendkey esc")
    time.sleep(2)
    rodar_cmd("serraos-aparencia --tema auto", 15)
    rodar_cmd("konsole --hold -e previa-diag-pg", 8)
    foto("c9-diag")
    hmp("sendkey alt-f4")
    time.sleep(3)

    # Editor em foco; Super e "term" digitado rápido (a 1ª letra ~60 ms depois de soltar o Super)
    krunner("notepadnext", 12)
    digitar("texto do editor")
    time.sleep(1)
    foto("22-editor")
    rajada(["sendkey meta_l 40", "sendkey t 40", "sendkey e 40", "sendkey r 40", "sendkey m 40"], 0.1)
    time.sleep(2)
    foto("23-busca-term")
    hmp("sendkey ret")
    time.sleep(10)
    foto("24-terminal-aberto")
    hmp("sendkey alt-f4")
    time.sleep(3)
    foto("25-editor-intacto")

    # Grade, setas e páginas
    super_()
    time.sleep(3)
    foto("26-grade")
    for k in ("right", "right", "down"):
        hmp(f"sendkey {k}")
        time.sleep(0.5)
    foto("27-setas")
    hmp("sendkey pgdn")
    time.sleep(2)
    foto("28-pagina-2")
    hmp("sendkey pgup")
    time.sleep(1)
    # Tab vai para os filtros; seta para a direita e Enter escolhem "Trabalho"
    hmp("sendkey tab")
    time.sleep(0.5)
    hmp("sendkey right")
    time.sleep(0.5)
    hmp("sendkey ret")
    time.sleep(1)
    foto("29-filtro-trabalho")
    hmp("sendkey tab")
    time.sleep(0.5)
    foto("29b-foco-na-grade")
    # Esc fecha e devolve o foco ao editor (a digitação seguinte cai nele)
    hmp("sendkey esc")
    time.sleep(2)
    digitar(" ok")
    time.sleep(1)
    foto("30-esc-foco-editor")

    # Busca sem resultado: mensagem e Enter não abre nada
    super_()
    time.sleep(2)
    digitar("xyzqw")
    time.sleep(1)
    foto("31-sem-resultado")
    hmp("sendkey ret")
    time.sleep(4)
    foto("32-enter-sem-resultado")
    # Super de novo fecha
    super_()
    time.sleep(2)
    foto("33-super-fecha")

    # Atalho composto (Super+E abre o Dolphin; a central não abre)
    hmp("sendkey meta_l-e")
    time.sleep(10)
    foto("34-super-e")
    # Janela maximizada: barra sólida, central sem cortes
    hmp("sendkey meta_l-pgup")
    time.sleep(3)
    foto("35-maximizada")
    super_()
    time.sleep(3)
    foto("36-central-com-maximizada")
    hmp("sendkey esc")
    time.sleep(2)
    hmp("sendkey alt-f4")
    time.sleep(3)

    # App instalado com a central já carregada: aparece sem reiniciar nada
    krunner("previa-app-teste", 6)
    super_()
    time.sleep(3)
    digitar("novo da")
    time.sleep(1)
    foto("37-app-novo")
    hmp("sendkey esc")
    time.sleep(2)

    # Sem desfoque (efeito desligado no KWin): superfície opaca
    krunner("previa-desfoque desligar", 4)
    super_()
    time.sleep(3)
    foto("38-sem-desfoque")
    hmp("sendkey esc")
    time.sleep(2)
    krunner("previa-desfoque ligar", 4)

    # Tema escuro
    krunner("serraos-aparencia --tema escuro", 20)
    super_()
    time.sleep(3)
    foto("39-escuro")
    hmp("sendkey esc")
    time.sleep(2)

    # Consumo com a central fechada
    krunner("konsole --hold -e serraos-pure-glass estado", 8)
    foto("40-estado")
    hmp("sendkey alt-f4")
    time.sleep(3)

    # Desativar: layout e atalho de antes
    krunner("konsole --hold -e serraos-pure-glass desativar", 30)
    foto("41-desativar")
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("42-restaurado")
    super_()
    time.sleep(4)
    foto("43-super-original")
    hmp("sendkey esc")
    time.sleep(2)


def leitura(hmp, foto, digitar, rajada):
    """Roteiro curto: só os cenários de contraste (fundos difíceis, Média e Alta)."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def capturar(nome):
        hmp("sendkey meta_l 40")
        time.sleep(3)
        foto(nome)
        hmp("sendkey esc")
        time.sleep(2)

    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    for tema, fundos in (("claro", ("preto", "editor", "misto")), ("escuro", ("branco", "misto"))):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        for fundo in fundos:
            rodar_cmd(f"previa-fundo {fundo}", 5)
            for nivel in ("medium", "high"):
                rodar_cmd(f"previa-nivel {nivel}", 3)
                capturar(f"l-{tema}-{fundo}-{nivel}")
            hmp("sendkey alt-f4")
            time.sleep(2)
    hmp("sendkey meta_l-d")
    time.sleep(2)
    for tema in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        rodar_cmd("previa-nivel high", 3)
        capturar(f"l-{tema}-papel-high")


def r4(hmp, foto, digitar, rajada):
    """0.5.2 r4: pares idênticos com e sem textos (para medir o fundo atrás dos traços),
    claro e escuro sobre branco, preto, paisagem e editor misto, Média e Alta; filtros,
    foco, nomes de duas linhas em 12 pt e as verificações rápidas de comportamento."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def capturar(nome):
        hmp("sendkey meta_l 40")
        time.sleep(3)
        foto(nome)
        hmp("sendkey esc")
        time.sleep(2)

    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)

    for modo in ("t", "s"):
        rodar_cmd("previa-central-modo " + ("sem-texto" if modo == "s" else "texto"), 6)
        for tema in ("claro", "escuro"):
            rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
            for fundo in ("branco", "preto", "papel", "editor2"):
                if fundo == "papel":
                    hmp("sendkey meta_l-d")
                    time.sleep(2)
                else:
                    rodar_cmd(f"previa-fundo {fundo}", 5)
                for nivel in ("medium", "high"):
                    rodar_cmd(f"previa-nivel {nivel}", 3)
                    capturar(f"r4{modo}-{tema}-{fundo}-{nivel}")
                if fundo in ("branco", "preto"):      # mensagem sem resultados, Alta
                    hmp("sendkey meta_l 40")
                    time.sleep(3)
                    digitar("zzqx")
                    time.sleep(1.5)
                    foto(f"r4{modo}-{tema}-{fundo}-vazio")
                    hmp("sendkey esc")
                    time.sleep(2)
                if fundo == "papel":
                    hmp("sendkey meta_l-d")
                    time.sleep(2)
                else:
                    hmp("sendkey alt-f4")
                    time.sleep(2)
    rodar_cmd("previa-central-modo texto", 6)

    # filtros: Trabalho e Multimídia selecionados; foco do teclado separado da seleção (claro e escuro, Alta)
    rodar_cmd("previa-nivel high", 3)
    for tema in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        hmp("sendkey meta_l 40")
        time.sleep(3)
        hmp("sendkey tab")          # foco em "Todos"
        time.sleep(0.5)
        hmp("sendkey right")        # foco em "Trabalho"
        time.sleep(0.5)
        hmp("sendkey ret")
        time.sleep(1)
        foto(f"r4-{tema}-filtro-trabalho-com-foco")
        hmp("sendkey right")
        time.sleep(0.4)
        hmp("sendkey right")        # foco em "Multimídia" (Trabalho continua selecionado)
        time.sleep(0.5)
        foto(f"r4-{tema}-foco-multimidia-selecao-trabalho")
        hmp("sendkey ret")
        time.sleep(1)
        foto(f"r4-{tema}-filtro-multimidia")
        hmp("sendkey esc")
        time.sleep(2)

    # nomes de duas linhas, texto 12 pt, Alta (claro e escuro)
    rodar_cmd("serraos-aparencia --texto 12", 8)
    for tema in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        hmp("sendkey meta_l 40")
        time.sleep(3)
        digitar("ger")
        time.sleep(1)
        foto(f"r4-{tema}-12pt-duas-linhas")
        hmp("sendkey esc")
        time.sleep(2)
    rodar_cmd("serraos-aparencia --texto 10", 8)

    # Desativada com o desfoque ligado; Alta: sem desfoque (sólido) e de volta
    rodar_cmd("previa-nivel off", 3)
    capturar("r4-desativada")
    rodar_cmd("previa-nivel high", 3)
    rodar_cmd("previa-desfoque desligar", 4)
    capturar("r4-alta-sem-desfoque")
    rodar_cmd("previa-desfoque ligar", 4)
    capturar("r4-alta-desfoque-de-volta")

    # busca rápida após o Super, Enter, Esc e retorno do foco ao editor
    rodar_cmd("notepadnext", 12)
    digitar("texto do editor")
    rajada(["sendkey meta_l 40", "sendkey t 40", "sendkey e 40", "sendkey r 40", "sendkey m 40"], 0.12)
    time.sleep(2)
    foto("r4-busca-rapida")
    hmp("sendkey esc")
    time.sleep(2)
    digitar(" ok")
    time.sleep(1)
    foto("r4-esc-foco-volta")
    hmp("sendkey meta_l 40")
    time.sleep(3)
    digitar("konsole")
    hmp("sendkey ret")
    time.sleep(8)
    foto("r4-enter-abre")
    rodar_cmd("serraos-aparencia --tema auto", 15)


def r4b(hmp, foto, digitar, rajada):
    """0.5.2 r4, conferência: tema escuro (apoio dos nomes 0,12 na Média) — pares com e sem textos"""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    rodar_cmd("serraos-aparencia --tema escuro", 15)
    for modo in ("t", "s"):
        rodar_cmd("previa-central-modo " + ("sem-texto" if modo == "s" else "texto"), 4)
        for fundo in ("branco", "preto", "papel", "editor2"):
            if fundo == "papel":
                hmp("sendkey meta_l-d")
                time.sleep(2)
            else:
                rodar_cmd(f"previa-fundo {fundo}", 5)
            for nivel in ("medium", "high"):
                rodar_cmd(f"previa-nivel {nivel}", 3)
                hmp("sendkey meta_l 40")
                time.sleep(3)
                foto(f"r4{modo}-escuro-{fundo}-{nivel}")
                hmp("sendkey esc")
                time.sleep(2)
            if fundo == "papel":
                hmp("sendkey meta_l-d")
                time.sleep(2)
            else:
                hmp("sendkey alt-f4")
                time.sleep(2)
    rodar_cmd("previa-central-modo texto", 4)


def r5(hmp, foto, digitar, rajada):
    """0.5.2 r5: vidro uniforme, sem apoios. Pares com e sem textos nos dois temas (Média e Alta
    sobre branco, preto, Mantiqueira e editor dividido; Baixa e Desativada sobre o fundo oposto),
    foco em "Multimídia" com "Trabalho" selecionado em cada cenário, mensagem vazia, um resultado,
    12 pt e as verificações de comportamento."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def abrir():
        hmp("sendkey meta_l 40")
        time.sleep(3)

    def fechar():
        hmp("sendkey esc")
        time.sleep(2)

    def foco_multimidia(nome):
        abrir()
        for k in ("tab", "right", "ret", "right", "right"):
            hmp(f"sendkey {k}")
            time.sleep(0.6)
        time.sleep(0.8)
        foto(nome)
        fechar()

    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    rodar_cmd("previa-apoio ligar", 3)      # chave antiga ApoioLeitura=true presente: não pode reativar nada

    oposto = {"claro": "preto", "escuro": "branco"}
    for modo in ("t", "s"):
        rodar_cmd("previa-central-modo " + ("sem-texto" if modo == "s" else "texto"), 4)
        for tema in ("claro", "escuro"):
            rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
            for fundo in ("branco", "preto", "papel", "editor2"):
                if fundo == "papel":
                    hmp("sendkey meta_l-d")
                    time.sleep(2)
                else:
                    rodar_cmd(f"previa-fundo {fundo}", 5)
                niveis = ["medium", "high"] + (["low", "off"] if fundo == oposto[tema] else [])
                for nivel in niveis:
                    rodar_cmd(f"previa-nivel {nivel}", 3)
                    abrir()
                    foto(f"r5{modo}-{tema}-{fundo}-{nivel}")
                    fechar()
                    if modo == "t":
                        foco_multimidia(f"r5f-{tema}-{fundo}-{nivel}")
                if fundo == oposto[tema]:
                    for nivel in ("medium", "high"):
                        rodar_cmd(f"previa-nivel {nivel}", 3)
                        abrir()
                        digitar("zzqx")
                        time.sleep(1.5)
                        foto(f"r5{modo}-{tema}-{fundo}-{nivel}-vazio")
                        fechar()
                        if modo == "t":
                            abrir()
                            digitar("dolphin")
                            time.sleep(1.5)
                            foto(f"r5-{tema}-{fundo}-{nivel}-um-resultado")
                            fechar()
                if fundo == "papel":
                    hmp("sendkey meta_l-d")
                    time.sleep(2)
                else:
                    hmp("sendkey alt-f4")
                    time.sleep(2)
    rodar_cmd("previa-central-modo texto", 4)

    r5_comportamento(hmp, foto, digitar, rajada)


def r5b(hmp, foto, digitar, rajada):
    """0.5.2 r5, só as verificações de comportamento (a rodada completa passou do tempo da VM)"""
    r5_comportamento(hmp, foto, digitar, rajada, preparar=True)


def r5_comportamento(hmp, foto, digitar, rajada, preparar=False):
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def abrir():
        hmp("sendkey meta_l 40")
        time.sleep(3)

    def fechar():
        hmp("sendkey esc")
        time.sleep(2)

    if preparar:
        rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
        hmp("sendkey alt-f4")
        time.sleep(4)
        rodar_cmd("previa-desfoque ligar", 4)
        rodar_cmd("previa-apoio ligar", 3)

    # troca de tema com a Central já usada: claro, depois escuro, mesmo nível
    rodar_cmd("previa-nivel high", 3)
    for tema in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        abrir(); foto(f"r5-troca-tema-{tema}"); fechar()

    # nomes de duas linhas, texto 12 pt (Alta, claro e escuro)
    rodar_cmd("previa-nivel high", 3)
    rodar_cmd("serraos-aparencia --texto 12", 8)
    for tema in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {tema}", 15)
        abrir()
        digitar("ger")
        time.sleep(1)
        foto(f"r5-{tema}-12pt-duas-linhas")
        fechar()
    rodar_cmd("serraos-aparencia --texto 10", 8)

    # Desativada; Alta sem desfoque e de volta
    rodar_cmd("previa-nivel off", 3)
    abrir(); foto("r5-desativada"); fechar()
    rodar_cmd("previa-nivel high", 3)
    rodar_cmd("previa-desfoque desligar", 4)
    abrir(); foto("r5-alta-sem-desfoque"); fechar()
    rodar_cmd("previa-desfoque ligar", 4)
    abrir(); foto("r5-alta-desfoque-de-volta"); fechar()

    # Super seguido de busca rápida, Esc com retorno do foco, Tab até a grade, Enter abre
    rodar_cmd("notepadnext", 12)
    digitar("texto do editor")
    rajada(["sendkey meta_l 40", "sendkey t 40", "sendkey e 40", "sendkey r 40", "sendkey m 40"], 0.12)
    time.sleep(2)
    foto("r5-busca-rapida")
    fechar()
    digitar(" ok")
    time.sleep(1)
    foto("r5-esc-foco-volta")
    abrir()
    for _ in range(7):
        hmp("sendkey tab")
        time.sleep(0.4)
    time.sleep(0.8)
    foto("r5-tab-ate-grade")
    fechar()
    abrir()
    digitar("konsole")
    hmp("sendkey ret")
    time.sleep(8)
    foto("r5-enter-abre")
    rodar_cmd("previa-apoio desligar", 3)
    rodar_cmd("serraos-aparencia --tema auto", 15)


def r6(hmp, foto, digitar, rajada):
    """0.6 r6: prova do topo livre e do lançador na Dock, partindo do Pure Glass 0.5.12.
    Estado inicial registrado, ativação, fundos e temas, bandeja curta e longa, clima sem rede,
    hora e calendário, Super e Central, janela normal/maximizada/restaurada, mostrar área de
    trabalho, Dock com 6 e 14 tarefas, níveis de vidro, sem desfoque, foco pelo teclado, texto
    maior, tela cheia e, no fim, a restauração do layout anterior."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def clicar(x, y, espera=1.5):
        mover(x, y)
        time.sleep(0.3)
        ponteiro([{"type": "btn", "data": {"down": True, "button": "left"}}])
        time.sleep(0.12)
        ponteiro([{"type": "btn", "data": {"down": False, "button": "left"}}])
        time.sleep(espera)

    def tema(t):
        rodar_cmd(f"serraos-aparencia --tema {t}", 15)

    def papel(p):
        rodar_cmd(f"previa-papel {p}", 7)

    # mouse fora do caminho (canto inferior direito, longe da Dock)
    mover(2300, 900)

    # --- 0. Pure Glass 0.5.12 (o que já funciona) e o estado registrado
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    foto("r6-00-pure-glass-antes")
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    rodar_cmd("serraos-prova-06 estado 30", 36)

    # --- 1. ativação
    rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
    foto("r6-01-ativar-saida")
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("r6-02-ativo-mantiqueira")
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    rodar_cmd("serraos-prova-06 estado 30", 36)

    # --- 2. fundos da prévia e temas invertidos (mesmo recorte em cada comparação)
    tema("escuro")
    papel("serra-noite")
    foto("r6-serra-noite-escuro")
    rodar_cmd("serraos-prova-06 branco 1", 4)
    foto("r6-serra-noite-escuro-branco1")
    rodar_cmd("serraos-prova-06 branco 2", 4)
    tema("claro")
    foto("r6-serra-noite-claro")
    papel("cafezal")
    foto("r6-cafezal-claro")
    tema("escuro")
    foto("r6-cafezal-escuro")
    papel("litoral")
    foto("r6-litoral-escuro")
    tema("claro")
    foto("r6-litoral-claro")
    papel("serra-dia")
    foto("r6-serra-dia-claro")
    for extra in ("ipe", "pico", "neve"):
        papel(extra)
        foto(f"r6-{extra}-claro")

    # --- 3. bandeja curta e longa, sobre Litoral (céu e folhagem)
    papel("litoral")
    rodar_cmd("previa-bandeja longa", 5)
    foto("r6-litoral-claro-bandeja-longa")
    rodar_cmd("previa-bandeja curta", 5)

    # --- 4. clima, hora e calendário (Serra · noite, escuro)
    tema("escuro")
    papel("serra-noite")
    clicar(48, 20, 2.5)
    foto("r6-clima-detalhe")
    hmp("sendkey esc")
    time.sleep(1.5)
    mover(1280, 20)
    time.sleep(2.5)
    foto("r6-hora-apontar")
    clicar(1280, 20, 2.5)
    foto("r6-hora-calendario")
    hmp("sendkey esc")
    time.sleep(1.5)
    mover(2300, 900)

    # --- 5. clima sem rede (dados zerados com o Plasma reiniciado) e a volta da rede
    rodar_cmd("previa-rede desligar", 4)
    rodar_cmd("systemctl --user restart plasma-plasmashell", 20)
    foto("r6-clima-sem-rede")
    rodar_cmd("previa-rede ligar", 45)
    foto("r6-clima-rede-volta")

    # --- 6. Central de Aplicativos pelo Super e pelo lançador da Dock
    hmp("sendkey meta_l 40")
    time.sleep(3)
    foto("r6-super-central")
    rajada(["sendkey t", "sendkey e", "sendkey r", "sendkey m"], 0.12)
    time.sleep(1.5)
    foto("r6-super-busca")
    hmp("sendkey esc")
    time.sleep(2)
    # lançador: primeiro elemento da Dock (posição estimada; a foto confirma)
    clicar(1062, 1400, 3)
    foto("r6-lancador-clique")
    clicar(400, 700, 2.5)  # clique fora fecha
    foto("r6-clique-fora")
    hmp("sendkey meta_l 40")
    time.sleep(3)
    digitar("konsole")
    hmp("sendkey ret")
    time.sleep(8)
    foto("r6-enter-abre")

    # --- 7. janela normal, maximizada e restaurada (o Konsole aberto acima)
    foto("r6-janela-normal")
    hmp("sendkey meta_l-pgup")
    time.sleep(3)
    foto("r6-janela-maximizada")
    hmp("sendkey meta_l-pgup")
    time.sleep(3)
    foto("r6-janela-restaurada")

    # --- 8. mostrar área de trabalho: Dolphin minimizado antes deve continuar minimizado
    rodar_cmd("dolphin", 8)
    hmp("sendkey meta_l-pgdn")
    time.sleep(2)
    foto("r6-mostrar-antes")
    clicar(2547, 20, 3)
    foto("r6-mostrar-area")
    clicar(2547, 20, 3)
    foto("r6-mostrar-restaurar")

    # --- 9. Dock com 6 e 14 tarefas
    rodar_cmd("previa-apps 2", 12)
    foto("r6-dock-6")
    rodar_cmd("previa-apps 10", 25)
    foto("r6-dock-14")
    rodar_cmd("previa-apps fechar", 6)
    hmp("sendkey meta_l-d")  # nada de janelas restantes na frente
    time.sleep(2)

    # --- 10. vidro da Dock por nível (claro sobre Cafezal) e a Dock nativa
    tema("claro")
    papel("cafezal")
    for nivel in ("off", "low", "medium", "high"):
        rodar_cmd(f"previa-nivel {nivel}", 4)
        foto(f"r6-dock-cafezal-claro-{nivel}")
    rodar_cmd("previa-nivel medium", 4)
    rodar_cmd("serraos-prova-06 vidro-dock nao", 5)
    foto("r6-dock-nativa-cafezal-claro")
    rodar_cmd("serraos-prova-06 vidro-dock sim", 5)
    tema("escuro")
    papel("serra-noite")
    for nivel in ("off", "high"):
        rodar_cmd(f"previa-nivel {nivel}", 4)
        foto(f"r6-dock-serra-noite-escuro-{nivel}")
    rodar_cmd("previa-nivel medium", 4)

    # --- 11. sem desfoque do KWin e a volta
    rodar_cmd("previa-desfoque desligar", 5)
    foto("r6-sem-desfoque")
    rodar_cmd("previa-nivel high", 4)
    foto("r6-sem-desfoque-depois-de-mudar-nivel")
    rodar_cmd("previa-desfoque ligar", 5)
    rodar_cmd("previa-nivel medium", 4)
    foto("r6-desfoque-de-volta")

    # --- 12. foco pelo teclado nos painéis (Meta+Alt+P) e Tab
    hmp("sendkey meta_l-alt-p")
    time.sleep(2)
    foto("r6-foco-painel-1")
    hmp("sendkey tab")
    time.sleep(1)
    foto("r6-foco-painel-2")
    hmp("sendkey tab")
    time.sleep(1)
    foto("r6-foco-painel-3")
    hmp("sendkey esc")
    time.sleep(1)

    # --- 13. texto maior
    rodar_cmd("serraos-aparencia --texto 12", 10)
    foto("r6-texto-12")
    rodar_cmd("serraos-aparencia --texto 10", 10)

    # --- 14. tela cheia: os painéis não podem receber os cliques nem aparecer por cima
    rodar_cmd("previa-tela-cheia", 6)
    clicar(1280, 20, 1)
    clicar(30, 18, 1)
    clicar(2547, 20, 1)
    foto("r6-tela-cheia")
    hmp("sendkey esc")
    time.sleep(2)
    hmp("sendkey meta_l 40")
    time.sleep(3)
    foto("r6-super-depois-da-tela-cheia")
    hmp("sendkey esc")
    time.sleep(2)

    # --- 15. restauração do layout anterior
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    foto("r6-restaurar-saida")
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("r6-restaurado")
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    tema("auto")


senha = ""  # o fotografar.py preenche (novo login da VM no teste de texto)


def r7(hmp, foto, digitar, rajada):
    """0.6 r7: regra única de contraste com fotos avulsas (padrões de diagnóstico, fotos externas,
    mesma foto com outro nome, outra resolução, outro recorte, orientação EXIF, mesmo nome com
    conteúdo novo), algarismos simulados, temperatura negativa, bandeja longa, calendário,
    texto 10 → 12 → 10 em sessão e após novo login, Dock sem desfoque (iniciar, desligar e
    religar), lançador 32/40/44, realce das tarefas, canto ativo, Super, clique fora, custo em
    condições iguais e a reversão."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma", ":": "shift-semicolon"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def clicar(x, y, espera=1.5):
        mover(x, y)
        time.sleep(0.3)
        ponteiro([{"type": "btn", "data": {"down": True, "button": "left"}}])
        time.sleep(0.12)
        ponteiro([{"type": "btn", "data": {"down": False, "button": "left"}}])
        time.sleep(espera)

    def tema(t):
        rodar_cmd(f"serraos-aparencia --tema {t}", 15)

    def papel(p, espera=7):
        rodar_cmd(f"previa-papel {p}", espera)

    def registro(rotulo):
        rodar_cmd(f"serraos-prova-06 registro {rotulo}", 3)

    def cena(nome):
        foto(nome)
        registro(nome)

    mover(2300, 900)

    # --- 0. Pure Glass 0.5.12 e o custo de referência (Plasma reiniciado, 60 s de estabilização)
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    tema("escuro")
    papel("serra-noite")
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    rodar_cmd("systemctl --user restart plasma-plasmashell", 60)
    rodar_cmd("serraos-prova-06 estado 60 pure-glass-repouso", 66)
    rodar_cmd("previa-custo-troca pure-glass-troca-de-imagem cafezal", 26)
    papel("serra-noite")
    foto("r7-00-pure-glass-antes")

    # --- 1. ativação e o mesmo custo nas mesmas condições
    rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
    foto("r7-01-ativar-saida")
    hmp("sendkey alt-f4")
    time.sleep(5)
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    rodar_cmd("systemctl --user restart plasma-plasmashell", 60)
    rodar_cmd("serraos-prova-06 estado 60 prova-repouso", 66)
    rodar_cmd("previa-custo-troca prova-troca-de-imagem cafezal", 26)
    papel("serra-noite")
    cena("r7-02-ativo-serra-noite")

    # --- 2. padrões de diagnóstico, temas claro e escuro
    for t in ("claro", "escuro"):
        tema(t)
        for p in ("claro", "escuro", "invertido", "cinza", "metade", "faixas"):
            papel(p)
            cena(f"r7-padrao-{p}-{t}")

    # --- 3. algarismos simulados e temperatura negativa (sem mexer no relógio do sistema)
    tema("claro")
    for p in ("metade", "faixas", "litoral"):
        papel(p)
        for h in ("11:11", "20:08"):
            rodar_cmd(f"serraos-prova-06 teste hora {h}", 3)
            cena(f"r7-hora-{h.replace(':', '')}-{p}")
    rodar_cmd("serraos-prova-06 teste hora real", 3)
    rodar_cmd("serraos-prova-06 teste temperatura -12", 3)
    papel("claro")
    cena("r7-temp-negativa-claro")
    papel("escuro")
    cena("r7-temp-negativa-escuro")
    rodar_cmd("serraos-prova-06 teste temperatura real", 3)

    # --- 4. regressão e controles (Litoral, Ipê; Cafezal e Serra·noite), temas invertidos
    for t in ("claro", "escuro"):
        tema(t)
        for p in ("litoral", "ipe", "cafezal", "serra-noite"):
            papel(p)
            cena(f"r7-{p}-{t}")

    # --- 5. fotos externas: proporções diferentes, mesma foto com outro nome, outra resolução,
    #        outro recorte e a orientação EXIF
    tema("claro")
    for p in ("foto-montanha", "foto-montanha-copia", "foto-montanha-1600", "foto-montanha-recorte",
              "foto-montanha-exif6", "foto-panorama"):
        papel(p, 9)
        cena(f"r7-{p}")

    # --- 6. mesmo nome, conteúdo novo: o Plasma não relê sozinho; trocar e voltar relê os dois
    papel("mesmo-nome", 9)
    cena("r7-mesmo-nome-a")
    rodar_cmd("previa-sobrescrever litoral", 3)
    papel("mesmo-nome", 9)
    cena("r7-mesmo-nome-b-regravado")
    papel("claro")
    papel("mesmo-nome", 9)
    cena("r7-mesmo-nome-c-trocou-e-voltou")

    # --- 7. bandeja longa
    papel("metade")
    rodar_cmd("previa-bandeja longa", 5)
    cena("r7-bandeja-longa-metade")
    papel("litoral")
    cena("r7-bandeja-longa-litoral")

    # --- 8. calendário com bandeja longa e curta; clique no espaço vazio; foco
    tema("escuro")
    papel("serra-noite")
    clicar(1280, 20, 2.5)
    foto("r7-calendario-bandeja-longa")
    hmp("sendkey esc")
    time.sleep(1.5)
    rodar_cmd("previa-bandeja curta", 5)
    clicar(1280, 20, 2.5)
    foto("r7-calendario-bandeja-curta")
    hmp("sendkey esc")
    time.sleep(1.5)
    clicar(800, 20, 2.5)
    foto("r7-clique-espaco-vazio")
    hmp("sendkey esc")
    time.sleep(1.5)
    mover(1280, 20)
    time.sleep(2.5)
    foto("r7-hora-apontar")
    mover(2300, 900)
    hmp("sendkey meta_l-alt-p")
    time.sleep(2)
    foto("r7-foco-1")
    hmp("sendkey tab")
    time.sleep(1)
    foto("r7-foco-2")
    hmp("sendkey esc")
    time.sleep(1)

    # --- 9. texto 10 → 12 → 10 em sessão
    rodar_cmd("serraos-aparencia --texto 12", 10)
    cena("r7-texto-12-sessao")
    rodar_cmd("serraos-aparencia --texto 10", 10)
    cena("r7-texto-10-sessao")

    # --- 10. Dock sem desfoque: iniciar sem o efeito, ligar e desligar com a Dock visível
    tema("claro")
    papel("cafezal")
    rodar_cmd("previa-nivel high", 4)
    rodar_cmd("previa-desfoque desligar", 4)
    rodar_cmd("systemctl --user restart plasma-plasmashell", 25)
    cena("r7-dock-inicio-sem-desfoque")
    rodar_cmd("previa-desfoque ligar", 5)
    cena("r7-dock-desfoque-ligado")
    rodar_cmd("previa-desfoque desligar", 5)
    cena("r7-dock-desfoque-desligado")
    rodar_cmd("previa-desfoque ligar", 5)
    cena("r7-dock-desfoque-religado")
    rodar_cmd("previa-nivel medium", 4)

    # --- 11. lançador 32/40/44 e as tarefas (realce nativo com e sem efeito ao passar o mouse)
    tema("escuro")
    papel("serra-noite")
    for t in (32, 40, 44):
        rodar_cmd(f"serraos-prova-06 lancador {t}", 3)
        foto(f"r7-lancador-{t}")
    rodar_cmd("previa-apps 8", 20)
    foto("r7-tarefas-abertas")
    mover(1400, 1400)
    time.sleep(1.5)
    foto("r7-tarefas-mouse-em-cima")
    mover(2300, 900)
    rodar_cmd("previa-apps fechar", 6)
    hmp("sendkey meta_l-d")
    time.sleep(2)

    # --- 12. canto ativo, Super, clique fora
    mover(0, 0)
    time.sleep(0.2)
    mover(1, 1)
    time.sleep(0.2)
    mover(0, 0)
    time.sleep(2.5)
    foto("r7-canto-ativo")
    hmp("sendkey esc")
    time.sleep(2)
    mover(2300, 900)
    hmp("sendkey meta_l 40")
    time.sleep(3)
    foto("r7-super")
    clicar(400, 700, 2.5)
    foto("r7-clique-fora")

    # --- 13. texto 12 após novo login (sai da sessão e entra de novo)
    rodar_cmd("serraos-aparencia --texto 12", 8)
    rodar_cmd("previa-sair", 20)
    foto("r7-login-de-novo")
    digitar(senha)
    hmp("sendkey ret")
    time.sleep(40)
    cena("r7-texto-12-novo-login")
    rodar_cmd("serraos-aparencia --texto 10", 10)
    cena("r7-texto-10-depois")

    # --- 14. reversão
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    foto("r7-restaurar-saida")
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("r7-restaurado")
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    tema("auto")


def r7b(hmp, foto, digitar, rajada):
    """0.6 r7, complemento: algarismos simulados com os dois-pontos (11:11 e 20:08), temperatura
    negativa, centro físico da hora (bandeja curta e longa), canto ativo com aproximação gradual
    e o custo rotulado nas mesmas condições."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def tema(t):
        rodar_cmd(f"serraos-aparencia --tema {t}", 15)

    def papel(p, espera=7):
        rodar_cmd(f"previa-papel {p}", espera)

    def cena(nome):
        foto(nome)
        rodar_cmd(f"serraos-prova-06 registro {nome}", 3)

    mover(2300, 900)
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    tema("escuro")
    papel("serra-noite")
    rodar_cmd("systemctl --user restart plasma-plasmashell", 60)
    rodar_cmd("serraos-prova-06 estado 60 pure-glass-repouso", 66)
    rodar_cmd("previa-custo-troca pure-glass-troca-de-imagem cafezal", 26)
    papel("serra-noite")
    rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
    hmp("sendkey alt-f4")
    time.sleep(5)
    rodar_cmd("systemctl --user restart plasma-plasmashell", 60)
    rodar_cmd("serraos-prova-06 estado 60 prova-repouso", 66)
    rodar_cmd("previa-custo-troca prova-troca-de-imagem cafezal", 26)

    tema("claro")
    for p in ("metade", "faixas", "litoral"):
        papel(p)
        for h in ("1111", "2008"):
            rodar_cmd(f"serraos-prova-06 teste hora {h}", 3)
            cena(f"r7b-hora-{h}-{p}")
    rodar_cmd("serraos-prova-06 teste hora real", 3)
    rodar_cmd("serraos-prova-06 teste temperatura -12", 3)
    for p in ("claro", "escuro", "metade"):
        papel(p)
        cena(f"r7b-temp-negativa-{p}")
    rodar_cmd("serraos-prova-06 teste temperatura real", 3)

    # centro físico da hora, bandeja curta e longa (fundo liso: o texto aparece inteiro)
    papel("claro")
    cena("r7b-centro-bandeja-curta")
    rodar_cmd("previa-bandeja longa", 5)
    cena("r7b-centro-bandeja-longa")
    rodar_cmd("previa-bandeja curta", 5)

    # canto ativo: aproximação gradual até o canto e espera (como uma pessoa empurrando o mouse)
    papel("serra-noite")
    for i in range(12, -1, -1):
        mover(i * 6, i * 4)
        time.sleep(0.04)
    for _ in range(15):
        mover(0, 0)
        time.sleep(0.07)
    time.sleep(2)
    foto("r7b-canto-ativo")
    hmp("sendkey esc")
    time.sleep(2)
    mover(2300, 900)

    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("r7b-restaurado")
    tema("auto")


def r7c(hmp, foto, digitar, rajada):
    """0.6 r7, borda calibrada: a opacidade da borda passa a contar a cobertura efetiva medida na
    r7 (~65%). Só os casos de borda (metade, faixas, Litoral, algarismos simulados) e controles."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def papel(p, espera=7):
        rodar_cmd(f"previa-papel {p}", espera)

    def cena(nome):
        foto(nome)
        rodar_cmd(f"serraos-prova-06 registro {nome}", 3)

    mover(2300, 900)
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
    hmp("sendkey alt-f4")
    time.sleep(5)
    for t in ("claro", "escuro"):
        rodar_cmd(f"serraos-aparencia --tema {t}", 15)
        for p in ("metade", "faixas", "litoral", "cinza", "invertido"):
            papel(p)
            cena(f"r7c-{p}-{t}")
    rodar_cmd("serraos-aparencia --tema claro", 15)
    for p in ("metade", "faixas", "litoral"):
        papel(p)
        for h in ("1111", "2008"):
            rodar_cmd(f"serraos-prova-06 teste hora {h}", 3)
            cena(f"r7c-hora-{h}-{p}")
    rodar_cmd("serraos-prova-06 teste hora real", 3)
    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("r7c-restaurado")
    rodar_cmd("serraos-aparencia --tema auto", 15)


def r7d(hmp, foto, digitar, rajada):
    """0.6 r7, bandeja medida ícone por ícone (a r7 media só o traço do "mostrar"): os cenários
    em que a bandeja decide algo, nos dois temas onde importa."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def papel(p, espera=7):
        rodar_cmd(f"previa-papel {p}", espera)

    def cena(nome):
        foto(nome)
        rodar_cmd(f"serraos-prova-06 registro {nome}", 3)

    mover(2300, 900)
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
    hmp("sendkey alt-f4")
    time.sleep(5)
    rodar_cmd("serraos-aparencia --tema claro", 15)
    for p in ("claro", "escuro", "invertido", "cinza", "metade", "faixas", "litoral", "ipe", "cafezal",
              "serra-noite", "foto-montanha", "foto-montanha-recorte", "foto-panorama"):
        papel(p, 9 if p.startswith("foto") else 7)
        cena(f"r7d-{p}-claro")
    rodar_cmd("serraos-aparencia --tema escuro", 15)
    for p in ("invertido", "litoral", "cafezal", "serra-noite"):
        papel(p)
        cena(f"r7d-{p}-escuro")
    rodar_cmd("previa-bandeja longa", 5)
    for p in ("metade", "litoral", "faixas"):
        papel(p)
        cena(f"r7d-bandeja-longa-{p}")
    rodar_cmd("previa-bandeja curta", 5)
    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("r7d-restaurado")
    rodar_cmd("serraos-aparencia --tema auto", 15)


def r8(hmp, foto, digitar, rajada):
    """0.6 r8: (A) custo da prova 0.2.6 → 0.3.0 contra a base 0.5.12 em sessões equivalentes
    (3 repetições), ciclos de troca de papel, calendário e bandeja, e variantes de diagnóstico
    (sem efeitos, sem clima, sem leitura, devolvendo memória); estado "sem leitura" com e sem borda
    e a escolha manual. (B) estilo das tarefas: blocos (nativo) × indicadores (estilo SerraOS
    separado), dois temas, ponteiro, teclado, sem desfoque, um app com duas janelas, minimizado e
    pedindo atenção; outros componentes com os dois estilos; custo incremental do estilo.
    (C) reversão com a lista do que volta ao estado anterior."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def clicar(x, y, espera=1.5):
        mover(x, y)
        time.sleep(0.3)
        ponteiro([{"type": "btn", "data": {"down": True, "button": "left"}}])
        time.sleep(0.12)
        ponteiro([{"type": "btn", "data": {"down": False, "button": "left"}}])
        time.sleep(espera)

    def tema(t):
        rodar_cmd(f"serraos-aparencia --tema {t}", 15)

    def papel(p, espera=7):
        rodar_cmd(f"previa-papel {p}", espera)

    def custo(rotulo, estab=75, dur=45):
        rodar_cmd("systemctl --user restart plasma-plasmashell", estab)
        rodar_cmd(f"serraos-prova-06 estado {dur} {rotulo}", dur + 6)

    mover(2300, 900)
    # --- 0. base Pure Glass 0.5.12, mesma cena para todas as medidas
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    tema("escuro")
    papel("serra-noite")

    # --- A1. três repetições base × prova (Plasma reiniciado, 75 s de estabilização, 45 s medidos)
    for rep in (1, 2, 3):
        custo(f"base-{rep}")
        rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
        hmp("sendkey alt-f4")
        time.sleep(4)
        custo(f"prova-{rep}")
        if rep < 3:
            rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
            hmp("sendkey alt-f4")
            time.sleep(4)
    foto("r8-a1-prova-ativa")

    # --- A2. ciclos na mesma sessão: trocas de papel (volta ao inicial), calendário, bandeja, repouso
    rodar_cmd("serraos-prova-06 estado 30 ciclo-inicio", 36)
    rodar_cmd("previa-trocas 1 serra-noite cafezal", 12)
    rodar_cmd("serraos-prova-06 estado 20 ciclo-1-troca", 26)
    rodar_cmd("previa-trocas 9 serra-noite cafezal", 80)
    rodar_cmd("serraos-prova-06 estado 20 ciclo-10-trocas", 26)
    rodar_cmd("previa-trocas 20 serra-noite cafezal", 170)
    rodar_cmd("serraos-prova-06 estado 20 ciclo-30-trocas", 26)
    for _ in range(20):
        clicar(1280, 20, 1.2)
        hmp("sendkey esc")
        time.sleep(0.8)
    mover(2300, 900)
    rodar_cmd("serraos-prova-06 estado 20 calendario-20-vezes", 26)
    rodar_cmd("previa-ciclos-bandeja 20", 85)
    rodar_cmd("serraos-prova-06 estado 20 bandeja-20-ciclos", 26)
    time.sleep(120)
    rodar_cmd("serraos-prova-06 estado 30 repouso-120s", 36)

    # --- A3. variantes de diagnóstico (um fator por vez; mesma cena)
    for v in ("sem-efeitos", "sem-clima", "devolver", "sem-leitura"):
        rodar_cmd(f"serraos-prova-06 diagnostico-variante {v}", 3)
        custo(f"variante-{v}")
        if v == "sem-leitura":
            # estado "sem leitura": branco com borda escura discreta × branco puro × escolha manual
            papel("claro")
            foto("r8-sem-leitura-claro-borda")
            rodar_cmd("serraos-prova-06 registro r8-sem-leitura-claro-borda", 3)
            rodar_cmd("serraos-prova-06 sem-leitura-borda nao", 3)
            foto("r8-sem-leitura-claro-sem-borda")
            rodar_cmd("serraos-prova-06 sem-leitura-borda sim", 3)
            rodar_cmd("serraos-prova-06 cor grafite", 3)
            foto("r8-sem-leitura-manual-grafite")
            rodar_cmd("serraos-prova-06 registro r8-sem-leitura-manual-grafite", 3)
            rodar_cmd("serraos-prova-06 cor auto", 3)
            foto("r8-sem-leitura-volta-auto")
            papel("serra-noite")
    rodar_cmd("serraos-prova-06 diagnostico-variante normal", 3)
    custo("prova-normal")

    # --- B. estilo das tarefas: custo incremental (sem apps), depois as cenas
    rodar_cmd("serraos-prova-06 tarefas indicadores", 6)
    custo("prova-indicadores")
    rodar_cmd("serraos-prova-06 tarefas", 3)
    rodar_cmd("serraos-prova-06 tarefas blocos", 6)

    # apps: Konsole com duas janelas, Dolphin, Gwenview minimizado e uma janela pedindo atenção
    rodar_cmd("konsole", 6)
    rodar_cmd("konsole", 6)
    rodar_cmd("dolphin", 7)
    rodar_cmd("gwenview", 8)
    hmp("sendkey meta_l-pgdn")
    time.sleep(2)
    rodar_cmd("previa-atencao", 10)
    hmp("sendkey meta_l-d")  # janelas recolhidas: a Dock fica à vista
    time.sleep(2)

    # tarefas na Dock: lançador (60) + 8 tarefas de 72 px; botão alvo = Dolphin (2ª célula)
    alvo_x = 1280 - (76 + 72 * 8) // 2 + 8 + 60 + 35
    for estilo in ("blocos", "indicadores"):
        rodar_cmd(f"serraos-prova-06 tarefas {estilo}", 8)
        for t, p in (("claro", "cafezal"), ("escuro", "serra-noite")):
            tema(t)
            papel(p)
            mover(2300, 900)
            time.sleep(1.5)
            foto(f"r8-dock-{estilo}-{t}-repouso")
            mover(alvo_x, 1400)
            time.sleep(1.5)
            foto(f"r8-dock-{estilo}-{t}-ponteiro-dolphin")
            mover(2300, 900)
            time.sleep(1.5)
            foto(f"r8-dock-{estilo}-{t}-depois")
            hmp("sendkey meta_l-alt-p")
            time.sleep(1)
            hmp("sendkey meta_l-alt-p")
            time.sleep(1)
            hmp("sendkey tab")
            time.sleep(1)
            hmp("sendkey tab")
            time.sleep(1)
            foto(f"r8-dock-{estilo}-{t}-teclado")
            hmp("sendkey esc")
            time.sleep(1)
        # outros componentes com o mesmo estilo (escuro): Central, calendário com bandeja curta e longa
        hmp("sendkey meta_l 40")
        time.sleep(3)
        foto(f"r8-estilo-{estilo}-central")
        hmp("sendkey esc")
        time.sleep(2)
        clicar(1280, 20, 2.5)
        foto(f"r8-estilo-{estilo}-calendario-curta")
        hmp("sendkey esc")
        time.sleep(1.5)
        rodar_cmd("previa-bandeja longa", 5)
        clicar(1280, 20, 2.5)
        foto(f"r8-estilo-{estilo}-calendario-longa")
        hmp("sendkey esc")
        time.sleep(1.5)
        rodar_cmd("previa-bandeja curta", 5)
        # sem desfoque (claro)
        tema("claro")
        papel("cafezal")
        rodar_cmd("previa-desfoque desligar", 5)
        mover(2300, 900)
        foto(f"r8-dock-{estilo}-claro-sem-desfoque")
        rodar_cmd("previa-desfoque ligar", 5)
        tema("escuro")
        papel("serra-noite")

    # --- C. reversão (com o estilo de indicadores ainda ativo: o desativar devolve o estilo)
    rodar_cmd("previa-apps fechar", 5)
    rodar_cmd("pkill -f atencao.qml", 3)
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    foto("r8-restaurar-saida")
    hmp("sendkey alt-f4")
    time.sleep(5)
    foto("r8-restaurado")
    rodar_cmd("serraos-prova-06 tarefas", 3)
    rodar_cmd("serraos-prova-06 diagnostico", 8)
    hmp("sendkey meta_l 40")
    time.sleep(3)
    foto("r8-restaurado-super")
    hmp("sendkey esc")
    time.sleep(2)
    tema("auto")


def r8b(hmp, foto, digitar, rajada, pref="r8b"):
    """0.6 r8, parte B de novo: o estilo de indicadores aplicado DEPOIS da troca de tema (a
    Central de Aparência troca o estilo do Plasma junto com o tema). Mesmos apps e estados nos dois
    estilos e nos dois temas; outros componentes (topo, Central, calendário) com os dois estilos;
    a troca de tema com os indicadores ativos; reversão."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def clicar(x, y, espera=1.5):
        mover(x, y)
        time.sleep(0.3)
        ponteiro([{"type": "btn", "data": {"down": True, "button": "left"}}])
        time.sleep(0.12)
        ponteiro([{"type": "btn", "data": {"down": False, "button": "left"}}])
        time.sleep(espera)

    def tema(t):
        rodar_cmd(f"serraos-aparencia --tema {t}", 15)

    def papel(p, espera=7):
        rodar_cmd(f"previa-papel {p}", espera)

    mover(2300, 900)
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
    hmp("sendkey alt-f4")
    time.sleep(5)

    rodar_cmd("konsole", 6)
    rodar_cmd("konsole", 6)
    rodar_cmd("dolphin", 7)
    rodar_cmd("gwenview", 8)
    hmp("sendkey meta_l-pgdn")
    time.sleep(2)
    rodar_cmd("previa-atencao", 10)
    hmp("sendkey meta_l-d")
    time.sleep(2)

    alvo_x = 1280 - (76 + 72 * 8) // 2 + 8 + 60 + 35   # Dolphin, 2ª célula
    for t, p in (("claro", "cafezal"), ("escuro", "serra-noite")):
        tema(t)
        papel(p)
        for estilo in ("blocos", "indicadores"):
            if estilo == "indicadores":
                rodar_cmd("serraos-prova-06 tarefas indicadores", 8)
            rodar_cmd("serraos-prova-06 tarefas", 3)
            mover(2300, 900)
            time.sleep(1.5)
            foto(f"{pref}-{t}-{estilo}-repouso")
            mover(alvo_x, 1400)
            time.sleep(1.5)
            foto(f"{pref}-{t}-{estilo}-ponteiro-dolphin")
            mover(2300, 900)
            time.sleep(2)
            foto(f"{pref}-{t}-{estilo}-depois")
            hmp("sendkey meta_l-alt-p")
            time.sleep(1)
            hmp("sendkey meta_l-alt-p")
            time.sleep(1)
            hmp("sendkey tab")
            time.sleep(1)
            hmp("sendkey tab")
            time.sleep(1)
            foto(f"{pref}-{t}-{estilo}-teclado")
            hmp("sendkey esc")
            time.sleep(1)
            hmp("sendkey meta_l 40")
            time.sleep(3)
            foto(f"{pref}-{t}-{estilo}-central")
            hmp("sendkey esc")
            time.sleep(2)
            clicar(1280, 20, 2.5)
            foto(f"{pref}-{t}-{estilo}-calendario")
            hmp("sendkey esc")
            time.sleep(1.5)
            if t == "claro":
                rodar_cmd("previa-desfoque desligar", 5)
                mover(2300, 900)
                foto(f"{pref}-{t}-{estilo}-sem-desfoque")
                rodar_cmd("previa-desfoque ligar", 5)
        # bandeja longa com o calendário, só no escuro e com indicadores ativos
        if t == "escuro":
            rodar_cmd("previa-bandeja longa", 5)
            clicar(1280, 20, 2.5)
            foto(pref + "-escuro-indicadores-calendario-bandeja-longa")
            hmp("sendkey esc")
            time.sleep(1.5)
            rodar_cmd("previa-bandeja curta", 5)
            # trocar o tema com os indicadores ativos: o que acontece com o estilo
            tema("claro")
            rodar_cmd("serraos-prova-06 tarefas", 3)
            foto(pref + "-indicadores-depois-de-trocar-tema")
            tema("escuro")
        rodar_cmd("serraos-prova-06 tarefas blocos", 8)

    rodar_cmd("previa-apps fechar", 5)
    rodar_cmd("pkill -f atencao.qml", 3)
    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    foto(pref + "-restaurar-saida")
    hmp("sendkey alt-f4")
    time.sleep(5)
    rodar_cmd("serraos-prova-06 tarefas", 3)
    foto(pref + "-restaurado")
    tema("auto")


def r8c(hmp, foto, digitar, rajada):
    """0.6 r8, ciclos comparados: calendário (20/40/60 aberturas), bandeja (20/40) e papel
    (30 idas e voltas) na base 0.5.12 e na prova, para ver se a memória cresce sem parar e se o
    crescimento é da prova ou do próprio Plasma."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {teclas.get(c, c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def mover(x, y):
        ponteiro([{"type": "abs", "data": {"axis": "x", "value": round(x * 32767 / 2559)}},
                  {"type": "abs", "data": {"axis": "y", "value": round(y * 32767 / 1439)}}])

    def clicar(x, y, espera=1.5):
        mover(x, y)
        time.sleep(0.3)
        ponteiro([{"type": "btn", "data": {"down": True, "button": "left"}}])
        time.sleep(0.12)
        ponteiro([{"type": "btn", "data": {"down": False, "button": "left"}}])
        time.sleep(espera)

    def medir(rotulo, dur=20):
        rodar_cmd(f"serraos-prova-06 estado {dur} {rotulo}", dur + 6)

    def ciclos(prefixo):
        rodar_cmd("systemctl --user restart plasma-plasmashell", 75)
        medir(f"{prefixo}-inicio", 30)
        for n in (20, 40, 60):
            for _ in range(20):
                clicar(1280, 20, 1.2)
                hmp("sendkey esc")
                time.sleep(0.8)
            mover(2300, 900)
            medir(f"{prefixo}-calendario-{n}")
        for n in (20, 40):
            rodar_cmd("previa-ciclos-bandeja 20", 85)
            medir(f"{prefixo}-bandeja-{n}")
        rodar_cmd("previa-trocas 30 serra-noite cafezal", 250)
        medir(f"{prefixo}-papel-30")
        time.sleep(120)
        medir(f"{prefixo}-repouso-120s", 30)

    mover(2300, 900)
    rodar_cmd("konsole --hold -e serraos-pure-glass ativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    rodar_cmd("previa-desfoque ligar", 4)
    rodar_cmd("serraos-aparencia --tema escuro", 15)
    rodar_cmd("previa-papel serra-noite", 7)
    ciclos("base")
    rodar_cmd("konsole --hold -e serraos-prova-06 ativar", 30)
    hmp("sendkey alt-f4")
    time.sleep(4)
    ciclos("prova")
    rodar_cmd("konsole --hold -e serraos-prova-06 desativar", 25)
    hmp("sendkey alt-f4")
    time.sleep(4)
    foto("r8c-restaurado")
    rodar_cmd("serraos-aparencia --tema auto", 15)


def r8d(hmp, foto, digitar, rajada):
    """0.6 r8, indicadores corrigidos (formas dentro dos cantos, traço ativo na cor de foco)."""
    r8b(hmp, foto, digitar, rajada, pref="r8d")


def r9(hmp, foto, digitar, rajada):
    """0.6 r9: ensaio do teste físico (A1, B, A2) com a ferramenta teste-r9.sh, na mesma ordem do
    PC. Entre os blocos, novo login (no PC será reinício). No fim, o caminho de emergência."""
    teclas = {" ": "spc", "-": "minus", ".": "dot", "_": "shift-minus", "/": "slash", ",": "comma"}

    def tecla(c):
        return "shift-" + c.lower() if c.isupper() else teclas.get(c, c)

    def rodar_cmd(comando, espera):
        hmp("sendkey alt-spc")
        time.sleep(2.5)
        rajada([f"sendkey {tecla(c)}" for c in comando] + ["sendkey ret"], 0.06)
        time.sleep(espera)

    def novo_login():
        rodar_cmd("previa-sair", 20)
        digitar(senha)
        hmp("sendkey ret")
        time.sleep(35)

    def terminal(comando, espera, nome=None):
        rodar_cmd(f"konsole --hold -e {comando}", espera)
        if nome:
            foto(nome)
        hmp("sendkey alt-f4")
        time.sleep(3)

    ponteiro([{"type": "abs", "data": {"axis": "x", "value": 29000}}, {"type": "abs", "data": {"axis": "y", "value": 20000}}])
    terminal("serraos-pure-glass ativar", 25)
    rodar_cmd("serraos-aparencia --tema auto", 15)
    terminal("r9 antes", 10, "r9-antes")
    terminal("r9 repouso A1", 8, "r9-tema-auto-recusado")
    rodar_cmd("serraos-aparencia --tema escuro", 15)
    novo_login()
    terminal("r9 repouso A1", 135, "r9-repouso-a1")
    rodar_cmd("previa-quadros", 3)
    rodar_cmd("previa-quadros", 3)
    terminal("r9 jogo A1", 5, "r9-jogo-a1")
    terminal("r9 repouso B", 6, "r9-b-recusado")

    terminal("serraos-prova-06 ativar", 30, "r9-ativar")
    terminal("serraos-prova-06 tarefas indicadores", 8, "r9-indicadores")
    novo_login()
    foto("r9-b-apos-login")
    terminal("r9 repouso B", 400, "r9-repouso-b")
    rodar_cmd("previa-quadros", 3)
    terminal("r9 jogo B", 5, "r9-jogo-b")

    terminal("serraos-prova-06 desativar", 25, "r9-desativar")
    terminal("r9 conferir", 6, "r9-conferir")
    novo_login()
    foto("r9-a2-apos-login")
    terminal("r9 repouso A2", 135, "r9-repouso-a2")
    rodar_cmd("previa-quadros", 3)
    terminal("r9 jogo A2", 5, "r9-jogo-a2")
    rodar_cmd("serraos-aparencia --tema auto", 15)
    terminal("r9 conferir", 6, "r9-conferir-final")

    # emergência: prova ativa e volta só pela cópia independente
    rodar_cmd("serraos-aparencia --tema escuro", 15)
    terminal("serraos-prova-06 ativar", 30)
    terminal("serraos-prova-06 tarefas indicadores", 8)
    terminal("r9 recuperar", 15, "r9-recuperar")
    novo_login()
    foto("r9-recuperado")
    terminal("r9 conferir", 6, "r9-conferir-recuperado")
