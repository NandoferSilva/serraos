#!/usr/bin/env python3
"""0.7 r5: comandos Bluetooth, retrato e série de memória da prova 0.7, na VM descartável. O BlueZ é de
faz de conta (bluez_falso.py); o do PC só se testa no PC."""
from base import *
import urllib.request


def linhas(desde=0): return diario()[desde:]


def medidas():
    n = len([x for x in diario() if "medidas ·" in x]); prova("medir")
    for _ in range(10):
        d = [x for x in diario() if "medidas ·" in x]
        if len(d) > n: break
        time.sleep(0.3)
    r = {}
    for p in d[-1].split("medidas · ")[1].split(" | "):
        k, v = p.rsplit("=", 1); r[k] = [int(q) if q.lstrip("-").isdigit() else q for q in v.split(",")]
    return r


def acha(parte, m=None):
    m = m or medidas()
    k = next((k for k in m if k.startswith(parte) and k not in ("cartão", "botão")), None)
    return (X + m[k][0], Y + m[k][1]) if k else None


def aciona(parte, vezes=1):
    a = acha(parte)
    if not a: log("sem controle:", parte); return False
    mover(*a); time.sleep(0.3)
    for _ in range(vezes):
        for d in (True, False):
            qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}}); time.sleep(0.05)
    return True


def falso(): return vm("grep FALSO /tmp/bluez.log", mostra=False)[1].splitlines()
def teste(m, s, *a): vm(f"sudo busctl call org.bluez /teste org.serra.Teste {m} {s} {' '.join(a)}", mostra=False); time.sleep(1)
def bt():
    d = [x for x in diario() if "sinal de" in x]
    return d[-1].split("bluetooth ")[1].split(" ·")[0] if d else ""
def ajuda(parte, desde): return [x for x in linhas(desde) if parte in x]


def pagina():
    fechar_painel(); abrir_painel(); aciona("Bluetooth"); time.sleep(1.2)


preparar(); som(); papel(MANTIQUEIRA); fixar()
vm("sudo pacman -Sy --noconfirm --needed kwrite python-dbus python-gobject 2>&1 | tail -n 1", 300)
GEO = 'print("GEO: " + workspace.windowList().filter(w => w.dock).map(w => JSON.stringify(w.frameGeometry)).sort().join(" "));'
def geometria():
    script_kwin(GEO); return vm("journalctl --user -b --no-pager -o cat | grep GEO: | tail -n 1", mostra=False)[1]
geo0 = geometria()
parado(); foto("00-antes", 1)
vm(f"cp {APP} ~/antes-appletsrc; cp ~/.config/plasmashellrc ~/antes-plasmashellrc; cp ~/.config/plasmanotifyrc ~/antes-plasmanotifyrc 2>/dev/null; ls -A ~/.config ~/.local/share > ~/antes-ls")

# ================================================================ 1. antes de ativar
log("######## 1. antes de ativar")
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 2", 300)
r0 = ui("serraos-prova-07 retrato")[1]
confere("retrato sem a prova", "Geometry" in r0 and "Brightness control" in r0 and "prova desligada" in r0 and "Memória do Plasma" in r0 and "wpctl" not in r0 and "erro" not in r0.lower(), r0)
r = ui("SERRAOS_MINUTO=4 serraos-prova-07 memoria", 200)[1]
confere("série de memória sem a prova", r.count(" MB") == 12 and "Série terminada" in r, r)
time.sleep(8); confere("a série não mexeu nos painéis", geometria() == geo0, "")

