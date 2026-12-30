#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.13-1 no PC do Fernando (Maré, rodada 3). No Konsole, sem sudo na frente:
#   conferencia.sh antes       antes de atualizar: anota versão e preferências
#   conferencia.sh mesa        teste 1: a cópia com a Dock à vista
#   conferencia.sh jogo        teste 2: a mesma cópia com um jogo aberto
#   conferencia.sh fim         confere tudo e junta o arquivo para enviar
# Não instala, não reinicia, não grava a tela. Troca só a barra da Dock e, por instantes, as animações do Plasma; devolve as duas.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.13"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; pg=serraos-pure-glass;  nova=0.7.13-1; porta=8765; MB=400
TRECHO=${TRECHO:-15}; TRECHO_JOGO=${TRECHO_JOGO:-20}; ASSENTA=5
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
modo() { [ "$(ler serraos-pure-glassrc Progresso DoPlasma false)" = true ] && echo voltar || echo ativar; }
no_uso() { local p; p=$(pgrep -u "$(id -u)" -xo plasmashell) && [ $(($(date +%s) - $(ps -o etimes= -p "$p"))) -gt "$(stat -c %Y "/var/lib/pacman/local/$pg-$(versao $pg)/desc")" ]; }
precisa() {
    [ -f "$R/antes/estado.txt" ] || { echo "Falta o \"antes\". Me avise."; exit 1; }
    [ "$(versao $pg)" = "$nova" ] || { echo "O Pure Glass instalado é o $(versao $pg), e não o $nova. Atualize antes:  sudo pacman -Syu"; exit 1; }
    no_uso || { echo "A Dock nova ainda não entrou. Encerre a sessão, entre de novo e repita. Se já fez isso, me avise."; exit 1; }
}
# a chave das animações como está no arquivo do usuário, e não o valor herdado: vazio = nunca escolhida
animacao() { awk -F= '/^\[/{g=$0} g=="[KDE]" && $1=="AnimationDurationFactor"{print $2; exit}' "$cfg/kdeglobals" 2>/dev/null; }
animar() { if [ -n "$1" ]; then kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor "$1"; else kwriteconfig6 --notify --file kdeglobals --group KDE --key AnimationDurationFactor --delete; fi; }
anotar() {
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q $pg serraos-visual plasma-workspace kwin qt6-base dolphin mangohud linux-serraos mesa 2>/dev/null
        LC_ALL=C pacman -Qkk $pg 2>&1 | tail -n 1
        echo "Pacotes de prova: $(pacman -Qq | grep -E 'serraos.*(prova|mare)' | tr '\n' ' ' | grep . || echo nenhum)"
        serraos-pure-glass estado 2>/dev/null | grep -iE 'progresso|dock|miniatura|na tela'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+|Vrr: *[a-zA-Z]+' | tr '\n' ' ')"
        echo "Tema: $(tema) · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)')"
        echo "Animações: $(animacao | grep . || echo 'padrão (nunca escolhida)')"
        echo "Dock: $(ler_dock)"
        echo "Não perturbe: $(silencio)"
    } > "$D/estado.txt" 2>&1
}
ler_dock() { busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s 'panels().forEach(function (p) { if (p.location === "bottom") print("esconder: " + p.hiding + ", altura: " + p.height); });' 2>/dev/null | sed 's/^s "//; s/"$//; s/\\n//g'; }
limpo() { grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|Seen)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
    kglobalshortcutsrc) grep , ;; kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;; *) cat ;; esac; }
comparar() { local f; for f in $arquivos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }

S=""; MODO0=""; ANIM0=""; MEXEU=""
ao_sair() {
    trap '' INT TERM HUP
    [ -n "$MODO0" ] && [ "$(modo)" != "$MODO0" ] && serraos-pure-glass progresso "$MODO0" >/dev/null
    [ -n "$MEXEU" ] && { animar "$ANIM0"; rm -f "$HOME/SerraOS-0.7.13/animacao-antes"; }
    [ -n "$S" ] && kill "$S" 2>/dev/null
}
trap ao_sair EXIT; trap 'exit 130' INT TERM HUP

