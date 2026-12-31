#!/usr/bin/env python3
"""Volume e bandeja, rodada 2: ensaio do ajudante que conduz a conferência da 0.7.15-1 publicada no PC, do jeito que Fernando vai usar."""
import os
AQ_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(AQ_, "base4.py")).read(), os.path.join(AQ_, "base4.py"), "exec"))
F4 = open(os.path.join(AQ_, "prova.py")).read(); exec(compile(F4[F4.index("def fluxos4()"):F4.index("def volume_():")], "prova.py", "exec"))
FA = open(os.path.join(AQ_, "ajustes.py")).read(); exec(compile(FA[FA.index("def toca_("):FA.index("def ouvir(")].split("OUVE = ")[0], "ajustes.py", "exec"))
FR = open(os.path.join(AQ_, "..", "dock-progresso", "pc.py")).read(); PASTA = "SerraOS-conferencia-0.7.15"
H, M, EST = f"~/Downloads/{PASTA}/conferencia.sh", "~/SerraOS-0.7.15/conferencia.sh", "~/SerraOS-0.7.15/"
exec(compile(FR[FR.index("def roda("):FR.index("def colar()")], "pc.py", "exec"))
ABA = lambda n: toca4(f'x instanceof T.TabButton && x.text === "{n}"', 1.0)
def linhas(): return S5('return S.todos(S.painel(), (x) => S.vista(x) && x instanceof T.Slider && ("volumeObject" in x)).map((b) => { const c = S.todos(b, (x) => x.objectName === "serraos-linha")[0]; return c && c.visible ? Math.round(c.width) : 0 })')
def sobra(): return vm("pgrep -af 'SerraOS-0.7.15/a.wav' | grep -v pgrep", mostra=False)[1].strip()
def nivel_(n, v): vm(f"for i in $(LC_ALL=C pactl -f json list sink-inputs | python3 -c 'import json,sys; [print(x[\"index\"]) for x in json.load(sys.stdin) if x[\"properties\"].get(\"application.name\")==\"{n}\"]'); do pactl set-sink-input-volume $i {v}%; done", mostra=False)
cenario4(False); vm(f"mkdir -p ~/Downloads; cd ~/Downloads; curl -fsSO {WEB}/{PASTA}.zip && bsdtar -xf {PASTA}.zip; ls -lR ~/Downloads")
def antes_():
    r = roda("musica", H); confere("sem o antes: recusa", "Falta o" in r, r); r = roda("antes", H); log(r); confere("antes: anota som, Bluetooth, sino e a leitura das saídas", "Agora atualize" in r and "saiu 0" in r and "Philips TAH1108 · 40% · com som · em uso" in r and "Leitura de Philips TAH1108: já com o volume" in r and "Sino" in r, r); r = roda("musica"); confere("antes de atualizar: recusa", "Atualize antes" in r, r)
def atualiza_():
    r = candidata4(); confere("0.7.14-1 → 0.7.15-1", "serraos-pure-glass 0.7.15-1" in r, r[-300:]); r = roda("bandeja"); confere("antes de entrar de novo: percebe", "Encerre a sessão" in r, r); novo_login(); audio4(); assentar(); vm("pkill paplay; systemctl --user stop 'run-*.service'", mostra=False)
