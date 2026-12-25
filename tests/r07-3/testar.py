#!/usr/bin/env python3
"""0.7 r3 · etapa 2: Central de Controle com os comandos, na VM descartável (refeita a cada ensaio).
As capturas com "sim-" usam dados de teste; as outras, o sistema da VM."""
from base import *

preparar()
som()
papel(MANTIQUEIRA)
fixar()
abrir_grupo()
abrir("konsole")
time.sleep(6)
for n, g in (("Fotos-da-serra", "200, 200, 900, 600"), ("Projetos", "260, 260, 900, 600"), ("konsole", "1200, 500, 900, 600")):
    janela(n, f"w.frameGeometry = {G(g)};")
janela("Fotos-da-serra", "workspace.activeWindow = w;")
vm("sudo pacman -Sy --noconfirm --needed kwrite 2>&1 | tail -n 3; pacman -Q kwrite kde-cli-tools; cat /sys/power/state /sys/power/mem_sleep")
brilho(10000)
parado()
GEO = 'print("GEO: " + workspace.windowList().filter(w => w.dock).map(w => JSON.stringify(w.frameGeometry)).sort().join(" "));'
def geometria():
    script_kwin(GEO)
    return vm("journalctl --user -b --no-pager -o cat | grep GEO: | tail -n 1", mostra=False)[1]
foto("00-antes")
geo0 = geometria()
vm(f"cp {APP} ~/antes-appletsrc; cp ~/.config/plasmashellrc ~/antes-plasmashellrc; cp ~/.config/plasmanotifyrc ~/antes-plasmanotifyrc 2>/dev/null; cp ~/.config/ksmserverrc ~/antes-ksmserverrc 2>/dev/null; ls -A ~/.config ~/.local/share > ~/antes-ls")
custo("sem a prova")


def mem(rotulo):
    log("MEM", rotulo, vm("p=$(pgrep -xo plasmashell); awk '/^(Pss|Pss_Anon):/{printf \"%s %d MB  \", $1, $2/1024}' /proc/$p/smaps_rollup", mostra=False)[1])



vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 3", 300)
r = prova("ativar")[1]
time.sleep(15)
confere("prova ativada", "Prova 0.7 ativa" in r, r)
janela("Fotos-da-serra", "workspace.activeWindow = w;")
vm("journalctl --user -b --no-pager -o cat | grep -E 'serraos-controle|org.serraos.controle' | tail -n 12")

# ================================================================ 1. volume
mem("depois de: prova ativada")
o0 = len(ordens())
for _ in range(5):
    abrir_painel(); fechar_painel()
confere("abrir e fechar cinco vezes não escreve nada", len(ordens()) == o0 and vol() == "0.40" and bri() == 10000, f"{vol()} · {bri()}")
abrir_painel()
foto("01-tela-real", 1)
arrastar(xv(40), Y_VOLUME, xv(70), Y_VOLUME); time.sleep(1)
confere("volume pelo mouse: 70%", vol() == "0.70", f"{vol()} · {ordens()[-1:]}")
teclas("left", "left"); time.sleep(1)
confere("volume pelas setas: 60%", vol() == "0.60", vol())
segurar("right", 1.2); time.sleep(1)
v = vol()
confere("seta segurada sobe e para em no máximo 100%", 0.65 <= float(v) <= 1.0, f"{v} · {ordens()[-1:]}")
vm("wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.30", mostra=False); time.sleep(1)
confere("volume mudado por fora aparece", "volume 30" in painel_diz(), painel_diz())
clicar(*MUDO); time.sleep(0.8)
a = vol(); foto("02-mudo", 0.2)
clicar(*MUDO); time.sleep(0.8)
b = vol()
confere("mudo e volume independentes", a == "0.30 [MUTED]" and b == "0.30", f"{a} → {b}")
vm("wpctl set-volume @DEFAULT_AUDIO_SINK@ 1.25", mostra=False); time.sleep(1)
clicar(xv(100), Y_VOLUME); time.sleep(0.5)
clicar(*MUDO); time.sleep(0.6); clicar(*MUDO); time.sleep(0.6)
fechar_painel(); abrir_painel()
foto("02-volume-125", 0.5)
confere("125%: clicar no cursor, silenciar, tirar do mudo, fechar e abrir não reduz", vol() == "1.25", vol())
vm("wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.40; pactl set-default-sink serra2", mostra=False); time.sleep(1.5)
confere("troca da saída padrão aparece", "volume 55" in painel_diz(), painel_diz())
arrastar(xv(55), Y_VOLUME, xv(25), Y_VOLUME); time.sleep(1)
r = vm("pactl get-sink-volume serra; pactl get-sink-volume serra2", mostra=False)[1]
confere("só a saída padrão muda", re.findall(r"(\d+)%", r)[0] == "40" and re.findall(r"(\d+)%", r)[2] == "25", " ".join(re.findall(r"\d+%", r)))
vm("pactl set-default-sink serra", mostra=False); time.sleep(1.5)

