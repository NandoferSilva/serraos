#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.10-1 no PC do Fernando (Piloto 03, rodada 4). No Konsole, sem sudo na frente:
#   conferencia.sh antes       antes de atualizar: anota versão e preferências
#   conferencia.sh silencio    teste 1: uma cópia curta com o Não perturbe ligado
#   conferencia.sh jogo        teste 2: um aviso comum com um jogo em tela cheia
#   conferencia.sh claro       teste 3: uma cópia com o tema claro, para Detalhes e Minimizar
#   conferencia.sh fim         confere tudo e junta o arquivo para enviar
# Não instala, não reinicia, não muda preferências, não limpa o histórico e não lê os seus avisos.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.10"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; pg=serraos-pure-glass; velha=0.7.9-1; nova=0.7.10-1; porta=8765
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc plasmaparc kdedefaults/plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
versao() { pacman -Q "$1" 2>/dev/null | cut -d' ' -f2; }
ler() { kreadconfig6 --file "$1" --group "$2" --key "$3" --default "$4"; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g; s/lugar=.*/lugar=(cidade, omitida)/" "$1"; }
silencio() { busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited 2>/dev/null | grep -q true && echo ligado || echo desligado; }
pausa() { read -r -p "$1" _ || true; }
sn() { local r; read -r -p "$1 (s/n) " r || r="?"; echo "$1 $r" >> "$R/testes.txt"; }
nota() { echo "$*" | tee -a "$R/testes.txt"; }
tema() { ler kdeglobals KDE LookAndFeelPackage '?'; }
escuro() { local c; c=$(ler kdeglobals Colors:Window BackgroundNormal ''); case "$c" in *,*,*) IFS=, read -r a b d _ <<<"$c"; [ $((a + b + d)) -lt 384 ] ;; *) return 1 ;; esac; }
no_uso() { grep -q 'serraos/avisos/' "/proc/$(pgrep -u "$(id -u)" -xo plasmashell)/maps" 2>/dev/null; }
precisa() {
    [ -f "$R/antes/estado.txt" ] || { echo "Falta o \"antes\". Me avise."; exit 1; }
    [ "$(versao $pg)" = "$nova" ] || { echo "O Pure Glass instalado é o $(versao $pg), e não o $nova. Atualize antes:  sudo pacman -Syu"; exit 1; }
    no_uso || { echo "Os avisos novos ainda não entraram. Encerre a sessão, entre de novo e repita. Se já fez isso, me avise."; exit 1; }
}
sem_np() { [ "$(silencio)" = desligado ] || { echo "O Não perturbe está ligado. Desligue na Central e rode o comando de novo. Nada foi feito."; exit 0; }; }
# kwin CÓDIGO: roda uma leitura no KWin e devolve o que ela escreveu
kwin() {
    local f n m="LUGAR$RANDOM"; f=$(mktemp --suffix=.js); n="serraos-$m"; echo "const SAI = t => print('$m ' + t); $1" > "$f"
    busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript ss "$f" "$n" >/dev/null 2>&1; busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting start >/dev/null 2>&1; sleep 0.7
    busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting unloadScript s "$n" >/dev/null 2>&1; rm -f "$f"
    journalctl --user -b --no-pager -o cat --since "-20s" 2>/dev/null | grep -o "$m .*" | sed "s/^$m //"
}
avisos_na_tela() { kwin "SAI(workspace.windowList().filter(w => w.notification || w.criticalNotification).length)" | tail -n 1; }
em_uso() { kwin "const w = workspace.activeWindow; SAI(w ? (w.fullScreen ? 'cheia ' : 'janela ') + w.internalId : 'nenhuma')" | tail -n 1; }
anotar() {
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q $pg serraos-visual plasma-workspace kwin qt6-base spectacle dolphin linux-serraos 2>/dev/null
        LC_ALL=C pacman -Qkk $pg 2>&1 | tail -n 1
        serraos-pure-glass estado 2>/dev/null | grep -iE 'bandeja|dock|miniatura|na tela|avisos e hist'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+' | tr '\n' ' ')"
        echo "Tema: $(tema) · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)')"
        echo "Avisos: posição $(ler plasmanotifyrc Notifications PopupPosition 'padrão (perto do ícone)') · tempo $(ler plasmanotifyrc Notifications PopupTimeout 'padrão')"
        echo "Não perturbe: $(silencio)"
    } > "$D/estado.txt" 2>&1
}
limpo() { grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|Seen)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
    kglobalshortcutsrc) grep , ;; kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;; *) cat ;; esac; }
