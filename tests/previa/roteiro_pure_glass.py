"""Prévia em VM: roteiro do protótipo Pure Glass (0.4 a 0.5.2 r3; critérios da direção criativa).

Chamado pelo fotografar.py com ROTEIRO=pure-glass, depois do login.
"""
import time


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
