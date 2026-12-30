#!/bin/bash
# SerraOS — ajudante da prova dos avisos e do histórico (Piloto 03, rodada 2) no PC do Fernando. No Konsole, sem sudo na frente:
#   prova.sh ligar        confere e anota como o PC está, instala a prova e liga
#   prova.sh avisos       momento 1: dois avisos de teste com ações
#   prova.sh captura      momento 2: abre a Calculadora para você capturar com o Spectacle
#   prova.sh copia        momento 3: uma cópia lenta pelo Dolphin, de um arquivo de mentira
#   prova.sh historico    momento 4: um aviso que chega com o histórico aberto
#   prova.sh estado       mostra se a prova está ligada
#   prova.sh desligar     volta aos avisos do Plasma, tira o pacote, confere e junta o arquivo para enviar
# Não limpa o seu histórico, não lê os seus avisos, não envia nada para fora e não muda preferências.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-prova-avisos"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; prova=serraos-prova-avisos; pg=serraos-pure-glass; base=0.7.9-1
porta=8765; painel="$cfg/plasma-org.kde.plasma.desktop-appletsrc"
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc plasmaparc kdedefaults/plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
versao() { pacman -Q "$1" 2>/dev/null | cut -d' ' -f2; }
ler() { kreadconfig6 --file "$1" --group "$2" --key "$3" --default "$4"; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g; s/lugar=.*/lugar=(cidade, omitida)/" "$1"; }
silencio() { busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited 2>/dev/null | grep -q true && echo ligado || echo desligado; }
soma() { pacman -Qlq $pg | while read -r f; do [ -f "$f" ] && [ ! -L "$f" ] && sha256sum "$f"; done | sha256sum | cut -c1-16; }
pausa() { read -r -p "$1" _ || true; }
sn() { local r; read -r -p "$1 (s/n) " r || r="?"; echo "$1 $r" >> "$R/momentos.txt"; }
nota() { echo "$*" | tee -a "$R/momentos.txt"; }
ligada() { pacman -Q $prova >/dev/null 2>&1 && $prova estado 2>/dev/null | grep -q "prova: ligada"; }
precisa() { ligada || { echo "A prova não está ligada. Rode antes:  bash $aqui/prova.sh ligar"; exit 1; }; }
acorda_np() { [ "$(silencio)" = desligado ] || { echo "O Não perturbe está ligado, e com ele os avisos comuns não aparecem."; echo "Desligue na Central para este momento e rode o comando de novo. Nada foi feito."; exit 0; }; }
janelas() {         # onde o KWin pôs os avisos, a Dock e o painel: só posições e tamanhos, sem ler conteúdo
    local f n m="LUGAR$RANDOM"; f=$(mktemp --suffix=.js); n="serraos-lugar-$m"
    echo "for (const w of workspace.windowList()) { const g = w.frameGeometry, t = w.notification ? 'aviso' : w.criticalNotification ? 'aviso crítico' : w.dock ? 'painel fixo' : w.appletPopup ? 'painel aberto' : ''; if (t) print('$m ' + t + ': x ' + Math.round(g.x) + ', y ' + Math.round(g.y) + ', ' + Math.round(g.width) + ' × ' + Math.round(g.height) + ', tela ' + w.output.name); }" > "$f"
    busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript ss "$f" "$n" >/dev/null 2>&1; busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting start >/dev/null 2>&1; sleep 0.7
    busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting unloadScript s "$n" >/dev/null 2>&1; rm -f "$f"
    journalctl --user -b --no-pager -o cat 2>/dev/null | grep -o "$m .*" | sed "s/$m /  /" | sort
}

anotar() {          # anotar antes|depois: cada arquivo é escrito por cima, nada é apagado
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > "$D/config/servicos"
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q $pg serraos-visual plasma-workspace libplasma kwin qt6-base spectacle dolphin linux-serraos 2>/dev/null
        pacman -Q $prova 2>/dev/null || echo "Prova: não instalada"
        echo "Arquivos do Pure Glass: $(soma) · $(LC_ALL=C pacman -Qkk $pg 2>&1 | tail -n 1)"
        serraos-pure-glass estado 2>/dev/null | grep -iE 'bandeja|dock|miniatura|na tela'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+' | tr '\n' ' ')"
        echo "Tema: $(ler kdeglobals KDE LookAndFeelPackage '?') · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)') · desfoque do KWin: $(busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur 2>/dev/null)"
        echo "Avisos: posição $(ler plasmanotifyrc Notifications PopupPosition 'padrão (perto do ícone)') · tempo $(ler plasmanotifyrc Notifications PopupTimeout 'padrão') ms · linha do tempo $(ler plasmanotifyrc Notifications ShowPopupTimeout 'padrão')"
        echo "Não perturbe: $(silencio)"
    } > "$D/estado.txt" 2>&1
}
limpo() {           # limpo antes|depois ARQUIVO: sem o que o Plasma regrava sozinho e sem o liga e desliga do som
    grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|popupHeight|popupWidth)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
        kglobalshortcutsrc) grep , ;;
        kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;;
        *) cat ;;
    esac
}
comparar() { local f; for f in $arquivos servicos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }

