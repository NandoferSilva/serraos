#!/usr/bin/env python3
"""r11, diagnóstico: quem publica o ícone de pessoa e quem fica com o foco no Esc (base e 0.4.4)."""
from comum import *

preparar()
QUEM = r'''cat > /tmp/q.py <<'P'
import configparser
c=configparser.RawConfigParser(strict=False,interpolation=None);c.optionxform=str
c.read("/home/teste/.config/plasma-org.kde.plasma.desktop-appletsrc",encoding="utf-8")
for s in c.sections():
    if c.has_option(s,"plugin"): print(s, c.get(s,"plugin"))
    if c.has_option(s,"extraItems"): print("extraItems",c.get(s,"extraItems"))
P
python3 /tmp/q.py; grep -rl "im-user" /usr/share/plasma /usr/lib/qt6 /usr/bin /usr/lib/*.so* 2>/dev/null | head -20'''
vm(QUEM)
for b in ("base",):
    ui("""dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript 'string:for (var p of panels()) for (var i of p.widgetIds) { var w=p.widgetById(i); if (w.type=="org.kde.plasma.icontasks") { w.currentConfigGroup=["General"]; print("antes "+w.readConfig("groupedTaskVisualization")); w.writeConfig("groupedTaskVisualization",1); } }'""")


def esc(rotulo, n):
    parado()
    foco_dock(n)
    foto(f"{rotulo}-1-foco", 0.4)
    ativa("antes do Enter")
    teclas("ret")
    foto(f"{rotulo}-2-aberto", 2)
    ativa("com o seletor aberto")
    teclas("esc")
    foto(f"{rotulo}-3-esc", 1.5)
    ativa("depois do 1º Esc")
    teclas("esc")
    foto(f"{rotulo}-4-esc2", 1.5)
    ativa("depois do 2º Esc")
    mover(1280, 760); mover(1280, 700)
    foto(f"{rotulo}-5-ponteiro", 2.5)
    # Enter de novo, sem Esc: o seletor é um liga/desliga
    foco_dock(n)
    teclas("ret")
    time.sleep(2)
    teclas("ret")
    foto(f"{rotulo}-6-enter-enter", 1.5)
    ativa("Enter, Enter")
    teclas("esc")
    time.sleep(1)


abrir_grupo()
esc("base", 1)
esc("base-n2", 2)
prova("ativar")
time.sleep(14)
prova("tarefas", "indicadores")
time.sleep(5)
esc("prova", 1)
# quem é a pessoa: dica do ícone e janela que ele abre
for i, x in enumerate((2311, 2345)):
    mover(x, 20)
    foto(f"dica-{i}", 2.5)
clicar(2345, 20)
foto("pessoa-clique", 2)
teclas("esc")
vm("busctl --user list | grep -i -E 'notifier|plasma|kde' | head -60")
fim()