comparar() { local f; for f in $arquivos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }
# dolphin_de PASTA MEGABYTES MB_POR_SEGUNDO
dolphin_de() {
    local d="$R/$1"; mkdir -p "$d"; rm -f "$HOME/SerraOS-0.7.10/copia/arquivo-de-teste.bin"
    python3 -I "$aqui/lento.py" $porta "$2" "$3" & S=$!; sleep 1; kill -0 "$S" 2>/dev/null || { echo "A porta $porta está ocupada. Nada foi feito. Me avise."; S=""; exit 1; }
    dolphin --new-window --split "webdav://127.0.0.1:$porta/" "$d" >/dev/null 2>&1 & disown
}
inteira() { local t; t=$(stat -c %s "$R/copia/arquivo-de-teste.bin" 2>/dev/null || echo 0); if [ "$t" = $(($1 << 20)) ]; then nota "A cópia terminou inteira."; else nota "A cópia não está inteira: $t de $(($1 << 20)) bytes."; fi; }

F1=""; F2=""; S=""
limpar_saida() { local p; for p in $F1 $F2 $S; do kill "$p" 2>/dev/null; done; }
trap limpar_saida EXIT
# manda NOME TEMPO TÍTULO TEXTO APLICATIVO|- FICA AÇÕES…: um processo fica vivo até a resposta, que vai para um arquivo
manda() { local n="$1"; shift; : > "$R/resposta-$n"; python3 -I -u "$aqui/avisa.py" "$1" "Teste do SerraOS" "${@:2}" > "$R/resposta-$n" 2>&1 & }
respostas() { tail -n +2 "$R/resposta-$1" 2>/dev/null | grep -c .; }
fechar_aviso() { local n; n=$(head -n 1 "$R/resposta-$1" 2>/dev/null); case "$n" in ''|*[!0-9]*) ;; *) busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u "$n" >/dev/null 2>&1 ;; esac; }

case "${1:-}" in
antes)
    v=$(versao $pg); [ "$v" = "$velha" ] || { echo "O Pure Glass instalado é o ${v:-?}, e não o $velha. Nada foi feito. Me avise antes de seguir."; exit 1; }
    pacman -Q serraos-prova-avisos >/dev/null 2>&1 && { echo "A prova dos avisos ainda está instalada. Me avise antes de seguir."; exit 1; }
    for x in python3 dolphin; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Me avise."; exit 1; }; done
    for x in avisa.py lento.py; do [ -f "$aqui/$x" ] || { echo "Falta o $x ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }; done
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/conferencia.sh" "$aqui/avisa.py" "$aqui/lento.py" "$R/"
    anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/testes.txt"
    echo "Anotado:"; grep -E '^(Tema|Vidro|Avisos:|Não perturbe)' "$R/antes/estado.txt" | sed 's/^/  · /'
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois salve o que estiver aberto, encerre a sessão e entre de novo." ;;
silencio)
    precisa; [ "$(silencio)" = ligado ] || { echo "Ligue o Não perturbe na Central e rode o comando de novo. Nada foi feito."; exit 0; }
    nota "== silêncio · $(date '+%H:%M:%S') · tema $(tema)"; dolphin_de copia 120 4
    echo "Abri o Dolphin com dois lados. À esquerda, um arquivo de mentira que só existe neste teste."
    echo "  1. Clique no arquivo da esquerda, Ctrl+C. Clique no vazio do lado direito, Ctrl+V. Leva uns 30 segundos."
    echo "  2. Olhe o topo da tela: o anel da cópia deve tomar o lugar do símbolo do Não perturbe, e o símbolo deve voltar no fim."
    pausa "Só aperte Enter DEPOIS que a cópia terminar… "; inteira 120; nota "Não perturbe depois da cópia: $(silencio)"
    sn "O anel da cópia apareceu no topo?"; sn "O símbolo do Não perturbe voltou quando ela acabou?"
    echo "Pronto. Agora desligue o Não perturbe na Central." ;;
