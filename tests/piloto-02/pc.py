#!/usr/bin/env python3
"""Piloto 02, rodada 2: ensaio do ajudante que leva a prova dos indicadores ao PC, do jeito que Fernando vai usar. O pacote é o mesmo
artefato da rodada 1. Aqui só se prova o que faltava: entrar, anotar, os dois registros guiados e voltar."""
import os
AQ2 = os.path.dirname(os.path.abspath(__file__)); FQ = open(os.path.join(AQ2, "prova.py")).read()
exec(compile(FQ[:FQ.index('r = vm("sudo pacman -U --noconfirm ~/prova.pkg')], os.path.join(AQ2, "prova.py"), "exec"))
D, H, M = "~/Downloads/SerraOS-prova-indicadores", "~/Downloads/SerraOS-prova-indicadores/prova.sh", "~/SerraOS-prova-indicadores/prova.sh"
def roda(a, onde=M, limite=200): r = ui(f"yes s | XDG_SESSION_TYPE=wayland bash {onde} {a}; echo saiu $?", limite)[1]; time.sleep(2); return r
def tem_prova(): return "0.1.0" in vm("pacman -Q serraos-prova-indicadores 2>/dev/null", mostra=False)[1]
vm("mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO http://10.0.2.2:8099/SerraOS-prova-indicadores.zip && bsdtar -xf SerraOS-prova-indicadores.zip; ls -lR ~/Downloads")
log("######## recusas"); r = roda("desligar", H); confere("desligar sem ter ligado: recusa", "Não achei o registro" in r, r); r = roda("microfone", H); confere("microfone sem a prova: recusa", "não está ligada" in r, r)
vm(f"cp -r {D} ~/torto; echo x >> ~/torto/serraos-prova-indicadores-0.1.0-1-x86_64.pkg.tar.zst", mostra=False); r = roda("ligar", "~/torto/prova.sh"); confere("pacote diferente do ensaiado: recusa", "não confere" in r and not tem_prova(), r)
vm(f"mkdir ~/vazio; cp {H} ~/vazio/", mostra=False); r = roda("ligar", "~/vazio/prova.sh"); confere("sem o pacote ao lado: recusa", "Falta o pacote" in r and not tem_prova(), r)
log("######## ligar"); vol_(45, False); vol_(80, False, "source"); sumir(); r = roda("ligar", H); confere("ligar", "prova: ligada" in r and "saiu 0" in r and tem_prova(), r[-1500:]); log(vm("cat ~/SerraOS-prova-indicadores/antes/estado.txt")[1])
novas(); tecla("volumeup"); P("20-ligada"); m = so(); confere("o desenho novo na primeira tecla", m == ["som som1 50/100 “50%”"], m); sumir(); r = roda("ligar", H); confere("ligar de novo: avisa e não muda nada", "já está ligada" in r, r)
log("######## sessão nova"); novo_login(); som(); mic(); vol_(45, False); vol_(80, False, "source"); sumir(); novas(); tecla("volumeup"); time.sleep(.4); m = so(); confere("depois de entrar, a primeira tecla mostra", m == ["som som1 50/100 “50%”"], m); tecla("volumedown"); sumir()
log("######## brilho"); b0 = bri(); r = roda("brilho"); confere("brilho: desce, sobe, registra e volta", "Voltou ao valor do começo" in r and bri() == b0 and r.count("video-display-brightness") >= 4, f"{b0} {bri()} {r}")
log("######## microfone"); novas(); r = roda("microfone"); m = so(); log(m); e = vm("LC_ALL=C pactl get-source-mute @DEFAULT_SOURCE@; LC_ALL=C pactl get-source-volume @DEFAULT_SOURCE@", mostra=False)[1]
confere("microfone: mensagens com o estado real, e tudo devolvido", r.count("de verdade: mudo") >= 4 and r.count("de verdade: ativo") >= 4 and "Mute: no" in e and "80%" in e and "saiu 0" in r, f"{r} {e}")
confere("nenhum vigia ficou rodando", vm("pgrep -af 'busctl.*osdService' | grep -v pgrep", mostra=False)[1].strip() == "")
r = ui(f"(sleep 5; pkill -INT -f 'prova.sh microfone') & yes s | XDG_SESSION_TYPE=wayland bash {M} microfone; echo saiu", 60)[1]; time.sleep(3); e = vm("LC_ALL=C pactl get-source-mute @DEFAULT_SOURCE@; LC_ALL=C pactl get-source-volume @DEFAULT_SOURCE@; pgrep -af 'busctl.*osdService' | grep -v pgrep", mostra=False)[1]; confere("interrompido no meio: o microfone volta e nada fica rodando", "Mute: no" in e and "80%" in e and "busctl" not in e, f"{r} {e}"); sumir()
log("######## sumiu"); novas(); r = roda("sumiu"); confere("diagnóstico: serviço de som, visibilidade e mensagem direta", "Serviço de som do KDE: ligado" in r and "indicador do Plasma true" in r and "saiu 0" in r and any("50%" in x or "45%" in x for x in so()), r)
log("######## desligar"); r = roda("desligar"); t = vm("cat ~/SerraOS-prova-indicadores/estado.txt", mostra=False)[1]; log(t); d = t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip()
confere("desligar: Pronto, sem sobras nem quedas, níveis do começo", "Pronto. A prova saiu" in r and "iguais aos do começo" in r and not tem_prova() and "Sobras da prova: nenhuma" in t and "Pure Glass: igual" in t and "durante a prova: 0" in t, r[-900:])
confere("configuração igual à do começo", d == "", d); confere("sem o nome do usuário nem do PC no arquivo", "/home/teste" not in t and "teste" not in t.replace("SerraOS de teste", ""), [x for x in t.splitlines() if "teste" in x])
guardar("depois"); d = compara("antes", "depois"); confere("e por fora do ajudante também", d == "" and no_topo() == T0, d); vol_(45, False); sumir(); tecla("volumeup"); P("20-base"); confere("nativo de volta", igual("0-nativo-volume", "20-base", (0, 0, 480, 160), 24)[0] < 120); sumir()
r = roda("desligar"); confere("desligar outra vez não estraga nada", "Pronto. A prova saiu" in r, r[-500:]); r = roda("ligar"); confere("ligar outra vez, pela cópia guardada", "prova: ligada" in r, r[-500:]); r = roda("desligar"); confere("e sair outra vez", "Pronto. A prova saiu" in r, r[-500:]); fim()
