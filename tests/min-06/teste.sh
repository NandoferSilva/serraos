#!/bin/bash
# SerraOS — ajudante do teste do Pure Glass 0.7.3 (candidata) no PC do Fernando. Rodar no Konsole, sem sudo na frente:
#   teste.sh ligar        guarda a 0.7.2, anota como o PC está, instala a 0.7.3 e aplica as preferências da Dock
#   teste.sh foto NOME    dá 8 segundos para apontar na Dock e fotografa só a parte de baixo da tela
#   teste.sh relatorio    fica na 0.7.3 e junta o arquivo para enviar
#   teste.sh voltar       devolve as preferências e a 0.7.2, confere e junta o arquivo para enviar
# Não encerra a sessão, não fecha programas e não toca em contas, som ou brilho. Ligar e voltar reiniciam só a Dock e o
# topo, por alguns segundos.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
R="$HOME/SerraOS-073"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"
painel="$cfg/plasma-org.kde.plasma.desktop-appletsrc"; local_="$HOME/.local/share/plasma/plasmoids/org.serraos.lancador"
nova=serraos-pure-glass-0.7.3-1-x86_64.pkg.tar.zst; velha=serraos-pure-glass-0.7.2-1-x86_64.pkg.tar.zst
sha_velha=571e98656e1be52613d305ba6548d12772bc80cb6388f95a26d2082fd7ed5c9f
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
versao() { local v; v=$(pacman -Q serraos-pure-glass 2>/dev/null | cut -d' ' -f2); echo "${v%-*}"; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g" "$1"; }
esperar_dock() { for _ in $(seq 30); do sleep 1; journalctl --user -u plasma-plasmashell.service --since "$1" --no-pager -o cat 2>/dev/null | grep -q "tarefas encontradas" && return 0; done; return 1; }

anotar() {          # anotar antes|depois
    local D="$R/$1"; rm -rf "${D:?}"; mkdir -p "$D/config"
    for f in $arquivos; do cp "$cfg/$f" "$D/config/" 2>/dev/null; done
    ls -A "$cfg/autostart" > "$D/config/autostart" 2>/dev/null
    systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > "$D/config/servicos"
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q serraos-pure-glass plasma-desktop plasma-workspace libplasma kwin qt6-base firefox 2>/dev/null
        serraos-pure-glass estado 2>/dev/null | grep -E '^(Pure Glass|Central de Controle|Dock|Tema|Transparência:)'
        echo "Cópia do lançador na pasta do usuário: $(ls -d "$local_" 2>/dev/null || echo nenhuma)"
        echo "Desfoque do KWin: $(busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur 2>/dev/null)"
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | awk '/Scale:/{print "escala", $2} /Modes:/{for(i=1;i<=NF;i++) if ($i ~ /\*/) print "modo", $i}' | tr '\n' ' ')"
        echo "Preferências da Dock: $(grep -E '^(highlightWindows|indicateAudioStreams)=' "$painel" | tr '\n' ' ')"
        echo "Fixados, na ordem: $(grep -m1 '^launchers=' "$painel" | cut -d= -f2-)"
    } > "$D/estado.txt" 2>&1
}
comparar() {        # o que mudou entre antes e depois, sem o que o Plasma regrava sozinho
    local a d
    for f in $arquivos autostart servicos; do
        for d in antes depois; do
            grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name)|^$' "$R/$d/config/$f" 2>/dev/null > "$R/.$d"
            case $f in
                kglobalshortcutsrc) grep , "$R/.$d" > "$R/.x"; mv "$R/.x" "$R/.$d" ;;
                kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' "$R/.$d" > "$R/.x"; mv "$R/.x" "$R/.$d" ;;
            esac
        done
        diff "$R/.antes" "$R/.depois" | grep '^[<>]' | sed "s/^/$f: /"
    done
    rm -f "$R/.antes" "$R/.depois" "$R/.x"
}
fotografar() {      # fotografar ARQUIVO: só os 420 px de baixo, 1600 px no meio
    local t="$R/.tela.png" l a; rm -f "$t"
    spectacle -b -n -f -o "$t" 2>/dev/null
    for _ in $(seq 20); do [ -s "$t" ] && break; sleep 0.5; done; sleep 0.5
    IFS=, read -r l a < <(ffprobe -v error -show_entries stream=width,height -of csv=p=0 "$t" 2>/dev/null)
    ffmpeg -v error -y -i "$t" -vf "crop=1600:420:$(( (${l:-2560} - 1600) / 2 )):$(( ${a:-1440} - 420 ))" "$1" && echo "  foto guardada" || echo "  a foto não saiu"
    rm -f "$t"
}

