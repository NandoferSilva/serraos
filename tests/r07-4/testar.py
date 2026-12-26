#!/usr/bin/env python3
"""0.7 r4: aviso de saída pendente na Central de Controle, na VM descartável (refeita a cada ensaio).
Documentos descartáveis; nada é forçado. "sim-" = estados mostrados por dados de teste."""
from base import *

VIVOS = "echo $(pgrep -xc plasmashell) $(pgrep -xc kwrite)"


def linhas(desde=0):
    return diario()[desde:]


def fase():
    d = [x for x in diario() if "saída · fase" in x]
    return d[-1].split("fase ")[1] if d else ""


def espera_fase(nome, limite=30):
    t0 = time.time()
    while time.time() - t0 < limite:
        if fase().startswith(nome): return round(time.time() - t0, 1)
        time.sleep(0.5)
    return None


def medidas():
    """posição real de cada controle à vista (nada de coordenadas fixas)"""
    n = len([x for x in diario() if "medidas ·" in x])
    prova("medir")
    for _ in range(10):
        d = [x for x in diario() if "medidas ·" in x]
        if len(d) > n: break
        time.sleep(0.3)
    r = {}
    for p in d[-1].split("medidas · ")[1].split(" | "):
        k, v = p.rsplit("=", 1)
        r[k] = [int(q) if q.lstrip("-").isdigit() else q for q in v.split(",")]
    return r


def alvo(nome, m=None):
    p = (m or medidas()).get(nome)
    return (X + p[0], Y + p[1]) if p else None


def aciona(nome):
    a = alvo(nome)
    if not a:
        log("sem controle:", nome); return False
    clicar(*a); return True


