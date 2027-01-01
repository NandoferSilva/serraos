#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.16-1 no PC do Fernando (Piloto 05, rodada 2). No Konsole, sem sudo na frente:
#   conferencia.sh antes       antes de atualizar: anota versão, preferências, som e Bluetooth
#   conferencia.sh copiar      cena 1: a Área de transferência, com dois textos inventados
#   conferencia.sh grade       cena 2: Notificações e status
#   conferencia.sh pausa       cena 3: a linha do som na pausa, e a tecla de volume
#   conferencia.sh fim         confere tudo e junta o arquivo para enviar
# Não instala, não reinicia, não grava tela nem som. Do histórico, só confere se os textos do teste estão lá: nada do que você copiou é mostrado ou anotado.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.16"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; pg=serraos-pure-glass; nova=0.7.16-1; velha=0.7.15-1; hash=6c084bdd6b1ce07cccf455cffb2f8ee59015b1f23f3f945b9e640b579ee0f9fe
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc plasmaparc kdedefaults/plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
versao() { pacman -Q "$1" 2>/dev/null | cut -d' ' -f2; }
ler() { kreadconfig6 --file "$1" --group "$2" --key "$3" --default "$4"; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g; s/lugar=.*/lugar=(cidade, omitida)/" "$1"; }
silencio() { busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited 2>/dev/null | grep -q true && echo ligado || echo desligado; }
pausa() { read -r -p "$1" _ || true; }
sn() { local r; read -r -p "$1 (s/n) " r || r="?"; echo "$1 $r" >> "$R/testes.txt"; }
frase() { local r; read -r -p "$1 " r || r=""; echo "$1 ${r:-(nada)}" >> "$R/testes.txt"; }
nota() { echo "$*" | tee -a "$R/testes.txt"; }
tema() { ler kdeglobals KDE LookAndFeelPackage '?'; }
no_uso() { local p; p=$(pgrep -u "$(id -u)" -xo plasmashell) && [ $(($(date +%s) - $(ps -o etimes= -p "$p"))) -gt "$(stat -c %Y "/var/lib/pacman/local/$pg-$(versao $pg)/desc")" ]; }
precisa() {
    [ -f "$R/antes/estado.txt" ] || { echo "Falta o \"antes\". Me avise."; exit 1; }
    [ "$(versao $pg)" = "$nova" ] || { echo "O Pure Glass instalado é o $(versao $pg), e não o $nova. Atualize antes:  sudo pacman -Syu"; exit 1; }
    no_uso || { echo "A versão nova ainda não entrou. Encerre a sessão, entre de novo e repita. Se já fez isso, me avise."; exit 1; }
}
anotar() {
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q $pg serraos-visual plasma-workspace kwin qt6-base dolphin mangohud linux-serraos mesa 2>/dev/null
        LC_ALL=C pacman -Qkk $pg 2>&1 | tail -n 1
        echo "Pacotes de prova: $(pacman -Qq | grep -E 'serraos.*(prova|mare)' | tr '\n' ' ' | grep . || echo nenhum)"
        serraos-pure-glass estado 2>/dev/null | grep -iE 'progresso|dock|miniatura|na tela|controle|bandeja|linha|transfer'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+|Vrr: *[a-zA-Z]+' | tr '\n' ' ')"
        echo "Tema: $(tema) · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)')"
        echo "Dock: $(ler_dock)"
        echo "Sino sempre à vista: $(grep -E '^shownItems=.*notifications' "$cfg/plasma-org.kde.plasma.desktop-appletsrc" >/dev/null && echo sim || echo não)"
        echo "Volume máximo aumentado: $(ler plasmaparc General RaiseMaximumVolume false)"
        python3 -I "$aqui/aparelhos.py"
        leituras
        f="/var/cache/pacman/pkg/$pg-$nova-x86_64.pkg.tar.zst"; [ -f "$f" ] && { [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$hash" ] && echo "Arquivo baixado: é o mesmo que foi ensaiado" || echo "Arquivo baixado: DIFERENTE do ensaiado"; }
        echo "Não perturbe: $(silencio)"
    } > "$D/estado.txt" 2>&1
}
ler_dock() { busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s 'panels().forEach(function (p) { if (p.location === "bottom") print("esconder: " + p.hiding + ", altura: " + p.height); });' 2>/dev/null | sed 's/^s "//; s/"$//; s/\\n//g'; }
limpo() { grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|Seen)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
    kglobalshortcutsrc) grep , ;; plasmaparc) grep -v '^RaiseMaximumVolume=false$' ;; kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;; *) cat ;; esac; }