juntar() {          # o arquivo para enviar: estado e fotos, sem nomes
    local desde quedas mudou marca
    desde=$(date -d "$(stat -c %y "$R/COMO-VOLTAR.txt")" '+%Y-%m-%d %H:%M:%S')
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|kwin|firefox'); quedas=${quedas:-0}
    marca=$(ls "${XDG_RUNTIME_DIR:-/run/user/$(id -u)}/serraos-espiada" 2>/dev/null || echo nenhuma)
    mudou=$(comparar)
    { echo "SerraOS · Pure Glass 0.7.3 no PC · agora: $(pacman -Q serraos-pure-glass)"; (cd "$R" && sha256sum "$nova"); echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== O que mudou nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Espiada esquecida: $marca"; echo "== Quedas do Plasma, do KWin ou do Firefox durante o teste: $quedas"
      echo; echo "== Avisos das miniaturas no diário (nada abaixo = nenhum)"
      journalctl --user --since "$desde" --no-pager -o cat 2>/dev/null | grep -iE 'serraos/miniaturas.*(error|Cannot|TypeError|ReferenceError|Binding loop)|serraos-miniaturas: (o seletor deste|a janela de dicas|sem os módulos|espiada interrompida)' | sort | uniq -c | sort -rn | head -12; echo "(fim)"; } > "$R/estado.txt"
    sem_nomes "$R/estado.txt"; rm -f "$R/SerraOS-073-pc.zip"; mkdir -p "$R/fotos"; (cd "$R" && bsdtar -a -cf SerraOS-073-pc.zip estado.txt fotos)
    MUDOU=$(echo "$mudou" | grep -vE '(highlightWindows|indicateAudioStreams)=' | grep -c .)
}

case "${1:-}" in
ligar)
    v=$(versao)
    [ "$v" = 0.7.3 ] && { echo "A 0.7.3 já está instalada. Para sair dela:  bash $R/teste.sh voltar"; exit 1; }
    [ "$v" = 0.7.2 ] || { echo "O Pure Glass instalado é o ${v:-?}, e não o 0.7.2. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    if [ -e "$local_" ] || pacman -Q serraos-prova-miniaturas >/dev/null 2>&1; then echo "Ainda há uma cópia da prova das miniaturas neste PC. Nada foi alterado. Me avise antes de seguir."; exit 1; fi
    [[ "$(serraos-pure-glass estado)" == "Pure Glass: ativo"* ]] || { echo "O Pure Glass não está ativo neste usuário. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    [ -s "$aqui/$nova" ] || { echo "Não achei o pacote ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }
    (cd "$aqui" && sha256sum --quiet -c pacote.sha256) || { echo "O pacote não confere com o que foi ensaiado. Nada foi alterado. Baixe o zip de novo."; exit 1; }
    mkdir -p "$R/pacote-0.7.2"; [ "$aqui" = "$R" ] || cp "$aqui/teste.sh" "$aqui/pacote.sha256" "$aqui/$nova" "$R/"
    echo "Guardando o pacote da 0.7.2, para poder voltar…"
    p="$R/pacote-0.7.2/$velha"; certo() { [ "$(sha256sum "$p" 2>/dev/null | cut -d' ' -f1)" = $sha_velha ]; }
    certo || cp "/var/cache/pacman/pkg/$velha" "$p" 2>/dev/null
    certo || curl -fsSL -o "$p" "https://github.com/NandoferSilva/serraos/releases/download/repo/$velha"
    certo || { echo "Não consegui guardar o pacote da 0.7.2. Sem ele não dá para voltar, então nada foi alterado. Me avise."; exit 1; }
    anotar antes
    cat > "$R/COMO-VOLTAR.txt" <<V
Para voltar à 0.7.2, no Konsole:

  bash $R/teste.sh voltar

Se esse comando não funcionar, estes três fazem a mesma coisa à mão. A ordem importa:

  serraos-pure-glass miniaturas voltar
  sudo pacman -U $p
  systemctl --user restart plasma-plasmashell.service

Se a Dock e o topo sumirem, Ctrl+Alt+T abre o Konsole.
V
    echo; echo "A Dock e o topo vão sumir por alguns segundos e voltar. As janelas continuam abertas,"
    echo "mas salve antes o que estiver fazendo. A volta está explicada em  $R/COMO-VOLTAR.txt"
    read -r -p "Aperte Enter para instalar a 0.7.3 (ou Ctrl+C para desistir)… " _
    echo ">>> Digite a sua senha se ela for pedida (ela não aparece enquanto você digita)."
    sudo pacman -U --noconfirm "$R/$nova" || { echo "A instalação não foi até o fim. Me mande o que apareceu."; exit 1; }
    t=$(date '+%Y-%m-%d %H:%M:%S')
    if ! serraos-pure-glass miniaturas ativar; then echo "As preferências não foram aplicadas. Voltando à 0.7.2…"; sudo pacman -U --noconfirm "$p"; systemctl --user restart plasma-plasmashell.service; exit 1; fi
    if esperar_dock "$t" && [[ "$(serraos-pure-glass estado)" == *"ver a janela na miniatura: sim · ícone de som: não"* ]]; then echo; echo "Pronto: a 0.7.3 está ligada. Comece pelo teste 1."
    else echo "Alguma coisa não ficou como no ensaio. Rode:  bash $R/teste.sh voltar"; exit 1; fi
    ;;
foto)
    nome=$(printf '%s' "${2:-foto}" | tr -cd 'a-zA-Z0-9-'); mkdir -p "$R/fotos"
    echo "Aponte agora para o ícone na Dock e deixe o mouse parado."
    for s in 8 7 6 5 4 3 2 1; do printf '\r  foto em %s s ' "$s"; sleep 1; done; echo
    fotografar "$R/fotos/$nome.png"
    ;;