F1=""; F2=""; S=""
limpar_saida() { local p; for p in $F1 $F2 $S; do kill "$p" 2>/dev/null; done; }
trap limpar_saida EXIT
# manda NOME TEMPO ORIGEM TÍTULO TEXTO AÇÕES…: o aviso fica com um processo vivo até responder, e a resposta vai para um arquivo
manda() { local n="$1" t="$2" o="$3" ti="$4" tx="$5"; shift 5; : > "$R/resposta-$n"; notify-send -a "$o" -i dialog-information -t "$t" -p "$@" "$ti" "$tx" > "$R/resposta-$n" 2>/dev/null & }
respostas() { tail -n +2 "$R/resposta-$1" 2>/dev/null | grep -c .; }
espera() { local k; for k in $(seq "$2"); do kill -0 "$1" 2>/dev/null || return 0; sleep 1; done; return 1; }
fechar_aviso() { local n; n=$(head -n 1 "$R/resposta-$1" 2>/dev/null); case "$n" in ''|*[!0-9]*) ;; *) busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u "$n" >/dev/null 2>&1 ;; esac; }

case "${1:-}" in
ligar)
    ligada && { echo "A prova já está ligada. Para sair dela:  bash $R/prova.sh desligar"; exit 0; }
    v=$(versao $pg); [ "$v" = "$base" ] || { echo "O Pure Glass instalado é o $v, e não o $base. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    p=$(versao plasma-workspace); q=$(versao qt6-base)
    case "$p/$q" in 6.8.4-*/6.12.*) ;; *) echo "Este PC tem Plasma $p e Qt $q; a prova foi ensaiada no Plasma 6.8.4 com o Qt 6.12."; echo "Nada foi alterado. Me mande esta mensagem antes de seguir."; exit 1 ;; esac
    [ "${XDG_SESSION_TYPE:-}" = wayland ] || { echo "Abra este comando no Konsole da sua sessão normal (Wayland). Nada foi alterado."; exit 1; }
    serraos-pure-glass estado 2>/dev/null | grep -q "Painéis da bandeja: do SerraOS" || { echo "Os painéis da bandeja do SerraOS não estão ligados. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    for x in notify-send python3 dolphin spectacle; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Nada foi alterado. Me avise."; exit 1; }; done
    k=$(ls "$aqui"/$prova-*.pkg.tar.zst 2>/dev/null | head -n 1); [ -n "$k" ] || { echo "Falta o pacote ao lado deste arquivo. Extraia o zip inteiro e tente de novo. Nada foi alterado."; exit 1; }
    (cd "$aqui" && sha256sum --quiet -c pacote.sha256) || { echo "O pacote não confere com o que foi ensaiado. Nada foi alterado. Baixe o zip de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/prova.sh" "$aqui/lento.py" "$aqui/pacote.sha256" "$k" "$R/"
    if ! pacman -Q $prova >/dev/null 2>&1; then : > "$R/volta.txt"; : > "$R/momentos.txt"; anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; fi
    [ -f "$R/antes/estado.txt" ] || anotar antes
    echo "Como o PC está agora:"; grep -E '^(Tema|Vidro|Avisos|Não perturbe|Tela)' "$R/antes/estado.txt" | sed 's/^/  · /'
    if ! pacman -Q $prova >/dev/null 2>&1; then
        echo; echo ">>> Se for pedida, digite a sua senha: é para instalar o pacote da prova."
        sudo pacman -U --noconfirm "$R/$(basename "$k")" || { echo "A instalação não foi até o fim e nada foi ligado. Me mande o que apareceu."; exit 1; }
    fi
    $prova ativar || { echo "A prova não ligou. Os avisos do Plasma continuam. Tirando o pacote…"; sudo pacman -R --noconfirm $prova; exit 1; }
    sleep 2; echo; $prova estado | tail -n 1 ;;
estado) pacman -Q $pg; if pacman -Q $prova >/dev/null 2>&1; then $prova estado | tail -n 1; else echo "A prova não está neste PC."; fi ;;
avisos)
    precisa; acorda_np
    echo "Vão aparecer dois avisos, MAR e MONTANHA, cada um com dois botões."
    echo "  1. Ponha o ponteiro em cima do aviso MONTANHA, sem clicar, e espere o MAR sumir sozinho (15 segundos)."
    echo "  2. Clique em SUBIR, no aviso MONTANHA."
    pausa "Aperte Enter para começar… "; nota "== avisos · $(date '+%H:%M:%S')"
    manda mar 15000 "Teste do SerraOS" "Mar" "Este some sozinho." -A nadar=Nadar -A navegar=Navegar; F1=$!; sleep 0.5
    manda montanha 15000 "Teste do SerraOS" "Montanha" "Deixe o ponteiro aqui. Depois clique em Subir." -A subir=Subir -A descer=Descer; F2=$!; sleep 1.5
    nota "Posições na tela:"; janelas | tee -a "$R/momentos.txt"
    espera $F2 90 || nota "Ninguém respondeu ao aviso Montanha em 90 segundos."
    sleep 1; nota "Montanha respondeu: $(tail -n +2 "$R/resposta-montanha" | tr '\n' ' ') ($(respostas montanha) vez)"; nota "Mar respondeu: $(tail -n +2 "$R/resposta-mar" | tr '\n' ' ') ($(respostas mar) vez)"
    fechar_aviso mar; fechar_aviso montanha
    if [ "$(tail -n +2 "$R/resposta-montanha")" = subir ] && [ "$(respostas mar)" = 0 ]; then nota "Certo: uma resposta só, no aviso certo."; else nota "Diferente do esperado. Está anotado; me conte o que você clicou."; fi ;;