# ================================================================ 2. ativar sem Bluetooth, e ele chegar depois
log("######## 2. Bluetooth")
r = prova("ativar")[1]; time.sleep(15); confere("prova ativada", "Prova 0.7 ativa" in r, r)
abrir_painel(); time.sleep(0.6); foto("01-sem-bluetooth", 0.2); confere("sem adaptador: sem o bloco", acha("Bluetooth") is None, bt()); fechar_painel()
open("papeis/bluez_falso.py", "w").write(open("tests/r07-5/bluez_falso.py").read())
vm("sudo systemctl mask --now bluetooth 2>&1 | tail -n1; curl -fsSo bluez_falso.py http://10.0.2.2:8099/bluez_falso.py; sudo systemd-run --unit=bluez-falso --collect -p StandardOutput=file:/tmp/bluez.log -p StandardError=file:/tmp/bluez.log python3 /home/teste/bluez_falso.py; sleep 4; cat /tmp/bluez.log; ls -l /dev/rfkill; getfacl /dev/rfkill | grep teste; busctl --system tree --list org.bluez")
n0 = len(falso())
mover(2490, 24); time.sleep(0.2); mover(*BOTAO); time.sleep(0.3); mover(2512, 22); time.sleep(2); foto("01-dica", 0)
abrir_painel(); time.sleep(0.8); parado(); foto("02-principal", 0.3); m = medidas()
confere("o adaptador chegou: bloco com 1 conectado", bt() == "ligado (1)" and m["cartão"][1] == 396, f"{bt()} · {m['cartão']}")
for _ in range(3): fechar_painel(); pagina()
parado(); foto("03-bluetooth", 0.4); m = medidas()
confere("abrir e fechar não manda nada", falso()[n0:] == [], falso()[n0:])
confere("detalhes: rádio, três aparelhos na ordem do nome, adicionar", [k for k in m if k not in ("cartão", "botão", "Voltar", "Fechar")] == ["Bluetooth", "Controle de teste, Conectar", "Fone de teste, Conectar", "Mouse de teste, Desconectar", "Adicionar dispositivo"], m)
r = ui("serraos-prova-07 retrato")[1]
confere("retrato com Bluetooth, sem nomes", "3 pareados, 1 conectados" in r and "de teste" not in r and "Rádio Bluetooth ligado: true" in r, r)

n, f0 = len(linhas()), len(falso())
aciona("Controle", 2); time.sleep(0.7); parado(); foto("04-conectando", 0); time.sleep(3.5); foto("05-conectado", 0.2)
confere("conectar: clique duplo, um pedido, confirmado, bateria", [x for x in falso()[f0:]] == ["FALSO Connect Controle de teste"] and ajuda("conectando · confirmado", n) and bt() == "ligado (2)", f"{falso()[f0:]} · {ajuda('aparelho ·', n)} · {bt()}")
n = len(linhas()); aciona("Controle"); time.sleep(2.5)
confere("desconectar: confirmado", ajuda("desconectando · confirmado", n) and bt() == "ligado (1)", f"{ajuda('aparelho ·', n)} · {bt()}")
teste("Conectado", "ib", "0", "true"); a = bt(); k1 = acha("Controle de teste, Desconectar"); teste("Conectado", "ib", "0", "false"); k2 = acha("Controle de teste, Conectar")
confere("mudança por fora: a Central acompanha", a == "ligado (2)" and bt() == "ligado (1)" and k1 and k2, f"{a} → {bt()}")
n = len(linhas()); aciona("Fone"); time.sleep(4.2); parado(); foto("06-falha", 0.2)
confere("falha: avisa e continua desconectado", ajuda("conectando · erro", n) and bt() == "ligado (1)" and acha("Fone de teste, Conectar"), ajuda("aparelho ·", n))
teste("Conectado", "ib", "1", "true"); parado(); foto("07-falha-resolvida", 0.2); confere("conectou por fora depois da falha", acha("Fone de teste, Desconectar") is not None, bt()); teste("Conectado", "ib", "1", "false")
# teclado
pagina(); f0 = len(falso()); n = len(linhas())
for _ in range(4): teclas("tab")
foto("08-foco", 0.2); segurar("ret", 1.2); time.sleep(3.5); a = falso()[f0:]; foto("09-foco-depois", 0.2); teclas("ret"); time.sleep(2.2)
confere("teclado: Enter segurado é um pedido, e o foco fica na linha", len(a) == 1 and len(falso()[f0:]) == 2 and falso()[f0:][0].split()[-3:] == falso()[f0:][1].split()[-3:], falso()[f0:])

