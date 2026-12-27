#!/bin/bash
# SerraOS — ajudante do teste das miniaturas da Dock no PC do Fernando. Rodar no Konsole, sem sudo na frente:
#   miniaturas.sh ligar        anota como o PC está, instala a prova e liga
#   miniaturas.sh foto NOME    dá 8 segundos para apontar na Dock e fotografa só a parte de baixo da tela
#   miniaturas.sh vidro        duas fotos com janelas de teste: o seu vidro e Desativado (volta sozinho)
#   miniaturas.sh desligar     desliga e remove a prova, confere se tudo voltou e junta o arquivo para enviar
# Não encerra a sessão, não fecha programas e não toca em contas, som ou brilho. Ligar e desligar reiniciam só a
# Dock e o topo, por alguns segundos.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
R="$HOME/SerraOS-miniaturas"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"
painel="$cfg/plasma-org.kde.plasma.desktop-appletsrc"; local_="$HOME/.local/share/plasma/plasmoids/org.serraos.lancador"
prova=serraos-prova-miniaturas
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
vidro() { kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g" "$1"; }

anotar() {          # anotar antes|depois
    local D="$R/$1"; rm -rf "$D"; mkdir -p "$D/config"
    for f in $arquivos; do cp "$cfg/$f" "$D/config/" 2>/dev/null; done
    ls -A "$cfg/autostart" > "$D/config/autostart" 2>/dev/null
    systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > "$D/config/servicos"
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q serraos-pure-glass plasma-desktop plasma-workspace libplasma kwin qt6-base firefox 2>/dev/null
        pacman -Q $prova 2>/dev/null || echo "Prova: não instalada"
        echo "Cópia do lançador na pasta do usuário: $(ls -d "$local_" 2>/dev/null || echo nenhuma)"
        echo "Tema: $(kreadconfig6 --group KDE --key LookAndFeelPackage) · cores: $(kreadconfig6 --group General --key ColorScheme)"
        echo "Vidro: $(v=$(vidro); echo "${v:-medium (padrão)}")"
        echo "Desfoque do KWin: $(busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur 2>/dev/null)"
        echo "Escala da tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | awk '/Scale:/{print $2}' | tr '\n' ' ')"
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

case "${1:-}" in
ligar)
    v=$(pacman -Q serraos-pure-glass | cut -d' ' -f2)
    [ "${v%-*}" = 0.7.2 ] || { echo "O Pure Glass instalado é o $v, e não o 0.7.2. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    [ -e "$local_/.prova-miniaturas" ] && { echo "A prova já está ligada. Para sair dela:  bash $R/miniaturas.sh desligar"; exit 1; }
    [ -e "$local_" ] && { echo "Já existe um lançador seu na pasta do usuário. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    pkg=$(ls "$aqui"/$prova-*.pkg.tar.zst 2>/dev/null | tail -n 1)
    [ -n "$pkg" ] || { echo "Não achei o pacote da prova ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }
    (cd "$aqui" && sha256sum --quiet -c pacote.sha256) || { echo "O pacote não confere com o que foi ensaiado. Nada foi alterado. Baixe o zip de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/miniaturas.sh" "$aqui/pacote.sha256" "$pkg" "$R/"
    anotar antes
    cat > "$R/COMO-VOLTAR.txt" <<V
Para voltar ao que o PC tinha antes, no Konsole:

  bash $R/miniaturas.sh desligar

Se esse comando não funcionar, estes três fazem a mesma coisa à mão:

  rm -rf $local_ $cfg/serraos-prova-miniaturasrc
  sudo pacman -R $prova
  systemctl --user restart plasma-plasmashell.service

Se a Dock e o topo sumirem, Ctrl+Alt+T abre o Konsole.
V
    echo; echo "A Dock e o topo vão sumir por alguns segundos e voltar. As janelas continuam abertas,"
    echo "mas salve antes o que estiver fazendo. A volta está explicada em  $R/COMO-VOLTAR.txt"
    read -r -p "Aperte Enter para ligar a prova (ou Ctrl+C para desistir)… " _
    sudo pacman -U --noconfirm "$R/$(basename "$pkg")" || { echo "A instalação não foi até o fim. A Dock continua como estava. Me mande o que apareceu."; exit 1; }
    if ! $prova ativar; then echo "A prova não ligou. A Dock continua como estava."; sudo pacman -R --noconfirm $prova >/dev/null; exit 1; fi
    for _ in $(seq 30); do sleep 1; journalctl --user -u plasma-plasmashell.service --since "-60s" --no-pager -o cat 2>/dev/null | grep -q "tarefas encontradas" && break; done
    [ "$(systemctl --user is-active plasma-plasmashell.service)" = active ] && echo && echo "Ligada. Espere a Dock aparecer e comece pelo teste 1." \
        || { echo "O Plasma não voltou sozinho. Rode:  bash $R/miniaturas.sh desligar"; exit 1; }
    ;;
foto)
    nome=$(printf '%s' "${2:-foto}" | tr -cd 'a-zA-Z0-9-'); mkdir -p "$R/fotos"
    echo "Aponte agora para o ícone na Dock e deixe o mouse parado."
    for s in 8 7 6 5 4 3 2 1; do printf '\r  foto em %s s ' "$s"; sleep 1; done; echo
    fotografar "$R/fotos/$nome.png"
    ;;
vidro)
    [ -e "$local_/.prova-miniaturas" ] || { echo "A prova não está ligada."; exit 1; }
    guardado=$(vidro); fundo=""; mkdir -p "$R/fotos"
    devolver() {
        if [ -n "$guardado" ]; then kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --notify "$guardado"
        else kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --notify --delete; fi
        [ -n "$fundo" ] && kill "$fundo" 2>/dev/null; rm -f "$R/janelas.qml"
    }
    trap devolver EXIT
    cat > "$R/janelas.qml" <<'Q'
import QtQuick
import QtQml
QtObject {
    id: r
    readonly property var a: Qt.application.arguments
    property int falta: 12
    property Timer t: Timer { interval: 1000; running: true; repeat: true; onTriggered: if (r.falta > 0) r.falta-- }
    property Instantiator j: Instantiator {
        model: ["Serra", "Vale"]
        delegate: Window {
            required property int index
            required property string modelData
            title: modelData; width: 900; height: 560; visible: true; color: index ? "#1f5c57" : "#26333F"
            Text {
                anchors.centerIn: parent; color: "white"; font.pixelSize: 30; horizontalAlignment: Text.AlignHCenter
                text: "Foto " + r.a[r.a.length - 1] + " de 2\n\nPare o mouse no ícone novo da Dock,\no último da direita, e espere.\n\n" + (r.falta > 0 ? "A foto sai sozinha em " + r.falta + " s" : "Fotografando…")
            }
        }
    }
}
Q
    qml=$(command -v qml6 || echo /usr/lib/qt6/bin/qml); habitual=${guardado:-medium}; outro=off; [ "$habitual" = off ] && outro=medium
    echo "São 2 fotos do vidro. Minimize as suas janelas, para o papel de parede aparecer atrás da Dock."
    echo "Vão abrir duas janelas de teste, com as instruções escritas nelas. Elas fecham sozinhas."
    read -r -p "Aperte Enter para começar… " _
    n=0
    for nivel in "$habitual" "$outro"; do
        n=$((n + 1)); kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --notify "$nivel"; sleep 1
        "$qml" "$R/janelas.qml" -- $n >/dev/null 2>&1 & fundo=$!
        sleep 13.5; fotografar "$R/fotos/vidro-$n-$nivel.png"
        kill $fundo 2>/dev/null; wait $fundo 2>/dev/null; fundo=""; sleep 1.5
    done
    devolver; trap - EXIT
    echo; echo "Pronto. O vidro voltou para: $(v=$(vidro); echo "${v:-medium (padrão)}")"
    ;;
desligar)
    [ -d "$R/antes/config" ] || { echo "Não achei o registro do começo (o \"ligar\" não foi feito neste PC)."; exit 1; }
    desde=$(date -d "$(stat -c %y "$R/COMO-VOLTAR.txt")" '+%Y-%m-%d %H:%M:%S')
    journalctl --user --since "$desde" --no-pager -o cat 2>/dev/null | grep -E 'serraos|plasmashell' | grep -iE 'miniaturas.*(error|Cannot|TypeError|ReferenceError|não tem|diferente|sem os)|Binding loop.*miniaturas|segfault|core dumped' | sort | uniq -c | sort -rn | head -12 > "$R/avisos.txt"
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|kwin|firefox'); quedas=${quedas:-0}
    if [ -e "$local_/.prova-miniaturas" ]; then
        echo "A Dock e o topo vão sumir por alguns segundos e voltar como eram."
        $prova desativar || { rm -rf "$local_" "$cfg/serraos-prova-miniaturasrc"; systemctl --user restart plasma-plasmashell.service; }
    fi
    if pacman -Q $prova >/dev/null 2>&1; then echo; echo ">>> Falta remover o pacote: digite a sua senha abaixo e espere o \"Pronto\"."; sudo pacman -R --noconfirm $prova || echo "O pacote ainda está instalado, mas desligado. Rode este comando de novo."; fi
    sleep 12; anotar depois; sobra=""
    for x in "$local_" "$cfg/serraos-prova-miniaturasrc" /usr/share/serraos/prova-miniaturas /usr/lib/qt6/qml/org/serraos/miniaturas; do [ -e "$x" ] && sobra="$sobra $x"; done
    mudou=$(comparar)
    { echo "SerraOS · miniaturas da Dock no PC"; sha256sum "$R"/$prova-*.pkg.tar.zst | sed "s#$R/##"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== O que mudou nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Sobras da prova: ${sobra:-nenhuma}"; echo "== Quedas do Plasma, do KWin ou do Firefox durante a prova: $quedas"
      echo; echo "== Avisos da prova no diário (nada abaixo = nenhum)"; cat "$R/avisos.txt"; echo "(fim)"; } > "$R/estado.txt"
    sem_nomes "$R/estado.txt"; rm -f "$R/avisos.txt" "$R/SerraOS-miniaturas-pc.zip"
    mkdir -p "$R/fotos"; (cd "$R" && bsdtar -a -cf SerraOS-miniaturas-pc.zip estado.txt fotos)
    echo
    if [ -z "$sobra" ] && ! pacman -Q $prova >/dev/null 2>&1; then echo "Pronto. A prova saiu e a Dock voltou a ser a da 0.7.2."; else echo "Atenção: sobrou alguma coisa da prova. Me mande o arquivo abaixo."; fi
    [ -z "$mudou" ] || echo "Alguma configuração ficou diferente do começo; está anotado no arquivo."
    echo "Me envie o arquivo:  $R/SerraOS-miniaturas-pc.zip"
    ;;
*) sed -n '3,6s/^# *//p' "$0"; exit 1 ;;
esac
