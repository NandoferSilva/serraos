#!/usr/bin/env python3
"""Ensaio da 0.6 definitiva: a mesma situação do PC (base 0.5.12 com a prova 0.6.0 ligada) passa
para o Pure Glass 0.6.0 + serraos-visual 0.8.0 e tem de ficar igual, pixel a pixel, no topo, na
Dock e na Central. Depois: contatos escondidos, temas, reinício, volta à base e os outros caminhos."""
from comum import *
from PIL import Image, ImageChops

preparar()
DEFINITIVOS = " ".join(PACOTES[2:])
PRC = "~/.config/plasmarc"
APP = "~/.config/plasma-org.kde.plasma.desktop-appletsrc"
FORA = "'^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems)'"
CONTATOS = "org.kde.merkuro.contact.applet"


def janela(filtro, acao):
    ui("f=$(mktemp); cat > $f.js <<'J'\nfor (const w of workspace.windowList()) { if (w.normalWindow && (w.caption + w.resourceClass).indexOf(\"" + filtro + "\") >= 0) { " + acao + " } }\nJ\n"
       "n=$(busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript s $f.js | awk '{print $2}'); busctl --user call org.kde.KWin /Scripting/Script$n org.kde.kwin.Script run >/dev/null", mostra=False)
    time.sleep(1.2)


def chave():
    return vm(f"awk '/^\\[/{{g=$0}} g==\"[Theme]\" && /^name=/{{print; f=1}} END{{if(!f) print \"ausente\"}}' {PRC} 2>/dev/null || echo ausente", mostra=False)[1]


def fixar():
    # hora e temperatura fixas, para as fotos serem comparáveis
    for k, v in (("Hora", "20:14"), ("Temperatura", "29")):
        ui(f"kwriteconfig6 --file serraos-topo-livrerc --group Teste --key {k} --notify -- {v}", mostra=False)
    time.sleep(2)


def cenas(rotulo, temas=("escuro", "claro")):
    """as mesmas quatro cenas por tema, para comparar versões"""
    for t in temas:
        tema(t)
        papel(MANTIQUEIRA)
        parado()
        e = estilo()
        confere(f"{rotulo}: estilo do tema {t}", e == [f"serraos-dock-{t}", f"org.serraos.{t}"], e)
        janela("konsole", "workspace.activeWindow = w;")
        foto(f"{rotulo}-{t}-janela", 2)
        janela("Fotos-da-serra", "workspace.activeWindow = w;")
        foto(f"{rotulo}-{t}-grupo", 1.5)
        teclas("meta_l")
        foto(f"{rotulo}-{t}-central", 3)
        teclas("esc")
        time.sleep(1.5)


REGIOES = {"topo": (0, 0, L, 40), "dock": (900, 1350, 1660, A), "central": (620, 300, 1940, 1110)}


# Dolphin e Configurações na Dock e na Central; símbolo do clima (o tempo real muda no caminho)
ACENTO = [(1108, 1376, 1156, 1422), (1468, 1376, 1516, 1422), (1535, 515, 1630, 605), (1735, 515, 1832, 605)]
CLIMA = (14, 6, 40, 30)


def comparar(a, b, temas=("escuro", "claro"), topo=True, tempo=True):
    for t in temas:
        for c in ("janela", "grupo", "central"):
            x, y = (Image.open(f"previa/r14-{r}-{t}-{c}.png").convert("RGB") for r in (a, b))
            for nome, cx in REGIOES.items():
                if (nome == "central") != (c == "central") and nome == "central" or (nome == "topo" and not topo):
                    continue
                d = ImageChops.difference(x, y).convert("L")
                # ícones do Breeze pintados com a cor de destaque, que o KDE tira do papel de parede e
                # que alterna entre dois tons de uma troca de tema para outra (também na prova)
                for m in ACENTO + ([CLIMA] if not tempo else []):
                    d.paste(0, m)
                d = d.crop(cx)
                maior = d.getextrema()[1]
                n = sum(d.histogram()[13:])
                confere(f"{b} igual a {a}: {t} · {c} · {nome}", n == 0, f"maior diferença {maior}, pixels acima de 12: {n}")


def erros(rotulo):
    s = vm("journalctl --user -b --no-pager -o cat | grep -E 'org.serraos|serraos/topo|serraos-topo' | grep -i -E 'error|erro\\b|TypeError|ReferenceError|Binding loop|não encontrado' | sort | uniq -c | sort -rn | head -20")[1]
    confere(f"{rotulo}: sem erros no diário", s == "", s)


