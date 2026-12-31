#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.14-1 no PC do Fernando (Piloto 04, rodada 3). No Konsole, sem sudo na frente:
#   conferencia.sh antes       antes de atualizar: anota versão, preferências, som, Bluetooth e brilho
#   conferencia.sh som         teste 1: Bluetooth e Volume
#   conferencia.sh paineis     teste 2: brilho do monitor e troca de painéis
#   conferencia.sh redes       teste 3: custo do painel Redes
#   conferencia.sh copia       teste 4: cancelar uma cópia
#   conferencia.sh fim         confere tudo e junta o arquivo para enviar
# Não instala, não reinicia, não grava a tela. Troca só o desenho dos controles, no teste de Redes, e devolve.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.14"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; pg=serraos-pure-glass;  nova=0.7.14-1; porta=8765; MB=400
TRECHO=${TRECHO:-20}; ASSENTA=5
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
modo() { [ "$(ler serraos-pure-glassrc Controles DoPlasma false)" = true ] && echo voltar || echo ativar; }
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
        serraos-pure-glass estado 2>/dev/null | grep -iE 'progresso|dock|miniatura|na tela|controle|bandeja'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+|Vrr: *[a-zA-Z]+' | tr '\n' ' ')"
        echo "Tema: $(tema) · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)')"
        echo "Dock: $(ler_dock)"
        echo "Sino sempre à vista: $(grep -E '^shownItems=.*notifications' "$cfg/plasma-org.kde.plasma.desktop-appletsrc" >/dev/null && echo sim || echo não)"
        echo "Volume máximo aumentado: $(ler plasmaparc General RaiseMaximumVolume false)"
        python3 -I "$aqui/aparelhos.py"
        echo "Não perturbe: $(silencio)"
    } > "$D/estado.txt" 2>&1
}
ler_dock() { busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s 'panels().forEach(function (p) { if (p.location === "bottom") print("esconder: " + p.hiding + ", altura: " + p.height); });' 2>/dev/null | sed 's/^s "//; s/"$//; s/\\n//g'; }
limpo() { grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|Seen)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
    kglobalshortcutsrc) grep , ;; plasmaparc) grep -v '^RaiseMaximumVolume=false$' ;; kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;; *) cat ;; esac; }
comparar() { local f; for f in $arquivos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }

S=""; T=""; V=""; MODO0=""
ao_sair() {
    trap '' INT TERM HUP
    [ -n "$MODO0" ] && [ "$(modo)" != "$MODO0" ] && serraos-pure-glass controles "$MODO0" >/dev/null
    for p in $T $V $S; do kill "$p" 2>/dev/null; done
}
trap ao_sair EXIT; trap 'exit 130' INT TERM HUP

