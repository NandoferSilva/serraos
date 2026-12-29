#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.9-1 no PC do Fernando (Piloto 02, rodada 4). No Konsole, sem sudo na frente:
#   r4.sh antes     antes de atualizar: anota som, versão e preferências
#   r4.sh sumiu     só se o indicador não aparecer: guarda hora e diário
#   r4.sh mudo      com o vídeo tocando: acompanha o som de verdade e devolve o nível
#   r4.sh fim       confere tudo e junta o arquivo para enviar
# Não instala, não reinicia e não muda teclas nem preferências. Entre "antes" e "fim", o Plasma anota os indicadores no diário.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.9"; cfg="$HOME/.config"; pg=serraos-pure-glass; velha=0.7.8-1; nova=0.7.9-1; regra="$cfg/QtProject/qtlogging.ini"
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc plasmaparc kdedefaults/plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
versao() { pacman -Q "$1" 2>/dev/null | cut -d' ' -f2; }
nivel() { LC_ALL=C pactl get-$1-volume "@DEFAULT_${1^^}@" 2>/dev/null | grep -o '[0-9]*%' | head -n 1; }
mudo() { case "$(LC_ALL=C pactl get-$1-mute "@DEFAULT_${1^^}@" 2>/dev/null)" in *yes) echo mudo ;; *no) echo ativo ;; *) echo "?" ;; esac; }
aparelho() { LC_ALL=C pactl get-default-$1 2>/dev/null; }
niveis() { echo "saída: $(aparelho sink) · $(nivel sink) · $(mudo sink)"; echo "entrada: $(aparelho source) · $(nivel source) · $(mudo source)"; }
diario() { journalctl --user -b --no-pager -o short-precise 2>/dev/null | grep -E 'serraos-indicadores:|org/serraos/indicadores|GlobalConfig|sem os indicadores do SerraOS'; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g; s/lugar=.*/lugar=(cidade, omitida)/" "$1"; }
anotar() {
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    niveis > "$D/niveis"
    { echo "== $1 · $(date '+%d/%m/%Y %H:%M:%S')"; pacman -Q $pg serraos-visual plasma-workspace plasma-pa kwin qt6-base 2>/dev/null
      LC_ALL=C pacman -Qkk $pg 2>&1 | tail -n 1; serraos-pure-glass estado 2>/dev/null | grep -iE 'bandeja|dock:|na tela|Central de Controle|^Transpar'; cat "$D/niveis"; } > "$D/estado.txt" 2>&1
}
limpo() { grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|GlobalMute)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
    kglobalshortcutsrc) grep , ;; kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;; *) cat ;; esac; }
comparar() { local f; for f in $arquivos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }

case "${1:-}" in
antes)
    v=$(versao $pg); [ "$v" = "$velha" ] || { echo "O Pure Glass instalado é o ${v:-?}, e não o $velha. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    pacman -Q serraos-prova-indicadores >/dev/null 2>&1 && { echo "A prova dos indicadores ainda está instalada. Me avise antes de seguir."; exit 1; }
    mkdir -p "$R" "$cfg/QtProject"; anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/sumiu.txt"; : > "$R/mudo.txt"
    if [ ! -f "$R/regra-antes" ] && [ ! -f "$R/regra-ausente" ]; then
        if [ -f "$regra" ]; then cp -p "$regra" "$R/regra-antes"; else : > "$R/regra-ausente"; fi
        [ -s "$regra" ] && grep -q '^\[Rules\]' "$regra" && sed -i 's/^\[Rules\]$/[Rules]\nserraos.indicadores.debug=true/' "$regra" || printf '[Rules]\nserraos.indicadores.debug=true\n' >> "$regra"
    fi
    echo "Anotado:"; while read -r l; do echo "  · $l"; done < "$R/antes/niveis"
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois reinicie o PC." ;;
sumiu)
    mkdir -p "$R"; { echo "== $(date '+%d/%m/%Y %H:%M:%S') · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"; niveis
        echo "Serviço de som do KDE: $(busctl --user get-property org.kde.kded6 /modules/audioshortcutsservice org.kde.plasma.audioshortcuts contextConnected 2>/dev/null)"
        echo "Diário:"; journalctl --user -b --no-pager -o short-precise 2>/dev/null | grep -iE 'serraos-indicadores|GlobalConfig|audioshortcuts|osdService|plasma-pa|pulseaudio|kded6|plasmashell' | tail -n 80; echo "(fim)"; } >> "$R/sumiu.txt"
    sem_nomes "$R/sumiu.txt"; echo "Guardado. Agora aperte a tecla de volume mais duas vezes, com calma, e me conte se apareceu em alguma." ;;