def arranjo(f):
    vm(f"grep -v -E {FORA} {APP} > {f}", mostra=False)


# ================================================================ 1. a situação do PC
abrir_grupo()
abrir("konsole")
time.sleep(6)
for n, g in (("Fotos-da-serra", "200, 200, 900, 600"), ("Projetos", "260, 260, 900, 600"), ("konsole", "1300, 200, 900, 600")):
    janela(n, f"w.frameGeometry = Qt.rect({g});")
vm(f"kwriteconfig6 --file $HOME/.config/plasmarc --group Theme --key name --delete; ls /var/cache/pacman/pkg | grep -E 'serraos-(pure-glass|visual)-[0-9]'")
arranjo("~/base.txt")
prova("ativar")
time.sleep(14)
prova("tarefas", "indicadores")
prova("reflexo", "nenhum")
fixar()
time.sleep(3)
cenas("prova")

# ================================================================ 2. instalar e consolidar
arranjo("~/com-prova.txt")
vm(f"yes | sudo pacman -U {DEFINITIVOS} 2>&1 | tail -n 25", 400)
r = vm("pacman -Q serraos-pure-glass serraos-visual serraos-prova-06 2>&1; pacman -Qkk serraos-pure-glass serraos-visual 2>&1 | tail -n 4")[1]
confere("pacotes trocados, prova retirada", "serraos-pure-glass 0.6.0" in r and "serraos-visual 0.8.0" in r and "'serraos-prova-06'" in r, r)
foto("instalado-antes-de-consolidar", 1)
pg("estado")
r = pg("consolidar")[1]
time.sleep(14)
confere("consolidar terminou", "0.6 consolidado" in r)
confere("de novo não faz nada", "já está consolidada" in pg("consolidar")[1])
vm("cd ~/.local/share/serraos-pure-glass; find . -maxdepth 3 | sort | head -60; cat versao base-0.5/estilo; cat ~/.config/serraos-topo-livrerc; ls -A ~/.local/share/plasma/look-and-feel ~/.local/share/plasma/desktoptheme ~/.local/share/serraos-prova-06 2>&1")
confere("plasmarc do usuário sem a chave de estilo", chave() == "ausente", chave())
r = vm(f"grep -v -E {FORA} {APP} | diff ~/com-prova.txt -")[1]
confere("painéis, favoritos e papel de parede iguais aos da prova", r == "", r)
r = vm(f"grep -v -E {FORA} ~/.local/share/serraos-pure-glass/base-0.5/plasma-org.kde.plasma.desktop-appletsrc | diff ~/base.txt -")[1]
confere("a cópia da base é a base", r == "", r)
fixar()
cenas("definitiva")
comparar("prova", "definitiva")
erros("definitiva")

# ================================================================ 3. contatos escondidos
tema("escuro")
vm("grep -E 'hiddenItems|shownItems|extraItems' " + APP)
foto("contatos-1-antes", 1)
confere("contatos: comando", CONTATOS in pg("bandeja", "esconder", CONTATOS)[1])
foto("contatos-2-escondido", 2.5)
vm("grep -E 'hiddenItems|shownItems|extraItems' " + APP)
tema("claro"); foto("contatos-3-outro-tema", 1); tema("escuro")
ui("systemctl --user restart plasma-plasmashell.service", mostra=False)
time.sleep(14)
foto("contatos-4-plasma-reiniciado", 1)
r = vm("grep -E 'hiddenItems' " + APP + "; pacman -Q merkuro")[1]
confere("contatos continuam escondidos e o aplicativo instalado", CONTATOS in r and "merkuro " in r, r)

# ================================================================ 4. reinício do computador
vm("sudo systemctl reboot", 20, False)
time.sleep(40)
log("de volta em", espera_vm())
time.sleep(25)
confere("sessão aberta depois de reiniciar", entrar())
ui(DESF.format("loadEffect"))   # a VM não tem placa de vídeo: o KWin não liga o desfoque sozinho
time.sleep(8)
foto("reiniciado", 1)
confere("estilo depois de reiniciar", estilo() == ["serraos-dock-escuro", "org.serraos.escuro"], estilo())
r = vm("grep hiddenItems " + APP)[1]
confere("contatos escondidos depois de reiniciar", CONTATOS in r, r)
pg("estado")
vm("p=$(systemctl --user show -p MainPID --value plasma-plasmashell.service); a=$(awk '{print $14+$15}' /proc/$p/stat); sleep 60; b=$(awk '{print $14+$15}' /proc/$p/stat); echo \"parado 60 s: $(( (b-a)*10 )) ms de processador\"; grep -E '^(Pss|Private_Dirty)' /proc/$p/smaps_rollup")
erros("depois de reiniciar")