ritmo() { echo "$1" > "$R/ritmo.novo"; mv -f "$R/ritmo.novo" "$R/ritmo"; }
abrir_copia() {
    mkdir -p "$R/copia"; rm -f "$HOME/SerraOS-0.7.13/andando"; rm -f "$HOME/SerraOS-0.7.13/copia/arquivo-de-teste.bin" "$HOME/SerraOS-0.7.13/copia/arquivo-de-teste.bin.part"
    ritmo "$1"; python3 -I "$aqui/lento.py" $porta $MB "$R/ritmo" "$R/andando" & S=$!; sleep 1; kill -0 "$S" 2>/dev/null || { echo "A porta $porta está ocupada. Nada foi feito. Me avise."; S=""; exit 1; }
    dolphin --new-window --split "webdav://127.0.0.1:$porta/" "$R/copia" >/dev/null 2>&1 & disown
    echo "Abri o Dolphin com dois lados. À esquerda, um arquivo de mentira que só existe neste teste."
    echo "  Clique no arquivo da esquerda, Ctrl+C. Clique no vazio do lado direito, Ctrl+V."
}
espera_copia() { local k; for k in $(seq 300); do [ -f "$R/andando" ] && return 0; sleep 1; done; echo "A cópia não começou em 5 minutos. Parei aqui, sem mudar nada. Me avise."; exit 0; }
fim_da_copia() { local k; ritmo 200; for k in $(seq 40); do [ -f "$R/copia/arquivo-de-teste.bin" ] && [ "$(stat -c %s "$R/copia/arquivo-de-teste.bin")" = $((MB << 20)) ] && { nota "A cópia terminou inteira."; return; }; sleep 0.5; done; nota "A cópia não terminou."; }
gpu_=$(for d in /sys/class/drm/card*/device; do [ -r "$d/gpu_busy_percent" ] && echo "$(cat "$d/mem_info_vram_total" 2>/dev/null || echo 0) $d/gpu_busy_percent"; done 2>/dev/null | sort -rn | head -n 1 | cut -d' ' -f2)
proc_() { awk '{print $14 + $15}' "/proc/$1/stat"; }
# medir CENA TRECHO SEGUNDOS: processador do Plasma e do KWin (ms por segundo) e uso da placa, no modo de agora
medir() {
    local p k a b c d t0 t1 g=0 n=0; p=$(pgrep -u "$(id -u)" -xo plasmashell); k=$(pgrep -u "$(id -u)" -xo kwin_wayland); t0=$(date +%s.%N); a=$(proc_ "$p"); b=$(proc_ "$k")
    if [ "$1" = mesa ] && [ -n "$gpu_" ]; then for _ in $(seq "$3"); do g=$((g + $(cat "$gpu_"))); n=$((n + 1)); sleep 1; done; else sleep "$3"; fi
    c=$(proc_ "$p"); d=$(proc_ "$k"); t1=$(date +%s.%N)
    awk -v cena="$1" -v tr="$2" -v m="$(modo)" -v t0="$t0" -v t1="$t1" -v p=$((c - a)) -v k=$((d - b)) -v g=$g -v n=$n -v hz="$(getconf CLK_TCK)" 'BEGIN { s = t1 - t0; f = 1000 / hz / s; printf "%s %s %s %.3f %.3f %.2f %.2f %s\n", cena, tr, m, t0, t1, p * f, k * f, n ? sprintf("%.0f", g / n) : "-" }' | tee -a "$R/medidas.txt" >/dev/null
}
# Plasma, Maré, Maré, Plasma: cada par já sai nas duas ordens. A troca e os 5 segundos seguintes ficam fora da conta
serie() { local n=0 m; sed -i "/^$1 /d" "$R/medidas.txt"; for m in voltar ativar ativar voltar; do n=$((n + 1)); serraos-pure-glass progresso $m >/dev/null; sleep $ASSENTA; medir "$1" $n "$2"; [ "$1" = mesa ] && echo "  trecho $n de 4 pronto"; done; serraos-pure-glass progresso ativar >/dev/null; }
som() { python3 -I - "$R/som.wav" "$@" <<'P'
import math, struct, sys, wave
w = wave.open(sys.argv[1], "wb"); w.setparams((1, 2, 44100, 0, "NONE", "")); b = b""
for f in sys.argv[2:]: b += b"".join(struct.pack("<h", int(9000 * math.sin(2 * math.pi * float(f) * i / 44100) * min(1, i / 900, (11000 - i) / 900))) for i in range(11000))
w.writeframes(b); w.close()
P
timeout 5 pw-play "$R/som.wav" >/dev/null 2>&1; }
registro() { find "$HOME" -maxdepth 1 -name '*_20??-??-??_??-??-??.csv' -newer "$R/andando" 2>/dev/null | sort | tail -n 1; }