ritmo() { echo "$1" > "$R/ritmo.novo"; mv -f "$R/ritmo.novo" "$R/ritmo"; }
abrir_copia() {
    mkdir -p "$R/copia"; rm -f "$HOME/SerraOS-0.7.14/andando" "$HOME/SerraOS-0.7.14/vigia.txt"; rm -f "$HOME/SerraOS-0.7.14/copia/arquivo-de-teste.bin" "$HOME/SerraOS-0.7.14/copia/arquivo-de-teste.bin.part"
    ritmo "$1"; python3 -I "$aqui/lento.py" $porta $MB "$R/ritmo" "$R/andando" & S=$!; sleep 1; kill -0 "$S" 2>/dev/null || { echo "A porta $porta está ocupada. Nada foi feito. Me avise."; S=""; exit 1; }
    dolphin --new-window --split "webdav://127.0.0.1:$porta/" "$R/copia" >/dev/null 2>&1 & disown
    echo "Abri o Dolphin com dois lados. À esquerda, um arquivo de mentira que só existe neste teste."
    echo "  Clique no arquivo da esquerda, Ctrl+C. Clique no vazio do lado direito, Ctrl+V."
}
espera_copia() { local k; for k in $(seq 300); do [ -f "$R/andando" ] && return 0; sleep 1; done; echo "A cópia não começou em 5 minutos. Parei aqui, sem mudar nada. Me avise."; exit 0; }
gpu_=$(for d in /sys/class/drm/card*/device; do [ -r "$d/gpu_busy_percent" ] && echo "$(cat "$d/mem_info_vram_total" 2>/dev/null || echo 0) $d/gpu_busy_percent"; done 2>/dev/null | sort -rn | head -n 1 | cut -d' ' -f2)
proc_() { awk '{print $14 + $15}' "/proc/$1/stat"; }
# medir CENA TRECHO SEGUNDOS: processador do Plasma e do KWin (ms por segundo) e uso da placa, no modo de agora
medir() {
    local p k a b c d t0 t1 g=0 n=0; p=$(pgrep -u "$(id -u)" -xo plasmashell); k=$(pgrep -u "$(id -u)" -xo kwin_wayland); t0=$(date +%s.%N); a=$(proc_ "$p"); b=$(proc_ "$k")
    if [ -n "$gpu_" ]; then for _ in $(seq "$3"); do g=$((g + $(cat "$gpu_"))); n=$((n + 1)); sleep 1; done; else sleep "$3"; fi
    c=$(proc_ "$p"); d=$(proc_ "$k"); t1=$(date +%s.%N)
    awk -v cena="$1" -v tr="$2" -v m="$(modo)" -v t0="$t0" -v t1="$t1" -v p=$((c - a)) -v k=$((d - b)) -v g=$g -v n=$n -v hz="$(getconf CLK_TCK)" 'BEGIN { s = t1 - t0; f = 1000 / hz / s; printf "%s %s %s %.3f %.3f %.2f %.2f %s\n", cena, tr, m, t0, t1, p * f, k * f, n ? sprintf("%.0f", g / n) : "-" }' | tee -a "$R/medidas.txt" >/dev/null
}
# Plasma, SerraOS, SerraOS, Plasma: cada par já sai nas duas ordens. A troca e os 5 segundos seguintes ficam fora da conta
serie() { local n=0 m; sed -i "/^$1 /d" "$R/medidas.txt"; for m in voltar ativar ativar voltar; do n=$((n + 1)); serraos-pure-glass controles $m >/dev/null; sleep $ASSENTA; medir "$1" $n "$TRECHO"; echo "  trecho $n de 4 pronto"; done; serraos-pure-glass controles ativar >/dev/null; }
nota_de() { python3 -I - "$1" "$2" "$3" <<'P'
import math, struct, sys, wave
arq, f, seg = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); n = 44100
um = b"".join(struct.pack("<h", int(2600 * math.sin(2 * math.pi * f * i / n) * (0.65 + 0.35 * math.sin(2 * math.pi * i / n)))) for i in range(n))
w = wave.open(arq, "wb"); w.setparams((1, 2, n, 0, "NONE", "")); w.writeframes(um * seg); w.close()
P
}
# dois sons fracos com nomes próprios, sem guardar volume para depois
tocar() {
    nota_de "$R/a.wav" 220 240; nota_de "$R/b.wav" 330 240
    PULSE_PROP='application.name="Teste A" state.restore-props=false' paplay --client-name="Teste A" --volume=26000 "$R/a.wav" >/dev/null 2>&1 & T="$!"
    PULSE_PROP='application.name="Teste B" state.restore-props=false' paplay --client-name="Teste B" --volume=26000 "$R/b.wav" >/dev/null 2>&1 & T="$T $!"; sleep 1
}
calar() { local p; for p in $T; do kill "$p" 2>/dev/null; done; T=""; }
mudos() { python3 -I - <<'P'
import json, subprocess
try: l = json.loads(subprocess.run(["pactl", "-f", "json", "list", "sink-inputs"], capture_output=True, text=True).stdout or "[]")
except ValueError: l = []
d = {x["properties"].get("application.name"): x["mute"] for x in l}
print(" · ".join(f"{n}: {'mudo' if d[n] else 'com som'}" if n in d else f"{n}: não achei" for n in ("Teste A", "Teste B")))
P
}
brilho() { python3 -I "$aqui/aparelhos.py" | grep '^Brilho' || echo "Brilho: o monitor não respondeu"; }