# ================================================================ 5. troca automática com a 0.6
vm("timedatectl | head -5; grep -E 'LookAndFeel' ~/.config/kdeglobals")
vm("systemd-run --user --wait --pipe --collect -q -p ExitType=cgroup bash -c 'QT_QPA_PLATFORM=wayland timeout 20 serraos-aparencia --tema auto'")
vm("sudo timedatectl set-ntp false; sudo systemctl stop systemd-timesyncd 2>/dev/null; sudo timedatectl set-time '2026-12-24 13:00:00'; date")
time.sleep(25)
e1 = estilo(); foto("automatico-1-13h", 1)
vm("sudo timedatectl set-time '2026-12-24 18:40:00'; date")
time.sleep(25)
vm("date"); log("18:40:", estilo())
vm("sudo timedatectl set-time '2026-12-24 21:00:00'; date")
time.sleep(40)
e2 = estilo(); foto("automatico-2-21h", 1)
confere("troca automática com a 0.6: claro de dia, escuro à noite, com o estilo da Dock junto",
        e1 == ["serraos-dock-claro", "org.serraos.claro"] and e2 == ["serraos-dock-escuro", "org.serraos.escuro"], f"{e1} {e2}")
vm(f"sudo date -s @{int(time.time())}; sudo timedatectl set-ntp true; sleep 3; date")
tema("escuro")

# ================================================================ 6. volta à base 0.5.12
r = pg("voltar-base")[1]
time.sleep(12)
confere("volta: usa os pacotes guardados", "base-0.5/pacotes/*.zst" in r or "releases/download/repo" in r, r)
vm("ls ~/.local/share/serraos-pure-glass/base-0.5/pacotes")
vm("yes | sudo pacman -U ~/.local/share/serraos-pure-glass/base-0.5/pacotes/*.zst 2>&1 | tail -n 8", 200)
r = vm("pacman -Q serraos-pure-glass serraos-visual")[1]
base_ok = "0.5.12" in r and "0.7.1" in r
confere("volta: pacotes da base", base_ok, r)
ui("systemctl --user restart plasma-plasmashell.service", mostra=False)
time.sleep(12)
r = vm(f"grep -v -E {FORA} {APP} | diff ~/base.txt -")[1]
confere("volta: painéis da base", r == "", r)
confere("volta: chave do plasmarc ausente e estilo do Breeze", chave() == "ausente" and estilo() == ["breeze-dark", "org.serraos.escuro"], f"{chave()} {estilo()}")
foto("base-de-volta", 1)
tema("claro"); a = estilo(); tema("escuro"); b = estilo()
confere("volta: o tema troca o estilo do Breeze", a[0] == "default" and b[0] == "breeze-dark", f"{a} {b}")

# ================================================================ 7. da base, sem a prova, para a 0.6
vm(f"sudo pacman -U --noconfirm {DEFINITIVOS} 2>&1 | tail -n 4", 300)
r = pg("consolidar")[1]
time.sleep(14)
confere("direto da base: consolidar", "0.6 consolidado" in r)
abrir_grupo()
abrir("konsole")
time.sleep(6)
for n, g in (("Fotos-da-serra", "200, 200, 900, 600"), ("Projetos", "260, 260, 900, 600"), ("konsole", "1300, 200, 900, 600")):
    janela(n, f"w.frameGeometry = Qt.rect({g});")
fixar()
cenas("direto")
comparar("prova", "direto", tempo=False)

# ================================================================ 8. do zero (instalação nova)
pg("desativar")
time.sleep(12)
foto("sem-pure-glass", 1)
confere("sem o Pure Glass, painéis padrão", "org.serraos.lancador" not in vm(f"grep plugin= {APP}")[1])
r = pg("ativar")[1]
time.sleep(14)
confere("do zero: ativar", "Pure Glass ativo" in r)
fixar()
cenas("do-zero")
comparar("prova", "do-zero", tempo=False)
erros("no fim")
fim()
