#!/bin/bash
# SerraOS 0.7.2 — ajudante do teste do calendário no PC do Fernando. Rodar no Konsole, sem sudo:
#   pc.sh antes     anota o estado de hoje e guarda o pacote de hoje, para poder voltar (não mostra nada na tela)
#   pc.sh depois    anota de novo, compara com o "antes" e tira as duas fotos do calendário
# Não instala nem atualiza nada, não encerra a sessão e não toca em conta, som, brilho ou painéis. No "depois",
# a única coisa que muda, por alguns segundos, é o nível de vidro — e volta sozinho ao que estava.
etapa="${1:-}"
case "$etapa" in antes|depois) ;; *) sed -n '3,4s/^# *//p' "$0"; exit 1 ;; esac
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo."; exit 1; }
R="$HOME/SerraOS-calendario"; D="$R/$etapa"; V="$R/pacote-de-hoje"
cfg="$HOME/.config"; painel="$cfg/plasma-org.kde.plasma.desktop-appletsrc"
versao=$(pacman -Q serraos-pure-glass | cut -d' ' -f2)
[ "$etapa" = depois ] && [ ! -d "$R/antes/config" ] && { echo "Falta rodar a parte \"antes\" primeiro."; exit 1; }
[ "$etapa" = depois ] && [ "${versao%-*}" != 0.7.2 ] && { echo "O Pure Glass instalado ainda é o $versao. Falta a atualização."; exit 1; }
[ "$etapa" = antes ] && [ "${versao%-*}" != 0.7.1 ] && { echo "O Pure Glass instalado é o $versao, e não o 0.7.1. Me avise antes de seguir."; exit 1; }
rm -rf "$D"; mkdir -p "$D/config" "$V"
rel="$D/estado.txt"

# ---------------------------------------------------------------- estado
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc kdeglobals kglobalshortcutsrc plasmanotifyrc "
for f in $arquivos; do cp "$cfg/$f" "$D/config/" 2>/dev/null; done
ls -A "$cfg/autostart" > "$D/config/autostart" 2>/dev/null
systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > "$D/config/servicos"
desfoque=$(busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur 2>/dev/null)
{
    echo "SerraOS calendário · $etapa · $(date '+%d/%m/%Y %H:%M')"
    echo "Sessão desde: $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
    echo; echo "## Pacotes"
    pacman -Q | grep -E '^serraos-(pure-glass|onedrive|visual|aparencia|desktop)'
    pacman -Q plasma-workspace kwin qt6-base linux-serraos 2>/dev/null
    echo "Outras atualizações esperando (última conferência): $(pacman -Qu 2>/dev/null | wc -l)"
    echo; echo "## Pure Glass"
    serraos-pure-glass estado
    echo "Cópia do relógio na pasta do usuário: $(ls -d "$HOME/.local/share/plasma/plasmoids/org.serraos.topo.relogio" 2>/dev/null || echo nenhuma)"
    echo "Escala da tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | awk '/Scale:/{print $2}' | tr '\n' ' ')"
    echo "Relógio de reserva em uso nesta sessão: $(journalctl --user -b --no-pager -o cat 2>/dev/null | grep -c 'sem o relógio do Plasma') (0 = não)"
    echo "Botões da Central no painel: $(grep -c '^plugin=org.serraos.controle$' "$painel")"
    echo "Desfoque do KWin: $desfoque"
    echo "Hora e temperatura de teste: $(sed -n '/^\[Teste\]/,/^\[/p' "$cfg/serraos-topo-livrerc" | grep -E '^(Hora|Temperatura)=' || echo nenhuma)"
    echo; echo "## Som"
    echo "Saída: $(wpctl inspect @DEFAULT_AUDIO_SINK@ | sed -n 's/.*node.description = //p')"
    wpctl get-volume @DEFAULT_AUDIO_SINK@
    echo; echo "## Avisos do SerraOS no diário desta sessão"
    journalctl --user --no-pager -o cat --since "$(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service | sed 's/ [A-Z+-][A-Z0-9+-]*$//; s/^[^ ]* //')" 2>/dev/null \
        | grep -i serraos | grep -iE 'error|Cannot|Binding loop|not a type|unavailable|indispon' | sort | uniq -c | sort -rn | head -8
    echo "(fim)"
} > "$rel" 2>&1

if [ "$etapa" = antes ]; then
    echo "Guardando o pacote de hoje em $V ..."
    f="serraos-pure-glass-$versao-x86_64.pkg.tar.zst"
    for x in "" .sig; do
        cp "/var/cache/pacman/pkg/$f$x" "$V/" 2>/dev/null \
            || curl -fsSL -o "$V/$f$x" "https://github.com/NandoferSilva/serraos/releases/download/repo/$f$x" || echo "  não consegui guardar: $f$x"
    done
    [ -s "$V/$f" ] || { echo "Sem o pacote de hoje guardado não dá para voltar. Não atualize ainda e me avise."; exit 1; }
    {
        echo "Para voltar ao que o PC tinha antes do calendário novo (uma linha só, no Konsole):"
        echo; echo "  sudo pacman -U $V/$f"
        echo; echo "Depois, sair da sessão e entrar de novo. As preferências ficam como estão."
    } > "$R/COMO-VOLTAR.txt"
    { echo; echo "## Pacote guardado"; (cd "$V" && ls -1); } >> "$rel"
