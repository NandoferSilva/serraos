#!/bin/bash
# SerraOS — ajudante do teste da bandeja (Piloto 01) no PC do Fernando. Rodar no Konsole, sem sudo na frente:
#   bandeja.sh ligar        confere e anota como o PC está, instala a prova e liga
#   bandeja.sh estado       mostra se a prova está ligada
#   bandeja.sh desligar     desliga e remove a prova, confere se tudo voltou e junta o arquivo para enviar
#   bandeja.sh restaurar    só se o "desligar" falhar: devolve os arquivos anotados no começo
# Não encerra a sessão, não fecha programas e não toca em contas, som, brilho ou pareamentos. Ligar e desligar
# reiniciam só a Dock e o topo, por alguns segundos.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
R="$HOME/SerraOS-bandeja"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; prova=serraos-prova-bandeja
painel="$cfg/plasma-org.kde.plasma.desktop-appletsrc"; estilos="$HOME/.local/share/plasma/desktoptheme"
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc kdedefaults/plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
vidro() { local v; v=$(kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia); echo "${v:-medium (padrão)}"; }
estilo_pessoal() { awk '/^\[/{g=$0} g=="[Theme]" && /^name=/{sub(/^name=/,""); print; exit}' "$cfg/plasmarc" 2>/dev/null; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g; s/lugar=.*/lugar=(cidade, omitida)/" "$1"; }
topo_de_pe() { [ "$(systemctl --user is-active plasma-plasmashell.service)" = active ]; }

anotar() {          # anotar antes|depois
    local D="$R/$1"; rm -rf "$D"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do cp -p "$cfg/$f" "$D/config/$f" 2>/dev/null; done
    ls -A "$cfg/autostart" > "$D/config/autostart" 2>/dev/null
    systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > "$D/config/servicos"
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q serraos-pure-glass serraos-visual plasma-workspace plasma-desktop libplasma kwin qt6-base firefox linux-serraos 2>/dev/null
        pacman -Q $prova 2>/dev/null || echo "Prova: não instalada"
        echo "Sessão: ${XDG_SESSION_TYPE:-?}"
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+' | tr '\n' ' ')"
        echo "Tema: $(kreadconfig6 --group KDE --key LookAndFeelPackage) · troca automática: $(kreadconfig6 --group KDE --key AutomaticLookAndFeel --default false)"
        echo "Estilo do Plasma em uso: $(kreadconfig6 --file plasmarc --group Theme --key name --default default) · escolha pessoal: $(e=$(estilo_pessoal); echo "${e:-nenhuma}")"
        echo "Vidro: $(vidro) · desfoque do KWin: $(busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur 2>/dev/null)"
        echo "Cidade do Tempo gravada: $(grep -q '^lugar=.' "$painel" && echo sim || echo não)"
        echo "Tamanho gravado da bandeja: $(tamanho)"
    } > "$D/estado.txt" 2>&1
}
tamanho() {         # largura e altura gravadas, ou "ausente"
    awk '/^\[/{g=$0} $0=="plugin=org.kde.plasma.systemtray"{if (g ~ /^\[Containments\]\[[0-9]+\]\[Applets\]\[[0-9]+\]$/) b=g} {l[NR]=$0; s[NR]=g} END{w=h="ausente"; for(i=1;i<=NR;i++) if (s[i]==b) {if (l[i] ~ /^popupWidth=/) w=substr(l[i],12); if (l[i] ~ /^popupHeight=/) h=substr(l[i],13)} print w " × " h}' "$painel"
}
comparar() {        # o que mudou entre antes e depois, sem o que o Plasma regrava sozinho
    local f d
    for f in $arquivos autostart servicos; do
        for d in antes depois; do
            grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name)|^$' "$R/$d/config/$f" 2>/dev/null > "$R/.$d"
            case $f in
                kglobalshortcutsrc) grep , "$R/.$d" > "$R/.x"; mv "$R/.x" "$R/.$d" ;;
                kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' "$R/.$d" > "$R/.x"; mv "$R/.x" "$R/.$d" ;;
            esac
        done
        diff "$R/.antes" "$R/.depois" | grep '^[<>]' | sed "s#^#$f: #"
    done
    rm -f "$R/.antes" "$R/.depois" "$R/.x"
}