mudo)
    [ -f "$R/antes/niveis" ] || { echo "Falta o \"antes\". Me avise."; exit 1; }
    s=$(aparelho sink); n0=$(nivel sink); m0=$(mudo sink); [ -n "$n0" ] || { echo "Não achei a saída de som. Nada foi feito."; exit 1; }
    [ "$m0" = ativo ] || { echo "O som está mudo agora. Ative-o e rode de novo."; exit 1; }
    echo "== $(date '+%H:%M:%S') · começo: $n0, $m0 · Firefox tocando: $(LC_ALL=C pactl list sink-inputs 2>/dev/null | grep -A40 'Corked: no' | grep -qi 'application.name = "Firefox"' && echo sim || echo 'não vi')" >> "$R/mudo.txt"
    echo "Som agora: $n0, $m0. Estou acompanhando."
    ( a="$n0, $m0"; while sleep 0.2; do b="$(nivel sink), $(mudo sink)"; [ "$a" = "$b" ] || { echo "$(date '+%H:%M:%S.%3N')  $b" >> "$R/mudo.txt"; a=$b; }; done ) & w=$!
    trap 'kill $w 2>/dev/null' EXIT
    read -r -p "Vá ao vídeo, aperte Mudo, olhe o indicador, aperte Mudo de novo. Depois volte aqui e aperte Enter… " _ || true
    kill $w 2>/dev/null; trap - EXIT; echo "fim do teste: $(nivel sink), $(mudo sink)" >> "$R/mudo.txt"
    if [ "$(aparelho sink)" = "$s" ]; then [ "$(nivel sink)" = "$n0" ] || pactl set-sink-volume "$s" "$n0"; [ "$(mudo sink)" = ativo ] || pactl set-sink-mute "$s" 0; sleep 0.4; fi
    echo "Som no fim: $(nivel sink), $(mudo sink)" | tee -a "$R/mudo.txt" ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); anotar depois; mudou=$(comparar); D=$(diario); p=$(pgrep -xo plasmashell)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|serraos')
    { echo "SerraOS · Piloto 02 · rodada 4 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Mudanças nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Módulo dos indicadores no Plasma em uso: $(grep -q 'serraos/indicadores/' "/proc/$p/maps" 2>/dev/null && echo carregado || echo NÃO carregado)"
      echo "== Leitura do som: $(grep -q 'leitura do som carregada' <<<"$D" && echo carregada || echo 'sem registro') · conflito de GlobalConfig: $(grep -q GlobalConfig <<<"$D" && echo SIM || echo nenhum)"
      echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário dos indicadores nesta sessão"; if [ "$(wc -l <<<"$D")" -le 160 ]; then echo "$D"; else head -n 80 <<<"$D"; echo "…"; tail -n 80 <<<"$D"; fi; echo "(fim)"
      for f in mudo sumiu; do [ -s "$R/$f.txt" ] && { echo; echo "== Registro: $f"; cat "$R/$f.txt"; }; done; } > "$R/estado.txt"
    if [ -f "$R/regra-antes" ]; then cp -p "$R/regra-antes" "$regra"; elif [ -f "$R/regra-ausente" ]; then rm -f "$regra"; fi
    mv -f "$R/regra-antes" "$R/regra-devolvida" 2>/dev/null; mv -f "$R/regra-ausente" "$R/regra-devolvida" 2>/dev/null
    echo "Anotação extra do diário: $([ -f "$regra" ] && grep -q 'serraos.indicadores' "$regra" && echo 'ainda ligada' || echo desligada)" >> "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    if cmp -s "$R/antes/niveis" "$R/depois/niveis"; then echo "Som igual ao de antes da atualização."
    else echo "Som diferente de antes:"; diff "$R/antes/niveis" "$R/depois/niveis" | sed -n 's/^< /  era:   /p; s/^> /  agora: /p'; echo "Se quiser, ajuste de volta na bandeja."; fi
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,6s/^# *//p' "$0"; exit 1 ;;
esac