# rádio
pagina(); n = len(linhas()); aciona("Bluetooth"); time.sleep(0.25); foto("10-desativando", 0); time.sleep(2.5); parado(); foto("11-desligado", 0.2)
confere("rádio desligado, confirmado", ajuda("desligando · confirmado", n) and bt() == "desligado (0)", f"{ajuda('bluetooth ·', n)} · {falso()[-4:]}");
n = len(linhas()); aciona("Bluetooth"); time.sleep(3)
confere("rádio ligado de novo, confirmado", ajuda("ligando · confirmado", n) and bt().startswith("ligado"), f"{ajuda('bluetooth ·', n)} · {falso()[-5:]}")
teste("Radio", "b", "false"); a = bt(); teste("Radio", "b", "true"); confere("rádio mudado por fora: a Central acompanha", a.startswith("desligado") and bt().startswith("ligado"), f"{a} → {bt()}")
# o bloqueio do sistema (rfkill) não dá para ensaiar aqui: o kernel do SerraOS não traz o hci_vhci
teste("Modo", "ss", "radio", "surdo"); n = len(linhas());
teste("Radio", "b", "false"); pagina(); aciona("Bluetooth"); time.sleep(9.5); parado(); foto("12-radio-falha", 0.2)
confere("rádio que não responde: diz que não conseguiu, sem supor", ajuda("ligando · sem confirmação", n) and bt().startswith("desligado"), ajuda("bluetooth ·", n))
teste("Radio", "b", "true"); teste("Modo", "ss", "radio", "normal"); parado(); foto("13-radio-voltou", 0.2)

# assistente
pagina(); aciona("Adicionar"); time.sleep(5); s = ativa("assistente"); foto("14-assistente", 0.2)
confere("Adicionar dispositivo: o assistente do Plasma", not aberta() and "bluedevil" in s.lower(), s); teclas("esc"); time.sleep(1); janela("bluedevil", "w.closeWindow();")
confere("nenhum pareamento criado ou removido", not any("!!" in x for x in falso()), "")

# ================================================================ 3. o resto continua: brilho com volta, volume, dica da saída
log("######## 3. o resto")
brilho(7500); abrir_painel(); time.sleep(0.8); yb, n = Y + 247, len(linhas())
mover(xv(75), yb); time.sleep(0.2)
qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}})
for v in list(range(75, 55, -2)) + list(range(55, 71, 2)): mover(xv(v), yb); time.sleep(0.03)
qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}}); time.sleep(2.5)
b = bri(); fechar_painel(); abrir_painel(); d = painel_diz()
confere("brilho: arraste com volta fica na última escolha", 66 <= b / 100 <= 72 and f"brilho {round(b / 100)}" in d, f"{b} · {d}")
clicar(xv(30), Y + 304); time.sleep(1); confere("volume segue", vol().startswith("0.3") or vol().startswith("0.29"), vol()); fechar_painel(); brilho(7500)
vm("printf 'linha\\n' > ~/rascunho.txt"); abrir("kwrite /home/teste/rascunho.txt"); time.sleep(7); digitar("a ")
abrir_painel(); aciona("Energia"); time.sleep(0.9); aciona("Encerrar"); time.sleep(3.5); teclas("esc"); parado(); mover(2490, 24); time.sleep(0.2); mover(*BOTAO); time.sleep(0.3); mover(2512, 22); time.sleep(2.2); foto("15-dica-andamento", 0); d1 = ativa("dica no andamento")
for _ in range(40):
    if any("fase pendente" in x for x in linhas(n)): break
    time.sleep(0.5)