comparar() { local f; for f in $arquivos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }

# em que saídas a leitura do Plasma chega sem o volume (as físicas) e em quais já vem com ele
leituras() { python3 -I - <<'P'
import json, subprocess
try: l = json.loads(subprocess.run(["pactl", "-f", "json", "list", "sinks"], capture_output=True, text=True).stdout or "[]")
except ValueError: l = []
for x in l: print("Leitura de", x["description"] + ":", "já com o volume" if x["properties"].get("monitor.channel-volumes") == "true" else "sem o volume")
P
}
# quem está tocando, com o volume de cada um. O que está tocando (o título) não sai
apps() { python3 -I - <<'P'
import json, subprocess
try: l = json.loads(subprocess.run(["pactl", "-f", "json", "list", "sink-inputs"], capture_output=True, text=True).stdout or "[]")
except ValueError: l = []
s = {}
for x in l:
    v = "/".join(sorted({c["value_percent"] for c in x["volume"].values()})); s[f"{x['properties'].get('application.name', '?')} {v}{' mudo' if x['mute'] else ''}{' pausado' if x.get('corked') else ''}"] = 1
print("Aplicativos: " + (" · ".join(s) or "nenhum tocando"))
P
}
em_uso() { python3 -I "$aqui/aparelhos.py" | grep '^Saída.*em uso' | sed 's/ · em uso//' || echo "Saída: não achei"; }
# anota quando cada aplicativo começa, pausa e volta, só enquanto a cena 3 está aberta
V=""
largar() { [ -n "$V" ] && kill "$V" 2>/dev/null; V=""; }
trap largar EXIT; trap 'exit 130' INT TERM HUP
vigiar() { python3 -I - "$R/fluxos.txt" <<'P' &
import json, subprocess, sys, time
ant = {}; f = open(sys.argv[1], "a", buffering=1)
while True:
    try: l = json.loads(subprocess.run(["pactl", "-f", "json", "list", "sink-inputs"], capture_output=True, text=True).stdout or "[]")
    except ValueError: l = []
    ag = {x["index"]: (x["properties"].get("application.name", "?"), "pausado" if x.get("corked") else "tocando", x["sink"]) for x in l}; t = time.time(); h = time.strftime("%H:%M:%S", time.localtime(t)) + f".{int(t % 1 * 10)}"
    for i, v in ag.items():
        if ant.get(i) != v: f.write(f"{h} {v[0]} (fluxo {i}): {v[1]}, saída {v[2]}\n")
    for i, v in ant.items():
        if i not in ag: f.write(f"{h} {v[0]} (fluxo {i}): saiu da lista\n")
    ant = ag; time.sleep(0.2)
P
V=$!; }
kl() { busctl --user --json=short call org.kde.klipper /klipper org.kde.klipper.klipper "$@" 2>/dev/null; }
# o que está copiado, ou o histórico, tem este texto do teste? Só responde sim ou não
copiado_e() { kl getClipboardContents | python3 -I -c 'import json,sys; sys.exit(json.load(sys.stdin)["data"][0] != sys.argv[1])' "$1" && echo sim || echo NÃO; }
guardado() { kl getClipboardHistoryMenu | python3 -I -c 'import json,sys; sys.exit(not any(x == sys.argv[1] for x in json.load(sys.stdin)["data"][0]))' "$1" && echo sim || echo NÃO; }
curto="Bilhete de teste do SerraOS"; longo="Roteiro de teste para uma caminhada na serra: sair cedo, seguir pela trilha das araucárias até o mirante, parar para o café e voltar pela estrada velha antes do fim da tarde."
sem_linha() { nota "Estado ($(date '+%H:%M:%S')): $(apps) · $(em_uso)"; echo "   Feche o painel, abra de novo em Aplicativos e ligue o alfinete."; pausa "Enter quando reabrir… "; sn "Depois de reabrir, a linha apareceu?"; }