relatorio)
    [ "$(versao)" = 0.7.3 ] && [ -d "$R/antes/config" ] || { echo "A 0.7.3 não está ligada por este teste."; exit 1; }
    anotar depois; juntar; echo
    echo "Pronto. Você continua na 0.7.3."
    [ "$MUDOU" = 0 ] || echo "Outra configuração ficou diferente do começo; está anotado no arquivo."
    echo "Me envie o arquivo:  $R/SerraOS-073-pc.zip"
    ;;
voltar)
    [ -d "$R/antes/config" ] || { echo "Não achei o registro do começo (o \"ligar\" não foi feito neste PC)."; exit 1; }
    p="$R/pacote-0.7.2/$velha"
    if [ "$(versao)" = 0.7.3 ]; then
        echo "A Dock e o topo vão sumir por alguns segundos, duas vezes, e voltar como eram."
        # primeiro as preferências, com a 0.7.3 ainda instalada; numa segunda tentativa elas já voltaram
        if [ ! -f "$R/preferencias-voltaram" ]; then serraos-pure-glass miniaturas voltar && touch "$R/preferencias-voltaram" || { echo "As preferências não voltaram. Me mande o que apareceu."; exit 1; }; fi
        echo; echo ">>> Falta reinstalar a 0.7.2: digite a sua senha abaixo e espere o \"Pronto\"."
        sudo pacman -U --noconfirm "$p" || { echo; echo "A 0.7.2 ainda não foi reinstalada. Rode este comando de novo:  bash $R/teste.sh voltar"; exit 1; }
        t=$(date '+%Y-%m-%d %H:%M:%S'); systemctl --user restart plasma-plasmashell.service; esperar_dock "$t"; sleep 6
    fi
    rm -f "$R/preferencias-voltaram"
    anotar depois; juntar; echo
    if [ "$(versao)" = 0.7.2 ] && [ ! -e /usr/lib/qt6/qml/org/serraos/miniaturas ]; then echo "Pronto. O PC voltou à 0.7.2."; else echo "Atenção: a volta não ficou completa. Me mande o arquivo abaixo."; fi
    [ -z "$(comparar)" ] || echo "Alguma configuração ficou diferente do começo; está anotado no arquivo."
    echo "Me envie o arquivo:  $R/SerraOS-073-pc.zip"
    ;;
*) sed -n '3,6s/^# *//p' "$0"; exit 1 ;;
esac