captura)
    precisa; nota "== captura · $(date '+%H:%M:%S')"; date '+%Y-%m-%d %H:%M:%S' > "$R/captura-desde"
    kcalc >/dev/null 2>&1 & disown
    echo "Abri a Calculadora, para a captura não mostrar nada seu."
    echo "  1. Clique na Calculadora e aperte Meta + Print (captura só a janela ativa)."
    echo "  2. No aviso do Spectacle, veja se a imagem está inteira e se os botões estão fora dela."
    echo "  3. Clique em ANOTAR uma vez. Deve abrir uma janela só. Depois feche sem salvar."
    pausa "Quando terminar, aperte Enter… "; n=$(find "$(xdg-user-dir PICTURES)" -maxdepth 3 -name '*.png' -newermt "$(cat "$R/captura-desde")" 2>/dev/null | wc -l); nota "Capturas novas nesta etapa: $n"
    sn "A imagem apareceu inteira, na proporção certa?"; sn "Os botões ficaram fora da imagem?"; sn "Anotar abriu uma vez só?" ;;
copia)
    precisa; d="$R/copia"; mkdir -p "$d"; nota "== cópia · $(date '+%H:%M:%S') · Não perturbe: $(silencio)"
    if [ -e "$d/arquivo-de-teste.bin" ]; then echo "Já existe uma cópia de um teste anterior. O Dolphin vai perguntar: escolha Sobrescrever."; fi
    python3 -I "$aqui/lento.py" $porta 300 5 & S=$!; sleep 1; kill -0 "$S" 2>/dev/null || { echo "A porta $porta está ocupada. Nada foi feito. Me avise."; S=""; exit 1; }
    dolphin --new-window --split "webdav://127.0.0.1:$porta/" "$d" >/dev/null 2>&1 & disown
    echo "Abri o Dolphin com dois lados. À esquerda, um arquivo de mentira que só existe neste teste."
    echo "  1. Clique no arquivo da esquerda, Ctrl+C. Clique no vazio do lado direito, Ctrl+V. Leva cerca de 1 minuto."
    echo "  2. No aviso da cópia, clique na pausa e veja se a porcentagem para."
    echo "  3. Clique para continuar, abra a setinha dos detalhes e deixe terminar."
    pausa "Só aperte Enter DEPOIS que a cópia terminar… "
    t=$(stat -c %s "$d/arquivo-de-teste.bin" 2>/dev/null || echo 0); if [ "$t" = 314572800 ]; then nota "A cópia terminou inteira."; else nota "A cópia não está inteira: $t de 314572800 bytes."; fi
    sn "Na pausa, a porcentagem parou?"; sn "Foi um aviso só, do começo ao fim?"; sn "Os detalhes abriram?" ;;