def musica_():
    solta("musica"); ate("musica", "1. Deixe", 20); time.sleep(1); abrir4(VO); ABA("Aplicativos"); longe4(); responde(""); time.sleep(1); toca_("Navegador", "tom", .9); time.sleep(3); responde(""); ate("musica", "No começo: Aplicativos", 20); l = linhas(); confere("o som começa com o painel aberto e a linha aparece", bool(l) and max(l) > 5, l); responde("s"); time.sleep(1)
    nivel_("Navegador", 40); time.sleep(1); responde("", "s", "", "s"); time.sleep(1); nivel_("Navegador", 55); time.sleep(1); responde("", "s", "", "s"); time.sleep(1); responde(""); time.sleep(4); f = fluxos4(); confere("o Teste A toca junto", {"Teste A", "Navegador"} <= set(f), f); responde("s"); time.sleep(1); longe4(); P4("pc2-dois"); clicar(*centro(linha4("Teste A", 'x instanceof T.ToolButton && x.text === "Silenciar"'))); time.sleep(1); longe4(); log("linhas:", linhas()); P4("pc2-mudo"); responde("", "s"); ate("musica", "5. Devolva", 20); nivel_("Navegador", 90); time.sleep(1); responde("", ""); ok = ate("musica", "saiu", 20); t = tela_("musica"); log(t); T_ = vm(f"cat {EST}testes.txt", mostra=False)[1]
    confere("anota os níveis em cada passo, e devolve", ok and all(x in t for x in ("No começo: Aplicativos: Navegador 90%", "Navegador 40%", "Navegador 55%", "Teste A 40% mudo", "No fim: Aplicativos: Navegador 90%", "(Navegador 90%)")), t); confere("as respostas caem nas perguntas certas", T_.count("(s/n) s") == 0 and T_.count("? s") == 7 and "(Enter" in T_, T_); confere("nada fica rodando", sobra() == "", sobra()); fechar4()
def saidas_():
    solta("saidas"); ate("saidas", "1. Deixe a música", 20); abrir4(VO); ABA("Dispositivos"); responde("", "s", "s"); time.sleep(1.5); vm("pactl set-default-sink ryzen", mostra=False); time.sleep(1); responde("", "s", "n"); time.sleep(1); vm("pactl set-default-sink fone", mostra=False); fechar4(); time.sleep(0.5); responde("", ""); ate("saidas", "Aperte UMA", 20); time.sleep(1); teclas("volumedown"); time.sleep(0.6); foto("pc2-indicador", 0.1); recortar("pc2-indicador", (900, 1100, 1660, 1440)); time.sleep(2); responde("", "s"); time.sleep(1); teclas("volumeup"); time.sleep(2); responde("", "s", ""); ok = ate("saidas", "saiu", 20); t = tela_("saidas"); log(t)
    n = [int(x) for x in re.findall(r"(?:Volume antes da tecla|Depois de baixar|Depois de aumentar)[^\n]*?Saída: [^\n]*?· (\d+)%", t)]; confere("percebe as duas saídas e a volta da tecla", ok and "Saída: Philips TAH1108 · 40%" in t and "Saída: Ryzen HD Audio" in t and len(n) == 3 and n[1] < n[0] == n[2], (n, t)); confere("som como no começo", "como no começo" in t, t)
def bandeja_():
    solta("bandeja"); ate("bandeja", "1. Clique", 20); responde("", "s", "n", "", "s", "", "s", "s", "", "s", ""); confere("bandeja: até o fim", ate("bandeja", "saiu", 30), tela_("bandeja")); log(tela_("bandeja"))
def fim_():
    r = roda("fim"); t = vm(f"cat {EST}estado.txt", mostra=False)[1]; log(t); d = t.split("(nada abaixo = igual)")[1].split("(fim)")[0].strip(); confere("fim: versão, as três cenas e o arquivo", "0.7.15-1 instalado" in r and "Falta a cena" not in r and "Versão nova no Plasma em uso: sim" in t and "dicas dos ícones com um painel aberto: caladas" in t, r)
    confere("sem diferença nas configurações", "\n".join(x for x in d.splitlines() if "comando=" not in x and not re.search(r"\[Applets\]\[\d+\]", x)) == "", d); confere("sem o nome do usuário, endereços ou títulos", "/home/teste" not in t and "tom.wav" not in t and not re.search(r"([0-9A-F]{2}:){5}", t)); vm(f"gio trash ~/Downloads/{PASTA} ~/Downloads/{PASTA}.zip ~/SerraOS-0.7.15; ls ~ ~/Downloads")
for n, f in (("antes", antes_), ("atualiza", atualiza_), ("musica", musica_), ("saidas", saidas_), ("bandeja", bandeja_), ("fim", fim_)): parte(n, f)
fim()