# ================================================================ 2. brilho
mem("depois de: volume")
arrastar(xv(100), Y_BRILHO, xv(20), Y_BRILHO)
time.sleep(1)
confere("brilho pelo mouse: 20%", abs(bri() - 2000) <= 100, f"{bri()} · {ordens()[-1:]}")
n0 = len([x for x in diario() if "sinal de brilho" in x])
# vai e volta rápido, sem parar no meio
mover(xv(20), Y_BRILHO); time.sleep(0.2)
qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}})
for alvo in (90, 30, 95, 40, 80):
    for k in range(4):
        mover(xv(alvo - 3 + k), Y_BRILHO); time.sleep(0.02)
mover(xv(80), Y_BRILHO)
qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}})
for k in range(4):
    foto(f"03-brilho-{k}", 0.1)
time.sleep(1.5)
b1 = bri()
foto("03-brilho-9", 0.1)
cx = (X, Y + 150, X + 374, Y + 200)


def cursor(n):
    """posição do cursor da régua do brilho: a faixa mais clara do trilho (a VM escurece a tela inteira por software)"""
    g = abrir_img(n).convert("L").crop((X + 26, Y_BRILHO + 5, X + 348, Y_BRILHO + 6))
    px = list(g.getdata()); m = max(px)
    c = [i for i, v in enumerate(px) if v > m * 0.96]
    return round(sum(c) / len(c)) if c else -1


saltos = [cursor(f"03-brilho-{k}") for k in (0, 1, 2, 3, 9)]
confere("arraste rápido: termina em 80%, assenta e não volta", abs(b1 - 8000) <= 100 and max(saltos[1:]) - min(saltos[1:]) <= 1, f"{b1} · cursor {saltos} · {ordens()[-1:]}")
teclas("left", "left"); time.sleep(1.2)
confere("brilho pelas setas: 70%", abs(bri() - (b1 - 1000)) <= 60, bri())
brilho(6000)
confere("brilho mudado por fora aparece", "brilho 60" in painel_diz(), painel_diz())
foto("03-brilho-60", 0.3)
brilho(10000)
fechar_painel()

# ================================================================ 3. Não perturbe
mem("depois de: brilho")
pref0 = vm("cat ~/.config/plasmanotifyrc 2>/dev/null", mostra=False)[1]
parado()
foto("04-np-0-antes", 0.5)
abrir_painel()
clicar(*NP); time.sleep(1.5)
a = np(); foto("04-np-1-ligado-pela-central", 0.2)
fechar_painel(); parado(); foto("04-np-2-ligado-fechada", 0.5)
confere("Não perturbe: a Central liga", a and np(), painel_diz())
clicar(*SINO, botao="middle"); time.sleep(3.5)
confere("Não perturbe: a bandeja desliga", not np() and "não perturbe não" in painel_diz(), painel_diz())
abrir_painel()
nao_perturbe()
a = np(); foto("04-np-3-ligado-pelo-plasma-aberta", 0.2)
clicar(*NP); time.sleep(1.5)
confere("Não perturbe: o Plasma liga e a Central desliga", a and not np(), painel_diz())
for _ in range(2):
    clicar(*NP); time.sleep(0.05)