historico)
    precisa; acorda_np; nota "== histórico · $(date '+%H:%M:%S')"
    H=(-h string:desktop-entry:org.kde.spectacle -h string:x-kde-appname:spectacle)
    echo "Primeiro mando um aviso, que vai para o histórico. Depois você abre o histórico e eu mando outro."
    pausa "Aperte Enter para o primeiro… "
    manda primeiro 4000 "Teste do SerraOS" "Primeiro teste" "Este vai para o histórico." "${H[@]}" -A ver=Ver; F1=$!; sleep 6
    echo "Agora: depois do Enter você tem 10 segundos para abrir o histórico (o sino, no topo) e deixar aberto."
    pausa "Aperte Enter e abra o histórico… "; sleep 10
    manda segundo 20000 "Teste do SerraOS" "Segundo teste" "Cheguei com o histórico aberto. Clique em Ver." "${H[@]}" -A ver=Ver -A depois=Depois; F2=$!; sleep 1.5
    nota "Posições na tela:"; janelas | tee -a "$R/momentos.txt"
    echo "Veja se o painel continua inteiro e clique em VER, no \"Segundo teste\" (no aviso ou no histórico)."; espera $F2 60 || true
    pausa "Quando terminar, aperte Enter… "; nota "Segundo teste respondeu: $(tail -n +2 "$R/resposta-segundo" | tr '\n' ' ') ($(respostas segundo) vez)"
    sn "O segundo aviso apareceu flutuando, com o painel aberto?"; sn "O cabeçalho e os botões do histórico continuaram à mostra?"; sn "O desfoque acompanhou a altura, sem salto?"
    fechar_aviso primeiro; fechar_aviso segundo; echo "Tirei do histórico só os dois avisos de teste." ;;
desligar)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do começo (o \"ligar\" não foi feito neste PC)."; exit 1; }
    desde=$(cat "$R/desde" 2>/dev/null || date '+%Y-%m-%d 00:00:00')
    avisos=$(journalctl --user --since "$desde" --no-pager -o cat 2>/dev/null | grep -E 'serraos-avisos:|org.serraos.avisos|serraos/avisos|prova.avisos|segfault|core dumped' | grep -v 'Started \|COMMAND' | sort | uniq -c | sort -rn | head -12)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|kwin'); quedas=${quedas:-0}
    if pacman -Q $prova >/dev/null 2>&1; then
        $prova voltar | tee "$R/volta.txt"; sleep 2
        if [ "$(silencio)" = desligado ]; then echo; manda volta 15000 "Teste do SerraOS" "De volta" "Este é o desenho do Plasma?" -A sim=Sim; F1=$!; read -r -p "O aviso que apareceu tem o desenho antigo, do Plasma? (s/n) " r || r="?"; echo "Aviso nativo conferido por Fernando: $r" >> "$R/volta.txt"; fechar_aviso volta
        else echo "Aviso nativo: não conferido, Não perturbe ligado" >> "$R/volta.txt"; fi
        read -r -p "Abra e feche o histórico: ele também voltou ao do Plasma? (s/n) " r || r="?"; echo "Histórico nativo conferido por Fernando: $r" >> "$R/volta.txt"
        [ -z "$(LC_ALL=C pacman -Qi $prova | sed -n 's/^Required By *: *//p' | grep -v '^None$')" ] || { echo "Outro pacote depende da prova. Não tirei nada. Me avise."; exit 1; }
        echo ">>> Falta tirar o pacote: digite a sua senha, se for pedida, e espere o \"Pronto\". Só ele sai."
        sudo pacman -R --noconfirm $prova || { echo "O pacote ainda não saiu. Rode este comando de novo; se repetir, me mande o que apareceu."; exit 1; }
    fi
    sleep 3; anotar depois; sobra=""
    for x in /usr/bin/$prova /usr/lib/qt6/qml/org/serraos/avisos /usr/share/plasma/plasmoids/org.serraos.prova.avisos; do [ -e "$x" ] && sobra="$sobra $x"; done
    grep -q "org.serraos.prova.avisos" "$painel" && sobra="$sobra (item no topo)"
    mudou=$(comparar)
    { echo "SerraOS · Piloto 03 · rodada 2 no PC"; (cd "$R" && sha256sum $prova-*.pkg.tar.zst); echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== Os quatro momentos"; cat "$R/momentos.txt" 2>/dev/null; echo "(fim)"
      echo; echo "== O que a volta disse"; cat "$R/volta.txt" 2>/dev/null
      echo; echo "== O que mudou nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Pure Glass: $([ "$(grep '^Arquivos' "$R/antes/estado.txt")" = "$(grep '^Arquivos' "$R/depois/estado.txt")" ] && echo 'igual, arquivo por arquivo' || echo DIFERENTE)"
      echo "== Sobras da prova: ${sobra:-nenhuma}"; echo "== Quedas do Plasma ou do KWin durante a prova: $quedas"
      echo; echo "== Avisos da prova no diário (nada abaixo = nenhum)"; echo "$avisos"; echo "(fim)"; } > "$R/estado.txt"
    sem_nomes "$R/estado.txt"
    echo; if [ -z "$sobra" ] && ! pacman -Q $prova >/dev/null 2>&1 && grep -q "Pure Glass: igual" "$R/estado.txt"; then echo "Pronto. A prova saiu e o PC está na $base, como antes."; else echo "Atenção: sobrou alguma coisa da prova. Me mande o arquivo abaixo."; fi
    [ -z "$mudou" ] || echo "Alguma configuração ficou diferente do começo; está anotado no arquivo."
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,9s/^# *//p' "$0"; exit 1 ;;
esac