case "${1:-}" in
antes)
    v=$(versao $pg); case "$v" in 0.7.13-1) ;; "$nova") echo "Você já tinha atualizado: anoto como está agora." ;; *) echo "O Pure Glass instalado é o ${v:-?}, e não o 0.7.13-1. Nada foi feito. Me avise antes de seguir."; exit 1 ;; esac
    for x in python3 dolphin paplay pactl bluetoothctl ping; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Me avise."; exit 1; }; done
    for x in lento.py aparelhos.py vigia.py; do [ -f "$aqui/$x" ] || { echo "Falta o $x ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }; done
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/conferencia.sh" "$aqui/lento.py" "$aqui/aparelhos.py" "$aqui/vigia.py" "$R/"
    anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/testes.txt"; : > "$R/medidas.txt"
    echo "Anotado:"; sed -n '/^Tema/,$p' "$R/antes/estado.txt" | sed 's/^/  · /'
    [ "$v" = "$nova" ] && exit 0
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois salve o que estiver aberto, encerre a sessão e entre de novo." ;;
som)
    precisa; nota "== som · $(date '+%H:%M:%S') · tema $(tema)"; python3 -I "$aqui/aparelhos.py" > "$R/som-antes.txt"
    echo; echo "1. Bluetooth. Abra o painel do Bluetooth na bandeja e conecte os fones e o controle Xbox, os que tiver à mão."; pausa "Enter quando terminar… "
    frase "Quais aparelhos você usou?"; python3 -I "$aqui/aparelhos.py" | grep '^Bluetooth' | tee -a "$R/testes.txt"
    sn "Conectaram pelo painel, sem precisar repetir?"
    echo; echo "2. Volume. Abra o painel de Volume e, se conectou os fones, escolha-os como saída."; pausa "Enter quando terminar… "; python3 -I "$aqui/aparelhos.py" | grep 'Saída.*em uso' | tee -a "$R/testes.txt"
    sn "Legendas, seleção e o botão \"Testar…\" estão bons de ler?"
    echo; echo "3. Vou tocar dois sons fracos, \"Teste A\" e \"Teste B\". Com o painel de Volume aberto, vá em Aplicativos."; pausa "Enter para tocar… "; tocar
    sn "Ouviu o som na saída escolhida?"; sn "A linha fina se move dentro das duas barras?"
    echo "   Agora silencie só o Teste A, no alto-falante dele."; pausa "Enter quando silenciar… "; nota "Depois do seu clique: $(mudos)"; sn "A linha do Teste A sumiu e a do Teste B continuou?"; calar
    echo; echo "4. O aviso. Sem nada tocando, abra o Volume, aba Dispositivos, e ligue \"Aumentar o volume máximo\". Não mexa nos níveis."; pausa "Enter quando ligar… "
    sn "O aviso âmbar apareceu inteiro, bom de ler, e o painel cresceu junto?"; echo "   Feche o aviso no × e desligue a chave."; pausa "Enter quando desligar… "; sn "O × fechou só o aviso?"
    nota "Volume máximo aumentado: $(ler plasmaparc General RaiseMaximumVolume false)"
    echo; echo "5. Volte a saída e os aparelhos para como você usa."; pausa "Enter quando terminar… "; python3 -I "$aqui/aparelhos.py" > "$R/som-depois.txt"
    if d=$(diff "$R/som-antes.txt" "$R/som-depois.txt" | grep '^[<>]'); then nota "Diferente do começo deste teste (< antes, > agora):"; echo "$d" | tee -a "$R/testes.txt"; else nota "Som e aparelhos como no começo deste teste."; fi ;;
paineis)
    precisa; nota "== painéis · $(date '+%H:%M:%S') · tema $(tema)"; b0=$(brilho); nota "No começo: $b0"
    echo; echo "1. Abra \"Brilho e cor\" na bandeja e mova um pouco a barra do Dell. Espere a tela responder."; pausa "Enter quando a tela mudar… "; nota "Depois de mover: $(brilho)"; sn "O brilho do monitor mudou de verdade?"
    echo "   Devolva ao valor de antes: ${b0##* · }."; pausa "Enter quando devolver… "; nota "Devolvido: $(brilho)"
    echo; echo "2. Alterne umas três vezes entre Brilho, Redes, Volume e Notificações, clicando direto nos ícones da bandeja."; pausa "Enter quando terminar… "
    sn "Títulos e botões do alto ficaram iguais em todos?"; sn "Algum painel ficou cortado, fora do lugar ou com sobra vazia?"; sn "O Volume abriu mais alto e encolheu de um jeito que incomoda?"; frase "Algo diferente? (Enter se não)" ;;
redes)
    precisa; MODO0=ativar; serraos-pure-glass controles ativar >/dev/null; nota "== redes · $(date '+%H:%M:%S') · tema $(tema)"
    via=$(ip -4 route show default | awk '{print $3; exit}'); placa=$(ip -4 route show default | awk '{for (i = 1; i < NF; i++) if ($i == "dev") {print $(i + 1); exit}}'); [ -n "$via" ] || { nota "Sem rede. Nada foi medido."; exit 0; }
    case "$placa" in w*) nota "Conexão em uso: Wi-Fi" ;; *) nota "Conexão em uso: cabo" ;; esac
    nota "Adaptador de Wi-Fi: $(nmcli -t -f TYPE device 2>/dev/null | grep -q '^wifi$' && echo existe || echo 'não há')"
    echo; echo "Abra o painel Redes e clique no alfinete, no alto à direita, para ele ficar aberto."; echo "Volte aqui e aperte Enter. Depois não mexa em nada por 1 minuto e 45 segundos."; echo "O painel vai trocar de desenho sozinho; é o teste."; pausa "Enter com o painel fixado… "
    ping -q -i 0.1 -s 900 "$via" >/dev/null 2>&1 & V=$!; sleep 3; serie redes; kill "$V" 2>/dev/null; V=""
    sn "O painel Redes ficou aberto até o fim?"
    echo; echo "Agora solte o alfinete e feche o painel."; pausa "Enter com o painel fechado, e mais 25 segundos sem mexer… "; sleep $ASSENTA; medir fechado 5 "$TRECHO"; nota "A rede continua: $(ping -c 1 -W 3 "$via" >/dev/null 2>&1 && echo sim || echo NÃO)"; echo "Pronto." ;;
