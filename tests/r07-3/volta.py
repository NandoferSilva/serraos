#!/usr/bin/env python3
"""r3, complemento: volta à base comparada em imagem, memória do Plasma com e sem a prova, e suspensão."""
from base import *


def mem(rotulo):
    log("MEM", rotulo, vm("p=$(pgrep -xo plasmashell); awk '/^(Pss|Pss_Anon):/{printf \"%s %d MB  \", $1, $2/1024}' /proc/$p/smaps_rollup", mostra=False)[1])


preparar(); som(); papel(MANTIQUEIRA); fixar()
vm("sudo pacman -Sy --noconfirm --needed kwrite 2>&1 | tail -n 1")
parado(); foto("20-antes", 1)
vm(f"cp {APP} ~/antes-appletsrc; cp ~/.config/plasmashellrc ~/antes-plasmashellrc")
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 1", 300)
prova("ativar"); time.sleep(15)
abrir_painel(); arrastar(xv(40), Y_VOLUME, xv(70), Y_VOLUME); arrastar(xv(70), Y_VOLUME, xv(40), Y_VOLUME); clicar(*NP); time.sleep(1.5); clicar(*NP); time.sleep(1.5)
clicar(*ENERGIA); time.sleep(1); fechar_painel()
vm("wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.40", mostra=False)
prova("desativar"); time.sleep(15); fixar(); parado(); foto("21-depois-de-desativar", 1)
d = ImageChops.difference(abrir_img("20-antes"), abrir_img("21-depois-de-desativar")).convert("L").point(lambda v: 255 * (v > 12))
n, x = igual("20-antes", "21-depois-de-desativar", (0, 0, L, A))
confere("volta: a tela inteira fica igual à de antes", n == 0, f"{x} · área {d.getbbox()}")
r = vm(f"grep -v -E {FORA} ~/antes-appletsrc > /tmp/a; grep -v -E {FORA} {APP} | diff /tmp/a -; diff ~/antes-plasmashellrc ~/.config/plasmashellrc")[1]
confere("volta: painéis iguais", r == "", r)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "copia.py")).read())


def rodada(rotulo):
    mem(f"{rotulo}: início")
    for k in (1, 2):
        copiar(); time.sleep(5); clicar(2241, 20); time.sleep(2); teclas("esc"); parado(); esperar_copia(); time.sleep(3)
        mem(f"{rotulo}: cópia {k} com a janela nativa")
    for k in (1, 2):
        ui("notify-send -a Teste Aviso 'Aviso de teste'", mostra=False); time.sleep(8)
    mem(f"{rotulo}: dois avisos")
    for k in range(3):
        time.sleep(60); mem(f"{rotulo}: parado {k + 1} min")


rodada("sem a prova")
prova("ativar"); time.sleep(15)
rodada("com a prova")
for _ in range(20):
    clicar(*BOTAO); time.sleep(0.5); clicar(*BOTAO); time.sleep(0.5)
mem("com a prova: mais 20 aberturas")
b0 = boot()
energia(); foto("22-energia", 0.3); clicar(*ACAO["suspender"]); time.sleep(12)
q = estado_qemu(); log("QEMU:", q)
if q == "suspended":
    qmp({"execute": "system_wakeup"}); t = espera_vm(90); time.sleep(6)
    a = bloqueada()
    if a:
        teclas("shift"); time.sleep(2); digitar(SENHA); teclas("ret"); time.sleep(4)
    abrir_painel(); foto("23-depois-de-suspender", 0.5)
    confere("Suspender: dormiu, voltou, pediu senha e a Central abre", a and boot() == b0 and not bloqueada() and aberta(), f"{t} s")
    vm("journalctl -b -k --no-pager -o cat | grep 'PM: suspend'")
else:
    confere("Suspender", False, q)
fim()