time.sleep(1.5)
log("dois cliques seguidos na chave:", np(), ordens()[-2:])
if np():
    clicar(*NP); time.sleep(1.5)
fechar_painel(); parado(); foto("04-np-4-desligado", 0.5)
confere("topo volta igual ao desligar", igual("04-np-0-antes", "04-np-4-desligado", TOPO)[0] == 0, igual("04-np-0-antes", "04-np-4-desligado", TOPO)[1])
pref1 = vm("cat ~/.config/plasmanotifyrc 2>/dev/null", mostra=False)[1]
confere("preferências de notificação iguais", pref0 == pref1, f"antes:\n{pref0}\ndepois:\n{pref1}")
# automático, pedido por um programa
abrir("kde-inhibit --notifications sleep 45")
time.sleep(3)
abrir_painel(); mover(X + 100, Y + 15)
foto("05-automatico", 0.8)
mover(X + 240, Y + 96); foto("05-automatico-dica-ponteiro", 1.4)
mover(1280, 700); fechar_painel(); abrir_painel(); mover(X + 100, Y + 15)
teclas("tab", "tab", "tab"); foto("05-automatico-dica-teclado", 1.2)
for t in ("claro",):
    tema(t); foto("05-automatico-claro-aberta", 1)
    confere("troca de tema com a Central aberta: continua aberta", aberta(), ultima())
a = np(); clicar(*NP); time.sleep(1.5)
confere("automático: a Central atende o desligar, como o Plasma", a and not np(), painel_diz())
fechar_painel(); tema("escuro")
vm("pkill -f 'sleep 45'", mostra=False); time.sleep(2)

# ================================================================ 4. transferência
mem("depois de: não perturbe e tema")
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "copia.py")).read())
SINO2 = (2241, 20)          # um lugar à esquerda: o símbolo da área de transferência entrou na bandeja
CIRCULO = (2221, 3, 2261, 37)
CANCELAR = (2508, 216)     # "Cancelar" na janela nativa, com a cópia anterior ainda na lista
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel(); parado()
foto("06-transf-1-np-antes", 0.5)
copiar(); foto("06-transf-2-durante", 6); log("cópia:", copiado())
confere("durante a cópia o Plasma põe o progresso no lugar do círculo", igual("06-transf-1-np-antes", "06-transf-2-durante", CIRCULO)[0] > 0, igual("06-transf-1-np-antes", "06-transf-2-durante", CIRCULO)[1])
abrir_painel(); foto("06-transf-3-durante-central", 0.8)
confere("durante a cópia: Não perturbe segue ativo e a chave ligada", np() and "não perturbe sim" in painel_diz(), painel_diz())
fechar_painel()
mover(*SINO2); foto("06-transf-4-dica", 2)
clicar(*SINO2); time.sleep(2); mover(1280, 1000); foto("06-transf-5-janela-nativa", 0.8)
teclas("esc"); time.sleep(1); parado()
log("terminou:", esperar_copia()); time.sleep(5); foto("06-transf-6-depois", 0)
confere("ao terminar, o círculo volta", np() and igual("06-transf-1-np-antes", "06-transf-6-depois", CIRCULO)[0] == 0, igual("06-transf-1-np-antes", "06-transf-6-depois", CIRCULO)[1])
# cancelar pela janela nativa
copiar(); time.sleep(6)
clicar(*SINO2); time.sleep(2); foto("07-cancelar-1-janela-nativa", 0.3)
clicar(*CANCELAR); time.sleep(1.5); foto("07-cancelar-2-clique", 0.3)
teclas("esc"); time.sleep(4); parado(); foto("07-cancelar-3-depois", 0.5)
a = copiado(); time.sleep(4); b = copiado()
confere("cancelada pela janela nativa: a cópia para e o círculo volta", a == b and a[0] < 290 and np() and igual("06-transf-1-np-antes", "07-cancelar-3-depois", CIRCULO)[0] == 0, f"{a} {b} · {igual('06-transf-1-np-antes', '07-cancelar-3-depois', CIRCULO)[1]}")
# desligar o modo durante a cópia
copiar(); time.sleep(6)
abrir_painel(); clicar(*NP); time.sleep(1.5)
foto("08-desligar-1-durante", 0.2)
confere("desligado durante a cópia", not np() and "não perturbe não" in painel_diz(), painel_diz())
fechar_painel(); parado(); foto("08-desligar-2-durante-fechada", 0.3)
log("terminou:", esperar_copia()); time.sleep(5); foto("08-desligar-3-depois", 0)
confere("terminada com o modo desligado: o círculo não reaparece", igual("06-transf-1-np-antes", "08-desligar-3-depois", CIRCULO)[0] > 0 and not np(), "")
janela("lento", "w.closeWindow();"); janela("copias", "w.closeWindow();"); time.sleep(1.5)
vm("sudo umount /mnt/lento; sudo losetup -D; rm -rf ~/copias; sudo rm -f /var/tmp/lento.img; qdbus6 org.kde.klipper /klipper clearClipboardHistory", mostra=False)