case "${1:-}" in
antes)
    v=$(versao $pg); case "$v" in 0.7.11-1|0.7.12-1|0.7.13-1) ;; *) echo "O Pure Glass instalado é o ${v:-?}, e não o 0.7.11-1 nem o 0.7.12-1. Nada foi feito. Me avise antes de seguir."; exit 1 ;; esac
    for x in python3 dolphin pw-play; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Me avise."; exit 1; }; done
    for x in lento.py resumo.py; do [ -f "$aqui/$x" ] || { echo "Falta o $x ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }; done
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/conferencia.sh" "$aqui/lento.py" "$aqui/resumo.py" "$R/"
    anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/testes.txt"; : > "$R/medidas.txt"
    echo "Anotado:"; grep -E '^(Tema|Vidro|Animações|Dock:|Não perturbe)' "$R/antes/estado.txt" | sed 's/^/  · /'
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois salve o que estiver aberto, encerre a sessão e entre de novo." ;;
mesa)
    precisa; MODO0=ativar; nota "== mesa · $(date '+%H:%M:%S') · tema $(tema)"; serraos-pure-glass progresso ativar >/dev/null
    abrir_copia 2; espera_copia; echo; echo "A cópia começou. Agora não mexa no mouse nem no teclado por 1 minuto e meio."; echo "A Dock vai trocar sozinha entre a barra verde e a Maré. Deixe a Dock à vista."; sleep 4
    serie mesa "$TRECHO"; ritmo 0.8; som 660 880; echo; echo "Medi. Agora é com você, olhando o ícone do Dolphin na Dock."
    sn "Agora está a Maré?"; sn "A água e o reflexo se movem de um jeito fluido?"
    echo; echo "Pause a cópia no aviso dela (o botão de pausa) e olhe a Dock uns 5 segundos."; pausa "Enter quando tiver olhado… "; sn "A água ficou parada?"
    echo; echo "Continue a cópia no mesmo aviso."; pausa "Enter quando tiver olhado… "; sn "A água voltou a se mexer, sem salto?"
    echo; echo "Vou desligar as animações do Plasma por alguns segundos e ligar de novo. Olhe a Dock."; ANIM0=$(animacao); echo "$ANIM0" > "$R/animacao-antes"; MEXEU=1; desl=$(date '+%H:%M:%S'); animar 0; sleep 4; medir parada 1 10
    nota "Animações desligadas às $desl; nos 10 s seguintes, Plasma e KWin (ms/s): $(awk '$1 == "parada" {p = $6; k = $7} END {print p, k}' "$R/medidas.txt")"
    sn "Sem animações: a onda e o reflexo pararam?"; animar "$ANIM0"; MEXEU=""; rm -f "$HOME/SerraOS-0.7.13/animacao-antes"; sleep 2; nota "Animações de volta: $(animacao | grep . || echo 'padrão')"; sn "A água voltou a se mexer?"
    fim_da_copia; echo "Pronto. Pode fechar a janela do Dolphin." ;;