def rapido(x, y, vezes):
    mover(x, y); time.sleep(0.3)
    for _ in range(vezes):
        for d in (True, False):
            qmp({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": d, "button": "left"}}]}}); time.sleep(0.05)


def documento(extra=""):
    if vm("pgrep -xc kwrite", mostra=False)[1] == "0":
        vm("printf 'linha original\\n' > ~/rascunho.txt", mostra=False)
        abrir("kwrite /home/teste/rascunho.txt"); time.sleep(7)
        janela("rascunho", f"w.frameGeometry = {G('300, 300, 1000, 700')}; workspace.activeWindow = w;")
        digitar("a ")
    janela("rascunho", "workspace.activeWindow = w;"); time.sleep(0.5)


def pedir(nome, nov=False):
    """escolhe a ação em Energia e cancela a pergunta do KWrite, como uma pessoa que desistiu"""
    abrir_painel(); aciona("Energia e sessão"); time.sleep(0.9)
    n = len(linhas()); aciona(nome); t0 = time.time(); time.sleep(3.5)
    teclas("esc"); time.sleep(0.6)
    return n, t0


def vive(rotulo, t0, b0):
    while time.time() - t0 < 140: time.sleep(1)
    r = vm(VIVOS, mostra=False)[1]
    confere(f"{rotulo}: passados os dois minutos, sessão, KWrite e texto continuam", r == "1 1" and boot() == b0 and vm("cat ~/rascunho.txt", mostra=False)[1] == "linha original", f"{r} · {round(time.time() - t0)} s depois do pedido")


def ordens_de(n, texto):
    return len([x for x in linhas(n) if "ordem ·" in x and texto in x])


preparar(); som(); papel(MANTIQUEIRA); fixar()
vm("sudo pacman -Sy --noconfirm --needed kwrite 2>&1 | tail -n 1")
parado(); foto("00-antes", 1)
GEO = 'print("GEO: " + workspace.windowList().filter(w => w.dock).map(w => JSON.stringify(w.frameGeometry)).sort().join(" "));'
def geometria():
    script_kwin(GEO)
    return vm("journalctl --user -b --no-pager -o cat | grep GEO: | tail -n 1", mostra=False)[1]
geo0 = geometria()
vm(f"cp {APP} ~/antes-appletsrc; cp ~/.config/plasmashellrc ~/antes-plasmashellrc; cp ~/.config/plasmanotifyrc ~/antes-plasmanotifyrc 2>/dev/null; cp ~/.config/ksmserverrc ~/antes-ksmserverrc 2>/dev/null; ls -A ~/.config ~/.local/share > ~/antes-ls")
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 2", 300)
r = prova("ativar")[1]; time.sleep(15)
confere("prova ativada", "Prova 0.7 ativa" in r, r)
vm("journalctl --user -b --no-pager -o cat | grep -E 'serraos-controle|org.serraos.controle' | tail -n 8")
b0 = boot()
abrir_painel(); time.sleep(0.5); m1 = medidas(); log("medidas com som:", m1)
aciona("Energia e sessão"); time.sleep(1); foto("01-energia-normal", 0.3)
confere("Energia: a ordem e só as quatro ações", [k for k in medidas() if k not in ("Voltar", "Fechar", "cartão", "botão")] == ["Encerrar sessão", "Suspender", "Reiniciar", "Desligar"], medidas())
fechar_painel()

# ================================================================ 1. Não perturbe desligado
log("######## 1. Não perturbe desligado")
documento(); parado()
n, t0 = pedir("Encerrar sessão")
parado(); foto("02-andamento-recolhido", 0.2)
clicar(*BOTAO); time.sleep(0.7); m = medidas(); f = fase(); foto("02-andamento", 0)
confere("antes do aviso: só o estado, sem ações nem cancelamento", f.startswith("andamento") and [k for k in m if k not in ("cartão", "botão")] == ["Recolher sem cancelar"], f"{f} · {m}")
aciona("Recolher sem cancelar"); time.sleep(0.6)
janela("rascunho", "workspace.activeWindow = w;"); digitar("b ")
t = espera_fase("pendente"); time.sleep(1.2); parado()
confere("aviso nativo à vista: a Central não abre sozinha", t is not None and not aberta() and not any("apresentado" in x for x in linhas(n)), f"{fase()} · {ultima()}")
foto("03-np-desligado-aviso-nativo", 0.3)
s = ativa("com o aviso nativo"); digitar("c ")
clicar(*BOTAO); time.sleep(1); foto("03-np-desligado-energia-aberta", 0.3)
log("medidas:", medidas(), "·", [x for x in linhas(n) if "aplicativos abertos" in x][-1:])
# cancelar pelo próprio aviso do Plasma: a Central tem de se recolher sozinha
clicar(2162, 1305); time.sleep(2.5); foto("03-np-desligado-cancelado-no-nativo", 0.2)
confere("cancelado no aviso nativo: a Central limpa o estado e fecha", fase().startswith("nenhuma") and not aberta(), f"{fase()} · {ultima()}")
if not fase().startswith("nenhuma"):
    abrir_painel(); aciona("Cancelar saída"); time.sleep(2); aciona("Concluir")
# agora pela Central
time.sleep(1); documento()
n, t0 = pedir("Encerrar sessão")
espera_fase("pendente"); time.sleep(1)
clicar(*BOTAO); time.sleep(1.2)
c = alvo("Cancelar saída"); rapido(*c, 2); time.sleep(1.5)
foto("04-cancelada", 0.2)
confere("Cancelar saída (clique duplo): um pedido só, confirmado pelo gerenciador da sessão, painel aberto", ordens_de(n, "cancelar saída") == 1 and fase().startswith("cancelada") and aberta(), linhas(n)[-5:])
m = medidas(); confere("depois de cancelar: nenhuma ação de energia à vista", [k for k in m if k not in ("cartão", "botão")] == ["Fechar", "Concluir"], m)
aciona("Concluir"); time.sleep(1)
confere("Concluir fecha", not aberta() and fase().startswith("nenhuma"), ultima())
abrir_painel(); time.sleep(0.4); m = medidas(); foto("04-reaberta", 0.2)
confere("ao reabrir, a Central normal", "Bloquear" in m and "Volume" not in fase(), list(m)); fechar_painel()
vive("1", t0, b0)

# ================================================================ 2. Não perturbe ligado
log("######## 2. Não perturbe ligado")
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel(); log("não perturbe:", np())
documento(); foto("05-0-antes", 0.3)
n, t0 = pedir("Encerrar sessão")
# continua digitando enquanto o aviso chega
for k in range(14):
    digitar("d")
    if fase().startswith("pendente"): break
    time.sleep(0.4)
digitar("e")
time.sleep(0.8); foto("05-1-apresentada", 0.2)
s = ativa("aviso apresentado")
digitar("fgh "); foto("05-2-digitando", 0.3)
confere("com Não perturbe: a Central se apresenta uma vez, sem foco", aberta() and "sem foco" in ultima() and len([x for x in linhas(n) if "apresentado" in x]) == 1 and "kwrite" in s.lower(), f"{fase()} · {ultima()} · {s}")
m = medidas(); log("medidas:", m)
confere("aviso: só recolher e cancelar", [k for k in m if k not in ("cartão", "botão")] == ["Recolher sem cancelar", "Cancelar saída"], m)
teclas("esc"); time.sleep(0.6)
confere("Esc com o foco no editor não recolhe", aberta(), ultima())
# teclado, com o aviso à vista e sem foco: Super+Alt+P leva ao topo; Tab até o botão; Espaço dá o foco ao aviso
teclas("meta_l+alt+p"); time.sleep(0.8)
for i in range(30):
    teclas("tab", pausa=0.2)
    if i >= 14 and medidas().get("botão", [0])[0] == 1: break
f0 = medidas().get("botão"); teclas("spc"); time.sleep(1.2); foto("05-2-teclado", 0.2); a = aberta(); s2 = ativa("pelo teclado")
teclas("esc"); time.sleep(0.8)
confere("acesso pelo teclado: o aviso continua aberto, recebe o foco, e Esc recolhe", f0 and f0[0] == 1 and a and not aberta() and "recolhida" in ultima(), f"{f0} em {i + 1} Tabs · {s2} · {ultima()}")
clicar(*BOTAO); time.sleep(0.8); janela("rascunho", "workspace.activeWindow = w;")
clicar(800, 800); time.sleep(0.6); a = aberta(); clicar(2100, 1100); time.sleep(0.8)
confere("clique no aplicativo e na área de trabalho: o aviso continua", a and aberta(), ultima())
janela("rascunho", "workspace.activeWindow = w;")
aciona("Recolher sem cancelar"); time.sleep(0.8); parado(); foto("05-3-recolhida", 0.3)
time.sleep(6)
confere("recolher não cancela nem reabre sozinha", not aberta() and fase().startswith("pendente"), f"{fase()} · {ultima()}")
mover(*BOTAO); foto("05-4-dica", 1.6)
clicar(*BOTAO); time.sleep(1); s = ativa("aberta pelo botão"); foto("05-6-reaberta", 0.2)
teclas("esc"); time.sleep(0.8)
confere("aberta pelo botão tem foco: Esc recolhe", not aberta() and fase().startswith("pendente"), ultima())
clicar(*BOTAO); time.sleep(1)
teclas("ret", "spc"); time.sleep(0.3)
confere("Enter e Espaço no título não fazem nada", fase().startswith("pendente") and aberta(), fase())
teclas("tab"); teclas("tab"); foto("05-7-foco", 0.3)
segurar("ret", 1.5); time.sleep(1.5); foto("05-8-cancelada", 0.2)
confere("Enter segurado: um pedido, cancelada, e não conclui sozinho", ordens_de(n, "cancelar saída") == 1 and fase().startswith("cancelada") and aberta(), linhas(n)[-4:])
aciona("Concluir"); time.sleep(1)
vive("2", t0, b0)
janela("rascunho", "workspace.activeWindow = w;"); foto("05-9-texto", 0.6)

# ================================================================ 3. reiniciar e desligar
log("######## 3. reiniciar e desligar")
documento()
n, t0 = pedir("Reiniciar")
janela("rascunho", "w.fullScreen = true;")
t = espera_fase("pendente"); time.sleep(2); foto("06-1-tela-cheia", 0.2)
confere("tela cheia: não aparece por cima", t is not None and not aberta(), f"{fase()} · {ultima()}")
janela("rascunho", "w.fullScreen = false;"); time.sleep(1.5); foto("06-2-reiniciar", 0.2)
confere("ao sair da tela cheia, apresenta", aberta() and "reiniciar" in fase(), f"{fase()} · {ultima()}")
m = medidas(); aciona("Cancelar reinicialização"); time.sleep(2); foto("06-3-reiniciar-cancelada", 0.2)
confere("Reiniciar: cancelada", "Cancelar reinicialização" in m and fase().startswith("cancelada"), f"{m} · {fase()}")
aciona("Concluir"); time.sleep(1)
vive("reiniciar", t0, b0)

documento()
n, t0 = pedir("Desligar")
vm("loginctl lock-session $(loginctl list-sessions --no-legend | awk '$3==\"teste\" && $4!=\"-\"{print $1; exit}')"); time.sleep(1.5); a = bloqueada()
t = espera_fase("pendente"); time.sleep(2); foto("07-1-bloqueada", 0.2); f = aberta()
teclas("shift"); time.sleep(1.5); digitar(SENHA); teclas("ret"); time.sleep(4)
confere("tela bloqueada: nada aparece; ao desbloquear, apresenta", a and t is not None and not f and not bloqueada() and aberta(), f"bloqueada {a} · {ultima()}")
foto("07-2-desligar", 0.2)
# concorrência: o pedido nativo de outra saída durante esta
m = medidas(); aciona("Cancelar desligamento"); time.sleep(2); foto("07-3-desligar-cancelado", 0.2)
confere("Desligar: cancelado", "Cancelar desligamento" in m and fase().startswith("cancelada"), f"{m} · {fase()}")
clicar(2100, 1100); time.sleep(1)
confere("resultado final: clique fora fecha", not aberta() and fase().startswith("nenhuma"), ultima())
vive("desligar", t0, b0)

# ================================================================ 4. pedido de outra origem, com mais de um aplicativo
log("######## 4. outra origem")
documento(); n = len(linhas())
ui("qdbus6 org.kde.Shutdown /Shutdown org.kde.Shutdown.logoutAndShutdown", mostra=False); t0 = time.time(); time.sleep(3.5); teclas("esc")
abrir("konsole"); time.sleep(3)
t = espera_fase("pendente"); time.sleep(1.5); foto("08-outra-origem", 0.2); m = medidas()
confere("outra origem e dois aplicativos: aviso genérico, cancelamento funciona", aberta() and "Cancelar saída" in m and "origem outra" in fase(), f"{fase()} · {m} · {[x for x in linhas(n) if 'aplicativos abertos' in x][-1:]}")
aciona("Cancelar saída"); time.sleep(2)
confere("outra origem: cancelada", fase().startswith("cancelada"), fase()); aciona("Concluir"); time.sleep(1)
janela("konsole", "w.closeWindow();"); time.sleep(1.5); teclas("ret"); time.sleep(1)
documento(); teclas("ctrl+s"); time.sleep(1.5)
log("texto salvo:", vm("cat ~/rascunho.txt", mostra=False)[1])
confere("tudo que foi digitado chegou ao editor", "fgh" in vm("cat ~/rascunho.txt", mostra=False)[1].replace(" ", ""), "")
confere("a contagem não voltou", boot() == b0 and vm(VIVOS, mostra=False)[1] == "1 1", "")
teclas("alt+f4"); time.sleep(1.5)

# ================================================================ 5. temas, sólido (dados de teste)
abrir_painel(); clicar(*NP); time.sleep(1.5); fechar_painel(); log("não perturbe:", np())
for c in ("pendente", "anonima", "andamento", "falha", "cancelada"):
    prova("cenario", "saida-" + c); time.sleep(0.6); abrir_painel(); parado(); foto(f"sim-escuro-{c}", 0.6); clicar(*BOTAO); time.sleep(0.6)
tema("claro"); parado()
prova("cenario", "saida-pendente"); parado(); foto("sim-claro-recolhida", 0.8)
for c in ("pendente", "cancelada"):
    prova("cenario", "saida-" + c); time.sleep(0.6); abrir_painel(); parado(); foto(f"sim-claro-{c}", 0.6); clicar(*BOTAO); time.sleep(0.6)
nivel("off"); prova("cenario", "saida-pendente"); abrir_painel(); parado(); foto("sim-claro-solido", 0.6); clicar(*BOTAO); time.sleep(0.6)
tema("escuro"); abrir_painel(); parado(); foto("sim-escuro-solido", 0.6); clicar(*BOTAO); time.sleep(0.6)
nivel("medium"); prova("cenario", "real"); time.sleep(1)

# ================================================================ 6. diário e reversão
s = vm("journalctl --user -b --no-pager -o cat | grep -i -E 'serraos' | grep -i -E 'error|TypeError|ReferenceError|Binding loop|Cannot|Unable|unavailable|not a type' | grep -v 'símbolo ' | sort | uniq -c | sort -rn | head -20")[1]
confere("sem erros no diário", s == "", s)
fechar_painel(); vm("wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.40", mostra=False)
prova("desativar"); time.sleep(15)
vm(f"sudo pacman -U --noconfirm {PACOTES[4]} 2>&1 | tail -n 1; pacman -Q serraos-prova-07", 200)
prova("ativar"); time.sleep(15); abrir_painel(); foto("10-prova-anterior", 0.5); clicar(*ENERGIA); time.sleep(0.8)
confere("a prova anterior (0.2.3) volta a funcionar", aberta(), ultima()); fechar_painel()
prova("desativar"); time.sleep(15); fixar()
r = vm(f"grep -v -E {FORA} ~/antes-appletsrc > /tmp/a; grep -v -E {FORA} {APP} | diff /tmp/a -; diff ~/antes-plasmashellrc ~/.config/plasmashellrc; diff ~/antes-plasmanotifyrc ~/.config/plasmanotifyrc; cmp ~/antes-ksmserverrc ~/.config/ksmserverrc 2>&1 | grep -v 'No such file'")[1]
confere("volta: painéis e preferências iguais", r == "", r)
g = geometria(); confere("volta: geometria igual", g == geo0, f"{geo0}\n{g}")
r = vm("ls -A ~/.config ~/.local/share | diff ~/antes-ls -")[1]
confere("volta: nenhum arquivo da prova", "serraos-prova-07" not in r, r)
parado(); foto("11-depois-de-desativar", 1)
d = ImageChops.difference(abrir_img("00-antes").crop(TOPO), abrir_img("11-depois-de-desativar").crop(TOPO)).convert("L").point(lambda v: 255 * (v > 12))
log("topo antes × depois, área diferente:", d.getbbox())

# ================================================================ 7. saída normal, Suspender sem som e desligar normal
vm(f"sudo pacman -U --noconfirm {PACOTES[3]} 2>&1 | tail -n 1", 200); prova("ativar"); time.sleep(15)
n = len(linhas()); abrir_painel(); aciona("Energia e sessão"); time.sleep(0.9); aciona("Encerrar sessão")
for _ in range(30):
    time.sleep(1.5)
    if vm("pgrep -xc plasmashell", 15, False)[1] == "0": break
time.sleep(8)
r = [x for x in linhas(n) if "saída" in x]
fora = vm("pgrep -xc plasmashell", mostra=False)[1]
ok = entrar()
confere("sem aplicativo aberto: encerra direto, sem aviso", fora == "0" and ok and boot() == b0 and not any("apresentado" in x or "pendente" in x for x in r), r)
ui(DESF.format("loadEffect")); fixar()
vm("pactl unload-module module-null-sink; sleep 2; pactl list short sinks; wpctl get-volume @DEFAULT_AUDIO_SINK@")
abrir_painel(); time.sleep(0.6); m2 = medidas(); foto("12-sem-som", 0.3); log("medidas sem som:", m2)
aciona("Energia e sessão"); time.sleep(0.9); m3 = medidas()
confere("sem saída de som o cartão encolhe e Suspender segue no lugar medido", m2["cartão"][1] < m1["cartão"][1] and "Suspender" in m3, f"{m1['cartão']} → {m2['cartão']} · {m3}")
aciona("Suspender"); time.sleep(12); q = estado_qemu()
confere("Suspender, achado pelo controle: a VM dormiu", q == "suspended", q)
qmp({"execute": "system_wakeup"}); espera_vm(90); time.sleep(5)
confere("Suspender não abre o aviso de saída", boot() == b0 and not any("fase" in x and "nenhuma" not in x for x in diario()[-6:]), diario()[-4:])
fim()