# ================================================================ 5. rede: acesso à gestão nativa
mem("depois de: cópias e janela nativa")
abrir_painel(); clicar(X + 90, Y + 96); foto("09-rede", 1)
clicar(X + 187, Y + 236); time.sleep(8)
s = ativa("ajustes de rede"); foto("09-rede-ajustes", 0.5)
confere("Configurações de rede abre a gestão do Plasma e a Central fecha", "systemsettings" in s.lower() and not aberta(), s)
vm("pkill systemsettings", mostra=False); time.sleep(2)

# ================================================================ 6. energia: proteção, impedimento
mem("depois de: rede")
janela("Fotos-da-serra", "workspace.activeWindow = w;")
n0 = len(ordens())
fechar_painel(); abrir_painel(); teclas("shift+tab"); segurar("ret", 2.0); teclas("ret", "spc"); time.sleep(0.5)
foto("10-energia", 0.4)
confere("Enter segurado e repetido na Energia não escolhe", len(ordens()) == n0 and aberta(), ordens()[n0:])
teclas("tab", "tab", "tab"); foto("10-energia-foco", 0.4)
teclas("esc"); time.sleep(0.4)
confere("Esc volta à principal", aberta(), ultima())
fechar_painel()
prova("cenario", "minimo"); time.sleep(1)
abrir_painel(); mover(X + 300, Y + 172); time.sleep(0.4)
for _ in range(2):
    for d in (True, False):
        qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}}); time.sleep(0.05)
time.sleep(1); foto("sim-duplo-clique", 0.2)
r = [x for x in diario() if "simulação, sem comando" in x]
confere("clique duplo em Energia não atravessa para a ação de baixo", not r, r[-1:])
time.sleep(0.5); clicar(*ACAO["desligar"]); time.sleep(1)
r = [x for x in diario() if "simulação, sem comando" in x]
confere("com dados de teste, a ação só avisa", len(r) == 1 and len(ordens()) == n0 and "teste" in vm("whoami", mostra=False)[1], r[-1:])
prova("cenario", "real"); time.sleep(1); fechar_painel()
vm("sudo systemd-run -q --unit=impede systemd-inhibit --what=shutdown:sleep --mode=block --who='Teste de atualização' --why=ensaio sleep 600; sleep 2; systemd-inhibit --list --no-pager")
energia(); foto("11-impedido", 0.4)
clicar(*ACAO["desligar"]); time.sleep(1)
confere("impedimento real: a ação não sai e a Central segue aberta", len(ordens()) == n0 and aberta(), ordens()[n0:])
vm("sudo systemctl stop impede", mostra=False); time.sleep(2)
foto("11-impedimento-acabou", 0.3)
confere("fim do impedimento aparece por sinal", any("impedimentos · desligar não" in x for x in diario()[-4:]), diario()[-1:])
fechar_painel()