jogo)
    precisa; MODO0=ativar; nota "== jogo · $(date '+%H:%M:%S') · tema $(tema)"; serraos-pure-glass progresso ativar >/dev/null
    frase "Qual jogo?"; abrir_copia 0.06; espera_copia
    echo; echo "A cópia começou, bem devagar: ela só anda de verdade durante a medida."
    echo "  1. Abra o jogo pela Steam, em tela cheia, e pare num lugar tranquilo, sem menu aberto."
    echo "  2. Aperte Shift ESQUERDO + F2. Você ouve dois toques: começou."
    echo "  3. Não mexa em nada por 2 minutos, até ouvir três toques."
    echo "  4. Aperte Shift esquerdo + F2 de novo e volte para a área de trabalho, sem fechar o jogo ainda."
    log=""; for k in $(seq 900); do log=$(registro); [ -n "$log" ] && [ "$(wc -l < "$log")" -gt 60 ] && break; log=""; sleep 1; done
    [ -n "$log" ] || { nota "O registro dos quadros não apareceu em 15 minutos. Nada foi medido."; fim_da_copia; exit 0; }
    sleep 1; som 660 880; ritmo 2; sleep 3; serie jogo "$TRECHO_JOGO"; sleep 1; cp -p "$log" "$R/quadros.csv"; ritmo 0.4; som 660 880 1100
    gamemoded -s 2>/dev/null | head -n 1 >> "$R/testes.txt"; echo; echo "Medi. Responda quando voltar:"
    sn "Na Dock está só a Maré, sem a barra verde?"; sn "A cópia aparece na Dock no ponto certo (igual à porcentagem do aviso)?"; sn "Houve travada ou engasgo no jogo?"; sn "Os controles responderam normalmente?"; frase "Algo diferente? (Enter se não)"
    fim_da_copia; echo "Pronto. Pode fechar o jogo e a janela do Dolphin." ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); rm -f "$HOME/SerraOS-0.7.13/copia/arquivo-de-teste.bin" "$HOME/SerraOS-0.7.13/som.wav"
    # o registro do MangoHud nasce na pasta pessoal: vai para a pasta do teste, que é apagada no fim
    find "$HOME" -maxdepth 1 -name '*_20??-??-??_??-??-??*.csv' -newer "$R/desde" -exec mv -t "$R" {} + 2>/dev/null
    # só existe se o teste foi interrompido com as animações desligadas e a volta não chegou a acontecer
    [ -f "$R/animacao-antes" ] && { animar "$(cat "$R/animacao-antes")"; rm -f "$HOME/SerraOS-0.7.13/animacao-antes"; nota "O fim devolveu as animações."; }
    serraos-pure-glass progresso ativar >/dev/null; sleep 1; anotar depois; mudou=$(comparar)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|dolphin|serraos')
    D=$(journalctl --user -b --no-pager -o short 2>/dev/null | grep -E 'serraos-mare:|serraos/mare' | grep -v COMMAND | tail -n 40)
    { echo "SerraOS · Maré na Dock · rodada 3 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Dock nova no Plasma em uso: $(no_uso && echo sim || echo NÃO)"
      echo; echo "== Medidas"; python3 -I "$aqui/resumo.py" "$R" $([ -f "$R/quadros.csv" ] && echo "$R/quadros.csv"); echo; cat "$R/medidas.txt"; echo "(fim)"
      echo; echo "== Testes"; cat "$R/testes.txt"; echo "(fim)"
      echo; echo "== Mudanças nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário da Maré nesta sessão (nada abaixo = nenhum)"; echo "$D"; echo "(fim)"; } > "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado, com a Maré na Dock."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    for t in mesa jogo; do grep -q "^$t " "$R/medidas.txt" || echo "Falta o teste: $t. Se não for fazer agora, tudo bem, fica pendente."; done
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,7s/^# *//p' "$0"; exit 1 ;;
esac