parado(); mover(2490, 24); time.sleep(0.2); mover(*BOTAO); time.sleep(0.3); mover(2512, 22); time.sleep(2.2); foto("16-dica-pendente", 0); d2 = ativa("dica pendente"); confere("dica do botão aparece", "dicas: 0" not in d1 and "dicas: 0" not in d2, f"{d1} · {d2}")
clicar(*BOTAO); time.sleep(1.2); aciona("Cancelar saída"); time.sleep(2); confere("cancelamento da saída segue", any("fase cancelada" in x for x in linhas(n)), linhas(n)[-3:]); aciona("Concluir"); time.sleep(1)
janela("rascunho", "workspace.activeWindow = w;"); teclas("ctrl+s"); time.sleep(1); teclas("alt+f4")

# o BlueZ some com o painel aberto
pagina(); vm("sudo systemctl stop bluez-falso; sleep 2"); foto("17-bluez-saiu", 0.2); fechar_painel(); abrir_painel(); m = medidas()
confere("o BlueZ saiu: a Central continua, sem o bloco", acha("Bluetooth", m) is None and "Bloquear" in m, bt()); fechar_painel()

# cenários para as capturas
for t in ("escuro", "claro"):
    tema(t)
    for c in ("bt-varios", "bt-pedidos"):
        prova("cenario", c); time.sleep(0.6); pagina(); parado(); foto(f"sim-{t}-{c}", 0.6)
        if c == "bt-varios": fechar_painel(); abrir_painel(); parado(); foto(f"sim-{t}-principal", 0.6)
        fechar_painel()
tema("escuro"); prova("cenario", "real"); time.sleep(1)

# ================================================================ 4. diário, série com a prova e volta
r = ui("SERRAOS_MINUTO=4 serraos-prova-07 memoria", 200)[1]
confere("série de memória com a prova", r.count(" MB") == 12 and "prova ativa" in r, r); time.sleep(10)
r = ui("serraos-prova-07 retrato")[1]; confere("retrato com os pedidos", "Últimos pedidos" in r and "conectando · confirmado" in r and "de teste" not in r, r)
s = vm("journalctl --user -b --no-pager -o cat | grep -i -E 'serraos' | grep -i -E 'error|TypeError|ReferenceError|Binding loop|Cannot|Unable|unavailable|not a type' | grep -v 'símbolo ' | sort | uniq -c | sort -rn | head -20")[1]
confere("sem erros no diário", s == "", s)
abrir_painel(); fechar_painel(); vm("wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.40", mostra=False)
prova("desativar"); time.sleep(15); fixar()
r = vm(f"grep -v -E {FORA} ~/antes-appletsrc > /tmp/a; grep -v -E {FORA} {APP} | diff /tmp/a -; diff ~/antes-plasmashellrc ~/.config/plasmashellrc; diff ~/antes-plasmanotifyrc ~/.config/plasmanotifyrc")[1]
confere("volta: painéis e preferências iguais", r == "", r)
g = geometria(); brilho(10000); confere("volta: geometria igual", g == geo0, f"{geo0}\n{g}")
r1 = ui("serraos-prova-07 retrato")[1]; p = lambda t: [x for x in t.splitlines() if x.startswith("Painéis")]
confere("volta: o retrato mostra os mesmos painéis", p(r0) == p(r1), f"{p(r0)} {p(r1)}")
r = vm("sudo pacman -Rns --noconfirm serraos-prova-07 2>&1 | tail -n 2; ls -A ~/.config ~/.local/share | diff ~/antes-ls -; ls ~; pacman -Q serraos-pure-glass serraos-visual; systemctl --user is-active plasma-plasmashell")[1]
confere("pacote removido, base no lugar", "serraos-prova-07rc" not in r and "active" in r, r)
parado(); foto("18-depois", 1)
d = ImageChops.difference(abrir_img("00-antes"), abrir_img("18-depois")).convert("L").point(lambda v: 255 * (v > 12)); log("tela antes × depois, área diferente:", d.getbbox())
fim()