# ================================================================ 7. bloquear
mem("depois de: energia e cenários")
abrir_painel(); clicar(*BLOQUEAR); time.sleep(4)
a = bloqueada(); foto("12-bloqueada", 0.5)
teclas("shift"); time.sleep(2); digitar(SENHA); teclas("ret"); time.sleep(4)
confere("Bloquear e desbloquear", a and not bloqueada(), f"{a} → {bloqueada()} · {ordens()[-1:]}")
foto("12-desbloqueada", 0.5)
s = ativa("depois de desbloquear")

# ================================================================ 8. tela cheia
mem("depois de: bloqueio")
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow && w.resourceClass.indexOf('konsole') >= 0) { workspace.activeWindow = w; w.fullScreen = true; } }")
time.sleep(2)
n = conta()[0]; clicar(*BOTAO); time.sleep(1)
confere("tela cheia: a Central não abre por cima", conta()[0] == n and not aberta(), ultima())
script_kwin("for (const w of workspace.windowList()) { if (w.normalWindow && w.resourceClass.indexOf('konsole') >= 0) { w.fullScreen = false; } }")
time.sleep(1.5)

# ================================================================ 9. encerrar com documento modificado
mem("depois de: tela cheia")
vm("printf 'linha original\\n' > ~/rascunho.txt; kreadconfig6 --file ksmserverrc --group General --key confirmLogout --default padrao")
abrir("kwrite /home/teste/rascunho.txt"); time.sleep(7)
janela("rascunho", "workspace.activeWindow = w;")
digitar("alterado "); time.sleep(1)
foto("13-1-documento", 0.3)
b0 = boot()
VIVOS = "echo $(pgrep -xc plasmashell) $(pgrep -xc kwrite)"


def pedir_e_desistir(pre, desligado):
    """pede a saída, cancela a pergunta do aplicativo e desiste pela Central"""
    janela("rascunho", "workspace.activeWindow = w;")
    energia(); clicar(*ACAO["encerrar"]); time.sleep(4)
    foto(f"13-{pre}-2-pergunta", 0.3); teclas("esc"); time.sleep(1)
    abrir_painel(); clicar(*ENERGIA); time.sleep(1); foto(f"13-{pre}-3-em-andamento", 0.2)
    n = len(ordens()); clicar(X + 187, Y + 270); time.sleep(0.6)
    confere(f"{pre}: com uma saída em andamento, outra não é pedida", len(ordens()) == n, ordens()[-1:])
    time.sleep(8); foto(f"13-{pre}-4-cancelavel", 0.2)
    clicar(*ACAO["encerrar"]); time.sleep(1.5); foto(f"13-{pre}-5-cancelada", 0.2)
    ok = aberta() and ordens()[-1:] == ["sessão · cancelar"] and "terminada ou cancelada" in " ".join(diario()[-4:])
    confere(f"{pre}: Cancelar saída desfaz o pedido e a Central segue aberta", ok, diario()[-3:])
    fechar_painel()
    time.sleep(130)                      # o prazo do KWin para sair mesmo assim é de 2 minutos
    r = vm(VIVOS, mostra=False)[1]; s = ativa("dois minutos depois"); disco = vm("cat ~/rascunho.txt", mostra=False)[1]
    foto(f"13-{pre}-6-dois-minutos-depois", 0.2)
    confere(f"{pre}: dois minutos depois a sessão e o texto não salvo continuam", r == "1 1" and "rascunho.txt *" in s and disco == "linha original", f"{r} · {s} · disco {disco!r}")


