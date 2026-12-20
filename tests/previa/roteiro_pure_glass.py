"""Prévia em VM: roteiro do protótipo Pure Glass 0.4 (critérios de aceite do ChatGPT).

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