jogo)
    precisa; sem_np; nota "== jogo · $(date '+%H:%M:%S')"
    echo "Abra um jogo em tela cheia e fique no menu dele. Eu espero até 10 minutos."
    echo "Uns 15 segundos depois que o jogo tomar a tela, mando um aviso comum. Ele NÃO deve aparecer por cima do jogo."
    echo "Mexa no menu por mais uns 30 segundos, saia do jogo e volte aqui."
    k=0; while [ $k -lt 200 ]; do case "$(em_uso)" in cheia*) break ;; esac; k=$((k + 1)); sleep 2; done
    [ $k -lt 200 ] || { nota "Não vi nenhum jogo em tela cheia. Nada foi enviado."; exit 0; }
    sleep 15; a=$(em_uso); case "$a" in cheia*) ;; *) nota "O jogo saiu da tela cheia antes do aviso. Nada foi enviado. Rode de novo se quiser."; exit 0 ;; esac
    manda jogo 10000 "Aviso comum de teste" "Este não deve aparecer sobre o jogo." - 0 ok=Ok; F1=$!; sleep 1.5; n=$(avisos_na_tela); b=$(em_uso); sleep 5; n2=$(avisos_na_tela); c=$(em_uso)
    nota "Aviso enviado às $(date '+%H:%M:%S') · avisos na tela: ${n:-?} e ${n2:-?} (esperado 0) · o jogo continuou com o teclado: $([ -n "$a" ] && [ "$a" = "$b" ] && [ "$b" = "$c" ] && echo sim || echo NÃO)"
    pausa "Quando voltar do jogo, aperte Enter… "; fechar_aviso jogo; sn "O aviso apareceu por cima do jogo?"; sn "Os comandos continuaram no jogo, sem travar nem minimizar?" ;;
claro)
    precisa; sem_np; if escuro; then echo "O tema está escuro agora. Não precisa mudar nada: ele fica claro sozinho durante o dia. Rode este comando quando mudar."; exit 0; fi
    nota "== claro · $(date '+%H:%M:%S') · tema $(tema)"; dolphin_de copia 300 2
    echo "Abri o Dolphin com dois lados. À esquerda, um arquivo de mentira que só existe neste teste."
    echo "  1. Clique no arquivo da esquerda, Ctrl+C. Clique no vazio do lado direito, Ctrl+V. Leva uns 2 minutos e meio."
    echo "  2. No aviso da cópia, clique na setinha: abrem os detalhes, com o gráfico. Clique de novo: eles fecham e o aviso fica."
    echo "  3. Clique no traço, no alto do aviso: ele se recolhe."
    echo "  4. Abra o histórico (o sino, no topo). A cópia deve estar andando. Clique em Restaurar, no cartão dela: o aviso volta."
    pausa "Só aperte Enter DEPOIS que a cópia terminar… "; inteira 300
    sn "A setinha só abriu e fechou os detalhes?"; sn "O gráfico coube e o texto ficou legível no claro?"; sn "O traço recolheu o aviso?"; sn "A mesma cópia continuou no histórico?"; sn "Restaurar trouxe o aviso de volta?" ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); rm -f "$HOME/SerraOS-0.7.10/copia/arquivo-de-teste.bin"; anotar depois; mudou=$(comparar)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|dolphin|serraos')
    D=$(journalctl --user -b --no-pager -o short 2>/dev/null | grep -E 'serraos-avisos:|serraos/avisos|serraos-bandeja:|org.serraos.bandeja|sem os avisos do SerraOS|sem os indicadores do SerraOS' | grep -v COMMAND | tail -n 60)
    { echo "SerraOS · Piloto 03 · rodada 4 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Avisos novos no Plasma em uso: $(no_uso && echo sim || echo NÃO)"
      echo; echo "== Testes"; cat "$R/testes.txt"; echo "(fim)"
      echo; echo "== Mudanças nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário da bandeja e dos avisos nesta sessão (nada abaixo = nenhum)"; echo "$D"; echo "(fim)"; } > "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    x=$(grep '^Não perturbe' "$R/antes/estado.txt"); y=$(grep '^Não perturbe' "$R/depois/estado.txt"); [ "$x" = "$y" ] || echo "Antes: $x. Agora: $y. Ajuste na Central, se quiser deixar como estava."
    for t in silêncio jogo claro; do grep -q "^== $t" "$R/testes.txt" || echo "Falta o teste: $t. Se não for fazer agora, tudo bem, fica pendente."; done
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,8s/^# *//p' "$0"; exit 1 ;;
esac