pedir_e_desistir("sem-np", False)
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel()
pedir_e_desistir("com-np", True)
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel()
janela("rascunho", "workspace.activeWindow = w;"); time.sleep(0.5); teclas("ctrl+s"); time.sleep(1.5)
disco = vm("cat ~/rascunho.txt", mostra=False)[1]
confere("o texto estava intacto: salvo agora", disco.startswith("alterado linha original"), disco)

# ================================================================ 10. repouso
mem("depois de: saídas canceladas")
parado()
for r in range(3):
    abrir_painel()
    for _ in range(4):
        arrastar(xv(40), Y_VOLUME, xv(80), Y_VOLUME); arrastar(xv(80), Y_VOLUME, xv(40), Y_VOLUME)
    fechar_painel(); time.sleep(2); mem(f"volume, série {r + 1}")
for r in range(3):
    abrir_painel()
    for _ in range(4):
        arrastar(xv(100), Y_BRILHO, xv(50), Y_BRILHO); arrastar(xv(50), Y_BRILHO, xv(100), Y_BRILHO)
    fechar_painel(); time.sleep(2); mem(f"brilho, série {r + 1}")
for r in range(3):
    abrir_painel()
    for _ in range(4):
        clicar(*NP); time.sleep(1)
    fechar_painel(); time.sleep(2); mem(f"não perturbe, série {r + 1}")
for r in range(2):
    tema("claro"); tema("escuro"); mem(f"tema, série {r + 1}")
for _ in range(20):
    clicar(*BOTAO); time.sleep(0.5); clicar(*BOTAO); time.sleep(0.5)
parado()
for k in range(3):
    custo(f"com a prova, Central fechada, leitura {k + 1}")

# ================================================================ 11. sair de verdade
def voltou(rotulo):
    ok = entrar() and vm("pgrep -xc plasmashell", mostra=False)[1] == "1"; som(); ui(DESF.format("loadEffect")); fixar(); time.sleep(2)
    return ok

energia(); clicar(*ACAO["encerrar"])
for _ in range(30):
    time.sleep(2)
    if vm("systemctl --user is-active plasma-workspace.target", 15, False)[1] != "active" or vm("pgrep -c plasmashell", 15, False)[1] == "0": break
time.sleep(8); foto("14-login-depois-de-encerrar", 0.5)
fora = vm("pgrep -x plasmashell | wc -l; journalctl -b --user --no-pager -o cat | grep 'ordem · sessão' | tail -n 1", mostra=False)[1]
ok = voltou("encerrar")
confere("Encerrar sessão: saiu, sem reiniciar, e a nova sessão abre", ok and boot() == b0 and fora.startswith("0") and "encerrar" in fora, fora)
foto("14-nova-sessao", 0.5)

energia(); clicar(*ACAO["reiniciar"]); time.sleep(25)
t = espera_vm(400); b1 = boot(); time.sleep(25)
ok = voltou("reiniciar")
confere("Reiniciar: arranque novo e a prova continua ativa", ok and b1 not in ("", b0) and "ativa" in prova("estado")[1], f"{b0[:8]} → {b1[:8]}")
foto("15-depois-de-reiniciar", 0.5)