case "${1:-}" in
antes)
    v=$(versao $pg); case "$v" in "$velha") ;; "$nova") echo "Você já tinha atualizado: anoto como está agora." ;; *) echo "O Pure Glass instalado é o ${v:-?}, e não o $velha. Nada foi feito. Me avise antes de seguir."; exit 1 ;; esac
    for x in python3 pactl bluetoothctl busctl; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Me avise."; exit 1; }; done
    [ -f "$aqui/aparelhos.py" ] || { echo "Falta o aparelhos.py ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/conferencia.sh" "$aqui/aparelhos.py" "$R/"
    anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/testes.txt"
    echo "Anotado:"; sed -n '/^Tema/,$p' "$R/antes/estado.txt" | sed 's/^/  · /'
    [ "$v" = "$nova" ] && exit 0
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois salve o que estiver aberto, encerre a sessão e entre de novo." ;;
copiar)
    precisa; nota "== copiar · $(date '+%H:%M:%S') · tema $(tema)"
    echo; echo "Vou copiar dois textos inventados. O seu histórico continua lá, abaixo deles."; pausa "Enter para copiar… "
    kl setClipboardContents s "$longo" >/dev/null; sleep 0.5; kl setClipboardContents s "$curto" >/dev/null; sleep 0.5; nota "Textos do teste no histórico: $(guardado "$curto"), $(guardado "$longo")"
    echo; echo "1. Abra a Área de transferência, no topo. Passe o mouse no segundo item, o da caminhada, e depois ande pelas setas do teclado."; pausa "Enter quando terminar… "
    sn "O primeiro item tem a barrinha na lateral, e o mouse deixa um fundo suave no segundo?"; sn "Nas setas do teclado, o anel aparece em volta do item?"
    echo; echo "2. Abra de novo, digite  caminhada  e aperte Enter."; pausa "Enter aqui quando terminar… "; nota "O Enter da busca copiou o texto certo: $(copiado_e "$longo")"
    echo "   Abra um editor vazio, como o KWrite, e cole com Ctrl+V. Depois pode fechar sem salvar."; pausa "Enter quando colar… "; sn "Colou o texto da caminhada, inteiro?"
    echo; echo "3. Abra de novo, passe o mouse em \"$curto\" e clique no lápis. No fim do texto, escreva  editado  (com um espaço antes) e clique em Salvar."; pausa "Enter quando salvar… "; nota "A edição foi guardada: $(guardado "$curto editado")"
    echo "   Agora edite de novo o mesmo item, escreva qualquer coisa e clique em Cancelar."; pausa "Enter quando cancelar… "; nota "O Cancelar não mudou o texto: $(guardado "$curto editado")"; sn "Salvar e Cancelar apareceram inteiros, sem corte?"
    echo; echo "4. Feche o painel e aperte Super+V, o atalho do histórico. Use uma seta e depois Esc."; pausa "Enter quando terminar… "; sn "Abriu a janela de sempre, e a seta funcionou sem clicar antes?"
    echo; echo "5. Para deixar como estava, abra a Área de transferência e apague os dois itens do teste na lixeira de cada um. Não use a vassoura, que limpa tudo."; pausa "Enter quando apagar… "; nota "Textos do teste ainda no histórico: $(guardado "$curto editado"), $(guardado "$curto"), $(guardado "$longo")"
    frase "Algo diferente? (Enter se não)" ;;
grade)
    precisa; nota "== grade · $(date '+%H:%M:%S') · tema $(tema)"
    echo; echo "1. Clique na seta da bandeja, no topo, e olhe a grade Notificações e status."; pausa "Enter quando olhar… "; sn "Os ícones menores e os nomes estão bons de ler?"; sn "O sino ficou só no topo, sem se repetir na grade?"
    echo; echo "2. Com a grade aberta, ande com as setas do teclado até a última linha."; pausa "Enter quando terminar… "; sn "O anel acompanhou até a última linha?"
    echo; echo "3. Entre em um item, como Configurações da tela, e volte pela seta do alto."; pausa "Enter quando voltar… "; sn "Entrou e voltou para a grade sem problema?"
    echo; echo "4. Ainda na grade, pare o mouse uns 2 segundos em um item dela. Depois pare em um ícone do topo, como o de Redes, sem clicar."; pausa "Enter quando terminar… "; sn "O ícone do topo ficou sem dica enquanto a grade estava aberta?"
    frase "Algum nome apareceu cortado? Se sim, qual, e a dica mostrou inteiro? (Enter se nenhum)"; frase "Algo diferente? (Enter se não)" ;;