case "${1:-}" in
ligar)
    v=$(pacman -Q serraos-pure-glass | cut -d' ' -f2)
    [ "$v" = 0.7.5-1 ] || { echo "O Pure Glass instalado é o $v, e não o 0.7.5-1. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    p=$(pacman -Q plasma-workspace | cut -d' ' -f2); q=$(pacman -Q qt6-base | cut -d' ' -f2)
    case "$p/$q" in 6.8.4-*/6.12.*) ;; *) echo "O Plasma deste PC é o $p, com o Qt $q; a prova foi ensaiada no Plasma 6.8.4, com o Qt 6.12."; echo "Nada foi alterado. Me mande esta mensagem antes de seguir."; exit 1 ;; esac
    [ "${XDG_SESSION_TYPE:-}" = wayland ] || { echo "Abra este comando no Konsole da sua sessão normal (Wayland). Nada foi alterado."; exit 1; }
    pacman -Q $prova >/dev/null 2>&1 && [ -d "$R/antes" ] && { echo "A prova já está neste PC. Para sair dela:  bash $R/bandeja.sh desligar"; exit 1; }
    e=$(estilo_pessoal); [ -z "$e" ] || { echo "Há um estilo do Plasma escolhido por você ($e). Ele foi mantido e nada foi alterado. Me avise antes de seguir."; exit 1; }
    ls -d "$estilos"/serraos-dock-* >/dev/null 2>&1 && { echo "Já existe um estilo serraos-dock na pasta do usuário. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    pkg=$(ls "$aqui"/$prova-*.pkg.tar.zst 2>/dev/null | tail -n 1)
    [ -n "$pkg" ] || { echo "Não achei o pacote da prova ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }
    (cd "$aqui" && sha256sum --quiet -c pacote.sha256) || { echo "O pacote não confere com o que foi ensaiado. Nada foi alterado. Baixe o zip de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/bandeja.sh" "$aqui/pacote.sha256" "$pkg" "$R/"
    cat > "$R/COMO-VOLTAR.txt" <<V
Para voltar ao que o PC tinha antes, no Konsole:

  bash $R/bandeja.sh desligar

Se esse comando não funcionar:

  bash $R/bandeja.sh restaurar

Se a Dock e o topo sumirem, Ctrl+Alt+T abre o Konsole.
V
    echo; echo "A Dock e o topo vão sumir por alguns segundos e voltar. As janelas continuam abertas."
    echo "Se houver jogo, chamada ou cópia de arquivos em andamento, espere terminar antes."
    echo "A volta está explicada em  $R/COMO-VOLTAR.txt"
    read -r -p "Aperte Enter para ligar a prova (ou Ctrl+C para desistir)… " _
    echo; echo ">>> Se for pedida, digite a sua senha: é para instalar o pacote da prova."
    sudo pacman -U --noconfirm "$R/$(basename "$pkg")" || { echo "A instalação não foi até o fim. A Dock e o topo continuam como estavam. Me mande o que apareceu."; exit 1; }
    anotar antes
    if ! $prova ativar; then echo "A prova não ligou. Nada mudou na bandeja."; sudo pacman -R --noconfirm $prova >/dev/null; rm -rf "$R/antes"; exit 1; fi
    ok=""; for n in $(seq 30); do sleep 1; journalctl --user -u plasma-plasmashell.service --since "-60s" --no-pager -o cat 2>/dev/null | grep -q "a janela continua nativa\|não achei a bandeja" && break; topo_de_pe && [ "$n" -ge 12 ] && ok=1 && break; done
    if [ -n "$ok" ]; then echo; $prova estado; echo; echo "Ligada. Espere a Dock e o topo aparecerem e comece pelo passo 1."
    else echo "A prova não se ligou à bandeja. Rode:  bash $R/bandeja.sh desligar"; exit 1; fi
    ;;
estado) if pacman -Q $prova >/dev/null 2>&1; then $prova estado; else echo "A prova não está neste PC."; fi ;;
desligar)
    [ -d "$R/antes/config" ] || { echo "Não achei o registro do começo (o \"ligar\" não foi feito neste PC)."; exit 1; }
    desde=$(date -d "$(stat -c %y "$R/COMO-VOLTAR.txt")" '+%Y-%m-%d %H:%M:%S')
    journalctl --user --since "$desde" --no-pager -o cat 2>/dev/null | grep -E 'org.serraos.prova.bandeja|serraos-bandeja: (sem|não)|segfault|core dumped' | sort | uniq -c | sort -rn | head -12 > "$R/avisos.txt"
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|krunner|kwin|firefox'); quedas=${quedas:-0}
    if pacman -Q $prova >/dev/null 2>&1; then
        echo "A Dock e o topo vão sumir por alguns segundos e voltar como eram."
        $prova voltar | tee "$R/volta.txt" || { echo "A volta não terminou. Rode:  bash $R/bandeja.sh restaurar"; exit 1; }
        echo; echo ">>> Falta remover o pacote: digite a sua senha abaixo, se for pedida, e espere o \"Pronto\"."; sudo pacman -R --noconfirm $prova || echo "O pacote ainda está instalado, mas desligado. Rode este comando de novo."
    fi
    sleep 12; anotar depois; sobra=""
    for x in "$estilos"/serraos-dock-* "$HOME/.local/share/$prova" /usr/share/serraos/prova-bandeja /usr/share/plasma/plasmoids/org.serraos.prova.bandeja /usr/lib/qt6/qml/org/serraos/prova; do [ -e "$x" ] && sobra="$sobra $x"; done
    grep -q "org.serraos.prova.bandeja" "$painel" && sobra="$sobra (item no topo)"
    mudou=$(comparar); t0=$(sed -n 's/^Tamanho gravado da bandeja: //p' "$R/antes/estado.txt"); t1=$(sed -n 's/^Tamanho gravado da bandeja: //p' "$R/depois/estado.txt")
    { echo "SerraOS · Piloto 01 no PC"; sha256sum "$R"/$prova-*.pkg.tar.zst | sed "s#$R/##"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== O que a volta disse"; cat "$R/volta.txt" 2>/dev/null
      echo; echo "== O que mudou nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Tamanho da bandeja: antes $t0 · depois $t1"
      echo "== Sobras da prova: ${sobra:-nenhuma}"; echo "== Quedas do Plasma, do KRunner, do KWin ou do Firefox durante a prova: $quedas"
      echo; echo "== Avisos da prova no diário (nada abaixo = nenhum)"; cat "$R/avisos.txt"; echo "(fim)"; } > "$R/estado.txt"
    sem_nomes "$R/estado.txt"; rm -f "$R/avisos.txt"
    echo
    if [ -z "$sobra" ] && ! pacman -Q $prova >/dev/null 2>&1; then echo "Pronto. A prova saiu e a bandeja voltou a ser a de antes."; else echo "Atenção: sobrou alguma coisa da prova. Me mande o arquivo abaixo."; fi
    echo "Vidro agora: $(vidro)"
    [ -z "$mudou" ] || echo "Alguma configuração ficou diferente do começo; está anotado no arquivo."
    echo "Me envie o arquivo:  $R/estado.txt"
    ;;
restaurar)
    [ -d "$R/antes/config" ] || { echo "Não achei o registro do começo."; exit 1; }
    systemctl --user stop plasma-plasmashell.service
    cp -p "$R/antes/config/plasma-org.kde.plasma.desktop-appletsrc" "$painel"; [ -f "$R/antes/config/kdedefaults/plasmarc" ] && cp -p "$R/antes/config/kdedefaults/plasmarc" "$cfg/kdedefaults/plasmarc"
    for x in "$estilos"/serraos-dock-*; do [ -e "$x/.prova-bandeja" ] && rm -rf "$x"; done; rm -rf "$HOME/.local/share/$prova" "$HOME"/.cache/plasma_theme_serraos-dock-*.kcache "$HOME"/.cache/ksvg-elements
    systemctl --user stop plasma-krunner.service 2>/dev/null; systemctl --user reset-failed plasma-plasmashell.service 2>/dev/null; systemctl --user start plasma-plasmashell.service
    echo; echo ">>> Falta remover o pacote: digite a sua senha abaixo, se for pedida."; pacman -Q $prova >/dev/null 2>&1 && sudo pacman -R --noconfirm $prova
    echo "Pronto. Os arquivos do começo foram devolvidos. Rode agora:  bash $R/bandeja.sh desligar   (só para conferir e juntar o arquivo)" ;;
*) sed -n '3,6s/^# *//p' "$0"; exit 1 ;;
esac