# ================================================================ 12. suspender
vm("busctl call org.freedesktop.login1 /org/freedesktop/login1 org.freedesktop.login1.Manager CanSuspend; cat /sys/power/mem_sleep")
energia(); foto("16-energia-suspender", 0.3); clicar(*ACAO["suspender"]); time.sleep(12)
q = estado_qemu(); log("estado do QEMU:", q, ordens()[-1:] if q == "running" else "")
if q == "suspended":
    qmp({"execute": "system_wakeup"})
    t = espera_vm(90); time.sleep(6)
    foto("16-ao-voltar", 0.5)
    if t is not None:
        a = bloqueada()
        if a:
            teclas("shift"); time.sleep(2); digitar(SENHA); teclas("ret"); time.sleep(4)
        foto("16-depois-de-suspender", 0.5)
        abrir_painel()
        confere("Suspender: dormiu, voltou e a Central funciona", boot() == b1 and not bloqueada() and aberta(), f"pediu senha: {a}")
        vm("journalctl -b -k --no-pager -o cat | grep 'PM: suspend' | tail -n 2")
        fechar_painel()
    else:
        confere("Suspender: a VM não voltou (limitação da VM)", False)
        qmp({"execute": "system_reset"}); time.sleep(20); espera_vm(400); time.sleep(25); voltou("reset")
else:
    confere("Suspender", False, "a VM não dormiu")
    vm("journalctl -b --no-pager -o cat | grep -iE 'suspend|sleep' | tail -n 12")

# ================================================================ 13. diário, reversão
s = vm("journalctl --user --no-pager -o cat | grep -i -E 'serraos' | grep -i -E 'error|TypeError|ReferenceError|Binding loop|Cannot|Unable|unavailable|not a type' | grep -v 'símbolo ' | sort | uniq -c | sort -rn | head -20")[1]
confere("sem erros no diário", s == "", s)
fechar_painel()
vm("wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.40", mostra=False); brilho(10000)
r = prova("desativar")[1]; time.sleep(15)
r = vm(f"grep -v -E {FORA} ~/antes-appletsrc > /tmp/a; grep -v -E {FORA} {APP} | diff /tmp/a -; diff ~/antes-plasmashellrc ~/.config/plasmashellrc")[1]
confere("volta: painéis e miniaplicativos iguais", r == "", r)
r = vm("diff ~/antes-plasmanotifyrc ~/.config/plasmanotifyrc; cmp ~/antes-ksmserverrc ~/.config/ksmserverrc 2>&1 | grep -v 'No such file'")[1]
confere("volta: preferências de notificação e de sessão iguais", r == "", r)
g = geometria()
confere("volta: geometria dos painéis igual", g == geo0, f"{geo0}\n{g}")
r = vm("ls -A ~/.config ~/.local/share | diff ~/antes-ls -")[1]
confere("volta: nenhum arquivo da prova", "serraos-prova-07" not in r, r)
parado(); foto("17-depois-de-desativar", 1)
d = ImageChops.difference(abrir_img("00-antes").crop(TOPO), abrir_img("17-depois-de-desativar").crop(TOPO)).convert("L").point(lambda v: 255 * (v > 12))
log("topo antes × depois, área diferente:", d.getbbox())

# voltar à prova anterior e avançar de novo
vm(f"sudo pacman -U --noconfirm {PACOTES[4]} 2>&1 | tail -n 2; pacman -Q serraos-prova-07", 200)
prova("ativar"); time.sleep(15)
abrir_painel(); clicar(*NP); time.sleep(1.5); foto("18-prova-anterior", 0.2)
confere("a prova anterior (0.1.1) volta a funcionar, só leitura", aberta() and not np() and any("sem comando" in x for x in diario()[-4:]), diario()[-1:])
fechar_painel(); prova("desativar"); time.sleep(12)
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 2; pacman -Q serraos-prova-07", 200)
prova("ativar"); time.sleep(15)

# ================================================================ 14. desligar, por último
for n, ok in PASSOU:
    log("PASSOU " if ok else "FALHOU ", n)
energia(); foto("19-antes-de-desligar", 0.3); clicar(*ACAO["desligar"])
fim_ = ""
for _ in range(40):
    time.sleep(3); fim_ = estado_qemu()
    if fim_.startswith("sem resposta") or fim_ == "shutdown": break
confere("Desligar: a VM desligou", fim_.startswith("sem resposta") or fim_ == "shutdown", fim_)
fim()
