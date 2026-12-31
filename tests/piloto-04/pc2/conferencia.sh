#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.15-1 no PC do Fernando (Volume e bandeja, rodada 2). No Konsole, sem sudo na frente:
#   conferencia.sh antes       antes de atualizar: anota versão, preferências, som e Bluetooth
#   conferencia.sh musica      cena 1: a linha do som nos aplicativos
#   conferencia.sh saidas      cena 2: a linha nas saídas de som, e o indicador no meio da tela
#   conferencia.sh bandeja     cena 3: troca de painéis e dicas
#   conferencia.sh fim         confere tudo e junta o arquivo para enviar
# Não instala, não reinicia, não grava tela nem som. Só lê, e toca um som fraco na cena 1.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.15"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; pg=serraos-pure-glass; nova=0.7.15-1; velha=0.7.14-1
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
        serraos-pure-glass estado 2>/dev/null | grep -iE 'progresso|dock|miniatura|na tela|controle|bandeja|linha'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+|Vrr: *[a-zA-Z]+' | tr '\n' ' ')"
        echo "Tema: $(tema) · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)')"
        echo "Dock: $(ler_dock)"
        echo "Sino sempre à vista: $(grep -E '^shownItems=.*notifications' "$cfg/plasma-org.kde.plasma.desktop-appletsrc" >/dev/null && echo sim || echo não)"
        echo "Volume máximo aumentado: $(ler plasmaparc General RaiseMaximumVolume false)"
        python3 -I "$aqui/aparelhos.py"
        leituras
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
T=""
calar() { [ -n "$T" ] && kill "$T" 2>/dev/null; T=""; }
trap calar EXIT; trap 'exit 130' INT TERM HUP
tocar() {
    python3 -I - "$R/a.wav" <<'P'
import math, struct, sys, wave
n = 44100; um = b"".join(struct.pack("<h", int(3000 * math.sin(2 * math.pi * 220 * i / n) * (0.55 + 0.45 * math.sin(2 * math.pi * i / n)))) for i in range(n))
w = wave.open(sys.argv[1], "wb"); w.setparams((1, 2, n, 0, "NONE", "")); w.writeframes(um * 240); w.close()
P
    PULSE_PROP='application.name="Teste A" state.restore-props=false' paplay --client-name="Teste A" --volume=26214 "$R/a.wav" >/dev/null 2>&1 & T=$!; sleep 1
}

case "${1:-}" in
antes)
    v=$(versao $pg); case "$v" in "$velha") ;; "$nova") echo "Você já tinha atualizado: anoto como está agora." ;; *) echo "O Pure Glass instalado é o ${v:-?}, e não o $velha. Nada foi feito. Me avise antes de seguir."; exit 1 ;; esac
    for x in python3 paplay pactl bluetoothctl; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Me avise."; exit 1; }; done
    [ -f "$aqui/aparelhos.py" ] || { echo "Falta o aparelhos.py ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/conferencia.sh" "$aqui/aparelhos.py" "$R/"
    anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/testes.txt"
    echo "Anotado:"; sed -n '/^Tema/,$p' "$R/antes/estado.txt" | sed 's/^/  · /'
    [ "$v" = "$nova" ] && exit 0
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois salve o que estiver aberto, encerre a sessão e entre de novo." ;;
musica)
    precisa; nota "== música · $(date '+%H:%M:%S') · tema $(tema)"; nota "$(em_uso)"
    echo; echo "1. Deixe uma música pronta para tocar, mas PARADA, no Firefox ou onde você costuma ouvir."
    echo "   Abra Volume → Aplicativos e clique no alfinete, no alto à direita, para o painel ficar aberto."; pausa "Enter quando estiver pronto… "
    echo "   Agora dê play, sem fechar o painel."; pausa "Enter com a música tocando… "; nota "No começo: $(apps)"
    sn "A linha apareceu na barra do aplicativo, sem você reabrir o painel?"
    echo; echo "2. Na aba Aplicativos, ponha esse aplicativo em 40%. Se ficar baixo, aumente a saída, não o aplicativo."; pausa "Enter em 40%… "; nota "$(apps)"
    sn "Dá para ver a linha se mexer, maior nos trechos fortes e menor nos fracos?"
    echo "   Pause a música, olhe a barra, e dê play de novo."; pausa "Enter depois do play… "; sn "A linha sumiu na pausa e voltou no play?"
    echo "   Agora ponha em 55%."; pausa "Enter em 55%… "; nota "$(apps)"; sn "Em 55% a linha continua boa de acompanhar, sem ficar grudada no botão?"
    echo; echo "3. Troque a música por um vídeo com alguém falando. O painel pode continuar aberto."; pausa "Enter com o vídeo tocando… "; nota "$(apps)"; sn "Na fala, a linha acompanha a voz e para nos silêncios?"
    echo; echo "4. Com o vídeo ou a música tocando, vou tocar junto um som fraco chamado \"Teste A\"."; pausa "Enter para tocar… "; tocar; sn "Apareceu a barra do Teste A, com a linha dela se mexendo?"
    echo "   Silencie só o Teste A, no alto-falante dele."; pausa "Enter quando silenciar… "; nota "$(apps)"; sn "A linha do Teste A sumiu e a do outro continuou?"; calar
    echo; echo "5. Devolva o aplicativo ao volume do começo ($(grep '^No começo: Aplicativos' "$R/testes.txt" | tail -n 1 | sed 's/^No começo: Aplicativos: //'))."; pausa "Enter quando devolver… "; nota "No fim: $(apps)"
    frase "Algo diferente? (Enter se não)" ;;