else
    {
        echo; echo "## O que mudou nas configurações (nada abaixo = igual)"
        for f in $arquivos autostart servicos; do
            for d in antes depois; do
                grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name)|^$' "$R/$d/config/$f" 2>/dev/null > /tmp/cal-$d.txt
            done
            case $f in
                kglobalshortcutsrc) diff <(grep , /tmp/cal-antes.txt) <(grep , /tmp/cal-depois.txt) | grep '^[<>]' | sed "s/^/$f: /" ;;
                kdeglobals) diff <(grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' /tmp/cal-antes.txt) <(grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' /tmp/cal-depois.txt) | grep '^[<>]' | sed "s/^/$f: /" ;;
                *) diff /tmp/cal-antes.txt /tmp/cal-depois.txt | grep '^[<>]' | sed "s/^/$f: /" ;;
            esac
        done | head -40
        rm -f /tmp/cal-antes.txt /tmp/cal-depois.txt
        echo "(fim)"; echo; echo "## Pontos de restauração"
        sudo -n snapper -c root list 2>/dev/null | tail -n 3
        grep -E 'upgraded|removed|installed' /var/log/pacman.log | grep -E "^\[$(date +%Y-%m-%d)" | sed 's/^\[[^]]*\] \[ALPM\] //' | tail -n 40
    } >> "$rel"
fi

limpar_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g" "$rel"; }
if [ "$etapa" = antes ]; then
    limpar_nomes
    echo; echo "Pronto. Pode seguir para a atualização. A volta está explicada em:  $R/COMO-VOLTAR.txt"
    exit 0
fi

# ---------------------------------------------------------------- fotos do calendário: o vidro de sempre e Desativado
guardado=$(kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia)
devolver() {
    if [ -n "$guardado" ]; then kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --notify "$guardado"
    else kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --notify --delete; fi
    [ -n "$fundo" ] && kill "$fundo" 2>/dev/null
}
trap devolver EXIT
qml=$(command -v qml6 || echo /usr/lib/qt6/bin/qml)
cat > "$R/fundo.qml" <<'Q'
import QtQuick
import QtQuick.Window
Window {
    id: j
    readonly property var a: Qt.application.arguments
    property int falta: 10
    title: "SerraOS"; visible: true; visibility: Window.Maximized; color: "#e9eef2"
    Rectangle { width: j.width / 2; height: j.height; color: "#1b2733" }
    Rectangle {
        anchors.horizontalCenter: parent.horizontalCenter; y: j.height * 0.55; width: 1000; height: 260; radius: 20; color: "#26333F"
        Text {
            anchors.centerIn: parent; color: "white"; font.pixelSize: 34; horizontalAlignment: Text.AlignHCenter
            text: "Foto " + j.a[j.a.length - 1] + " de 2\n\nClique na hora, no alto da tela,\ne traga o mouse para cá.\n" + (j.falta > 0 ? "A foto sai sozinha em " + j.falta + " s" : "Fotografando…")
        }
    }
    Timer { interval: 1000; running: true; repeat: true; onTriggered: if (j.falta > 0) j.falta-- }
}
Q
habitual=${guardado:-medium}; [ "$habitual" = off ] && habitual=medium
echo
echo "Agora são 2 fotos do calendário. Vai abrir uma tela metade escura, metade clara, com as instruções escritas nela."
echo "É só para comparar o vidro; ela fecha sozinha."
read -r -p "Aperte Enter para começar… " _
n=0
for nivel in "$habitual" off; do
    n=$((n + 1))
    kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --notify "$nivel"
    sleep 1
    "$qml" "$R/fundo.qml" -- $n >/dev/null 2>&1 & fundo=$!
    sleep 11.5
    t="$D/tela.png"; rm -f "$t"
    spectacle -b -n -f -o "$t" 2>/dev/null
    for _ in $(seq 20); do [ -s "$t" ] && break; sleep 0.5; done
    sleep 0.5; kill $fundo 2>/dev/null; wait $fundo 2>/dev/null; fundo=""
    l=$(ffprobe -v error -show_entries stream=width -of csv=p=0 "$t" 2>/dev/null)
    ffmpeg -v error -y -i "$t" -vf "crop=640:480:$(( (${l:-2560} - 640) / 2 )):0" "$D/calendario-$n-$nivel.png" || echo "  a foto $n não saiu"
    rm -f "$t"; sleep 1.5
done
devolver; trap - EXIT; rm -f "$R/fundo.qml"
{ echo; echo "Vidro de volta em: $(kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --default 'medium (padrão)')"; } >> "$rel"

# sem o nome do usuário no que vai ser enviado
limpar_nomes
z="$R/SerraOS-calendario-pc.zip"; rm -f "$z"
(cd "$D" && bsdtar -a -cf "$z" estado.txt calendario-*.png)
echo; echo "Pronto. Me envie o arquivo:  $z"
exit 0