copia)
    precisa; nota "== cópia · $(date '+%H:%M:%S')"; abrir_copia 3; python3 -I "$aqui/vigia.py" "$R/vigia.txt" & V=$!; espera_copia
    echo; echo "A cópia começou e leva uns 2 minutos. Olhe a água no ícone do Dolphin, na Dock."; echo "Quando ela estiver perto da metade, cancele no aviso da cópia."
    # quem diz como acabou é o próprio Dolphin, pelo aviso da cópia. O pedaço já baixado pode ficar no destino: é o jeito dele de permitir retomar
    fim_=""; for k in $(seq 600); do fim_=$(grep 'fim ·' "$R/vigia.txt" 2>/dev/null | tail -n 1); [ -n "$fim_" ] && break; sleep 0.3; done
    peso() { find "$R/copia" -type f -printf '%s\n' | awk '{s += $1} END {printf "%d", s * 100 / ('"$MB"' * 1048576)}'; }
    p1=$(peso); sleep 2; p2=$(peso); kill "$V" 2>/dev/null; V=""
    case "$fim_" in *"código 1 "*) nota "Fim informado pelo Dolphin: cancelada" ;; *"código 0 "*) nota "Fim informado pelo Dolphin: terminou inteira" ;; "") nota "Sem fim em 3 minutos." ;; *) nota "Fim informado pelo Dolphin: outro" ;; esac
    nota "No destino ficou ${p2}% do arquivo$([ "$p1" = "$p2" ] && echo ', parado' || echo ', AINDA CRESCENDO')"; nota "O original continua lá: $(curl -fsI "http://127.0.0.1:$porta/arquivo-de-teste.bin" 2>/dev/null | grep -qi "content-length: $((MB << 20))" && echo sim || echo NÃO)"
    tail -n 5 "$R/vigia.txt" | sed 's/^/  /' >> "$R/testes.txt"
    sn "Ao cancelar, a água sumiu de onde estava, sem encher até o topo?"; echo "Pronto. Pode fechar a janela do Dolphin." ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); rm -f "$HOME/SerraOS-0.7.14/copia/arquivo-de-teste.bin" "$HOME/SerraOS-0.7.14/copia/arquivo-de-teste.bin.part" "$HOME/SerraOS-0.7.14/a.wav" "$HOME/SerraOS-0.7.14/b.wav"
    serraos-pure-glass controles ativar >/dev/null; sleep 1; anotar depois; mudou=$(comparar)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|dolphin|serraos')
    D=$(journalctl --user -b --no-pager -o short 2>/dev/null | grep -E 'serraos-(controles|mare|bandeja):|serraos/(controles|mare)|PainelControles|Moldura.qml' | grep -v COMMAND | tail -n 40)
    { echo "SerraOS · Piloto 04 · rodada 3 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Versão nova no Plasma em uso: $(no_uso && echo sim || echo NÃO)"
      echo; echo "== Medidas (cena, trecho, modo, início, fim, Plasma ms/s, KWin ms/s, placa de vídeo %)"; cat "$R/medidas.txt"
      awk '$1 == "redes" {n[$3]++; p[$3] += $6; k[$3] += $7; g[$3] += $8} END {for (m in n) printf "média %s: Plasma %.1f · KWin %.1f ms/s · placa %.0f%%\n", m == "voltar" ? "Plasma  " : "SerraOS ", p[m] / n[m], k[m] / n[m], g[m] / n[m]}' "$R/medidas.txt"; echo "(fim)"
      echo; echo "== Testes"; cat "$R/testes.txt"; echo "(fim)"
      echo; echo "== Mudanças nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário nesta sessão (nada abaixo = nenhum)"; echo "$D"; echo "(fim)"; } > "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado, com os controles do SerraOS."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    for t in som painéis redes cópia; do grep -q "^== $t " "$R/testes.txt" || echo "Falta o teste: $t. Se não for fazer agora, tudo bem, fica pendente."; done
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,9s/^# *//p' "$0"; exit 1 ;;
esac