saidas)
    precisa; nota "== saídas · $(date '+%H:%M:%S') · tema $(tema)"; python3 -I "$aqui/aparelhos.py" > "$R/som-antes.txt"; nota "No começo: $(em_uso)"
    echo; echo "1. Deixe a música tocando e abra Volume → Dispositivos, com o alfinete ligado."
    echo "   Para cada saída que tiver à mão (analógica, Dell, fones Philips): pause, escolha a saída, deixe num volume confortável e dê play."; k=0
    while [ $k -lt 4 ]; do
        k=$((k + 1)); pausa "Enter com a música tocando na saída $k… "; s=$(em_uso); nota "$s"; nota "$(apps)"; sn "Nesta saída, a linha acompanha o som, sem ficar presa ao botão?"
        r=""; read -r -p "Quer testar outra saída? (s/n) " r || r=n; case "$r" in s*|S*) ;; *) break ;; esac
    done
    echo "   Volte para a saída do começo: $(grep '^No começo: Saída' "$R/testes.txt" | tail -n 1 | sed 's/^No começo: Saída: //')"; pausa "Enter quando voltar… "
    echo; echo "2. O indicador no meio da tela. Solte o alfinete e feche o painel."; pausa "Enter com o painel fechado… "; nota "Volume antes da tecla: $(em_uso)"
    echo "   Aperte UMA vez a tecla de baixar o volume. Espere o indicador sumir."; pausa "Enter quando sumir… "; nota "Depois de baixar ($(date '+%H:%M:%S')): $(em_uso)"; sn "O indicador apareceu?"
    echo "   Agora aperte UMA vez a tecla de aumentar."; pausa "Enter quando sumir… "; nota "Depois de aumentar ($(date '+%H:%M:%S')): $(em_uso)"; sn "O indicador apareceu de novo?"
    python3 -I "$aqui/aparelhos.py" > "$R/som-depois.txt"
    if d=$(diff "$R/som-antes.txt" "$R/som-depois.txt" | grep '^[<>]'); then nota "Diferente do começo desta cena (< antes, > agora):"; echo "$d" | tee -a "$R/testes.txt"; else nota "Som e aparelhos como no começo desta cena."; fi
    frase "Algo diferente? (Enter se não)" ;;
bandeja)
    precisa; nota "== bandeja · $(date '+%H:%M:%S') · tema $(tema)"
    echo; echo "1. Clique em Volume → Redes → sino → Volume, duas vezes depressa. Depois repita devagar, parando uns 2 segundos em cada ícone antes de clicar."; pausa "Enter quando terminar… "
    sn "Cada painel abriu no primeiro clique?"; sn "Apareceu alguma dica por cima do painel aberto?"
    echo; echo "2. Com o Volume aberto em Dispositivos, pare o ponteiro uns 2 segundos no ícone de Redes, sem clicar. Depois desça direto e clique na aba Aplicativos."; pausa "Enter quando terminar… "; sn "A aba respondeu no primeiro clique?"
    echo; echo "3. Ligue o alfinete e passe devagar pelos ícones da bandeja. Depois pare o ponteiro em cima do próprio alfinete."; pausa "Enter quando terminar… "; sn "Com o painel fixado, os ícones ficaram sem dica?"; sn "No alfinete, a dica \"Manter aberta\" apareceu?"
    echo; echo "4. Solte o alfinete, feche o painel, tire o ponteiro da bandeja e volte a parar em um ícone."; pausa "Enter quando terminar… "; sn "Com tudo fechado, a dica do ícone voltou a aparecer?"
    frase "Algo diferente? (Enter se não)" ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); rm -f "$HOME/SerraOS-0.7.15/a.wav"; anotar depois; mudou=$(comparar)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|serraos')
    D=$(journalctl --user -b --no-pager -o short 2>/dev/null | grep -E 'serraos-(controles|bandeja|indicador[a-z]*):|serraos/(controles|bandeja|indicador[a-z]*)|PainelControles|Moldura.qml|Dicas.qml' | grep -v COMMAND | tail -n 40)
    { echo "SerraOS · Volume e bandeja · rodada 2 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Versão nova no Plasma em uso: $(no_uso && echo sim || echo NÃO)"
      echo; echo "== Testes"; cat "$R/testes.txt"; echo "(fim)"
      echo; echo "== Mudanças nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário nesta sessão (nada abaixo = nenhum)"; echo "$D"; echo "(fim)"; } > "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    for t in música saídas bandeja; do grep -q "^== $t " "$R/testes.txt" || echo "Falta a cena: $t. Se não for fazer agora, tudo bem, fica pendente."; done
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,8s/^# *//p' "$0"; exit 1 ;;
esac
