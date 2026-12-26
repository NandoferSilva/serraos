#!/usr/bin/env python3
"""0.7 r8: ensaio do ajudante do PC (pc.sh), do "antes" ao "depois", e da volta que ele escreve."""
import base64, zipfile, io
from base import *

preparar(); som(); papel(MANTIQUEIRA); fixar(); nivel("low")
prova("ativar"); time.sleep(18); novo_login(); guardar("pc")
vm("curl -fsSO http://10.0.2.2:8099/pc.sh; which spectacle ffmpeg ffprobe bsdtar kreadconfig6")


def ajudante(etapa):
    abrir(f"bash -c 'bash ~/pc.sh {etapa} > ~/{etapa}.log 2>&1 < /dev/null'")
    for n in (1, 2):
        for _ in range(90):
            if vm("pgrep -fc '[f]undo.qml'", mostra=False)[1].strip() not in ("0", ""): break
            time.sleep(1)
        time.sleep(3); clicar(*BOTAO); time.sleep(0.8); mover(1500, 1000); time.sleep(1); foto(f"{etapa}-tela-{n}", 0.2)
        for _ in range(40):
            if vm("pgrep -fc '[f]undo.qml'", mostra=False)[1].strip() in ("0", ""): break
            time.sleep(1)
        time.sleep(0.5); fechar_painel()
    time.sleep(8); log(vm(f"cat ~/{etapa}.log; cat ~/SerraOS-r8/{etapa}/estado.txt; ls -l ~/SerraOS-r8 ~/SerraOS-r8/*; cat ~/SerraOS-r8/COMO-VOLTAR.txt")[1])
    z = vm(f"base64 -w0 ~/SerraOS-r8/SerraOS-r8-{etapa}.zip", mostra=False)[1]
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(z))) as a:
        nomes = a.namelist()
        for n in nomes:
            if n.endswith(".png"): open(f"previa/r07-7-pc-{n}", "wb").write(a.read(n))
        texto = a.read("estado.txt").decode()
    confere(f"{etapa}: zip com o estado e os dois recortes", len([n for n in nomes if n.endswith(".png")]) == 2 and "teste" not in texto.replace("de teste", ""), nomes)
    confere(f"{etapa}: vidro devolvido", "Vidro de volta em: low" in texto and vm("kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia", mostra=False)[1] == "low")
    return texto


ajudante("antes"); guardar("pc2"); confere("o ajudante não muda nada", compara("pc", "pc2") == "", compara("pc", "pc2"))
candidata(); novo_login(); t = ajudante("depois")
confere("depois: um botão, na 0.7.0", "serraos-pure-glass 0.7.0" in t and "Botões da Central no painel: 1" in t)
c = vm("grep -m1 'sudo pacman -U' ~/SerraOS-r8/COMO-VOLTAR.txt", mostra=False)[1].strip()
r = vm(c.replace("pacman -U", "pacman -U --noconfirm") + " 2>&1 | tail -n 6; pacman -Q | grep serraos-", 300)[1]
confere("a volta escrita no arquivo funciona", all(x in r for x in ("pure-glass 0.6.0", "prova-07 0.4.2", "painel 0.1.7")), r)
novo_login(); guardar("volta"); confere("volta: tudo como antes", compara("pc", "volta") == "" and "Prova 0.7: ativa" in prova("estado")[1], compara("pc", "volta"))
fim()