pausa)
    precisa; nota "== pausa · $(date '+%H:%M:%S') · tema $(tema)"; python3 -I "$aqui/aparelhos.py" > "$R/som-antes.txt"; nota "No começo: $(em_uso)"; echo "-- cena aberta às $(date '+%H:%M:%S')" >> "$R/fluxos.txt"; vigiar
    echo; echo "1. Com o painel de Volume FECHADO e mais nada tocando, dê play em uma música no Elisa."; pausa "Enter com a música tocando… "; nota "$(apps)"
    echo "   Só agora abra Volume → Aplicativos e ligue o alfinete, no alto à direita."; pausa "Enter com o painel aberto… "; r=""; read -r -p "A linha do Elisa apareceu? (s/n) " r || r="?"; echo "A linha do Elisa apareceu? (s/n) $r" >> "$R/testes.txt"; case "$r" in n*|N*) sem_linha ;; esac
    sn "A chave \"Aumentar o volume máximo\" aparece inteira, sem corte?"
    echo "   Num trecho com som, pause o Elisa, conte 3 segundos olhando a barra, e dê play."; pausa "Enter depois do play… "; sn "Elisa: a linha sumiu na pausa?"; sn "Elisa: ela voltou junto com o som?"
    echo; echo "2. Pause o Elisa e dê play em um vídeo no Firefox, sem fechar o painel."; pausa "Enter com o vídeo tocando… "; nota "$(apps)"
    echo "   Faça o mesmo: pause, conte 3 segundos olhando a barra, e dê play."; pausa "Enter depois do play… "; sn "Firefox: a linha sumiu na pausa?"; sn "Firefox: ela voltou junto com o som?"
    echo; echo "3. Dê play também no Elisa. Com os dois tocando, pause só o Elisa."; pausa "Enter com o Elisa em pausa… "; nota "$(apps)"; sn "A linha do Elisa sumiu e a do Firefox continuou?"
    echo "   Com o Elisa ainda em pausa, abra a aba Dispositivos."; pausa "Enter quando olhar… "; sn "A linha da saída continuou se mexendo?"
    echo "   Volte à aba Aplicativos e dê play no Elisa."; pausa "Enter depois do play… "; sn "A linha do Elisa voltou?"; largar
    echo; echo "4. Solte o alfinete e feche o painel. Agora a tecla de volume."; pausa "Enter com o painel fechado… "; nota "Volume antes da tecla: $(em_uso)"
    echo "   Aperte UMA vez a tecla de baixar o volume. Espere o indicador sumir."; pausa "Enter quando sumir… "; nota "Depois de baixar ($(date '+%H:%M:%S')): $(em_uso)"; sn "O indicador apareceu no meio da tela?"
    echo "   Agora aperte UMA vez a tecla de aumentar."; pausa "Enter quando sumir… "; nota "Depois de aumentar ($(date '+%H:%M:%S')): $(em_uso)"; sn "O indicador apareceu de novo?"
    python3 -I "$aqui/aparelhos.py" > "$R/som-depois.txt"
    if d=$(diff "$R/som-antes.txt" "$R/som-depois.txt" | grep '^[<>]'); then nota "Diferente do começo desta cena (< antes, > agora):"; echo "$d" | tee -a "$R/testes.txt"; else nota "Som e aparelhos como no começo desta cena."; fi
    frase "Algo diferente? (Enter se não)" ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); anotar depois; mudou=$(comparar)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|serraos')
    D=$(journalctl --user -b --no-pager -o short 2>/dev/null | grep -E 'serraos-(controles|bandeja|indicador[a-z]*):|serraos/(controles|bandeja|indicador[a-z]*)|PainelControles|Moldura.qml|Dicas.qml' | grep -v COMMAND | tail -n 40)
    { echo "SerraOS · Piloto 05 · rodada 2 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Versão nova no Plasma em uso: $(no_uso && echo sim || echo NÃO)"
      echo; echo "== Testes"; cat "$R/testes.txt"; echo "(fim)"
      echo; echo "== Quando cada aplicativo tocou e pausou na cena 3"; cat "$R/fluxos.txt" 2>/dev/null; echo "(fim)"
      echo; echo "== Mudanças nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário nesta sessão (nada abaixo = nenhum)"; echo "$D"; echo "(fim)"; } > "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    for t in copiar grade pausa; do grep -q "^== $t " "$R/testes.txt" || echo "Falta a cena: $t. Se não for fazer agora, tudo bem, fica pendente."; done
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,7s/^# *//p' "$0"; exit 1 ;;
esac
