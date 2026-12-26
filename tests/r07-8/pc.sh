#!/bin/bash
# SerraOS 0.7 r8 — ajudante da consolidação no PC do Fernando. Rodar no Konsole, sem sudo:
#   pc.sh antes     anota o estado de hoje, guarda os pacotes de hoje e tira os dois recortes da Central
#   pc.sh depois    o mesmo depois da atualização, e compara com o "antes"
# Não instala nem atualiza nada, não encerra a sessão e não toca em conta, som, brilho ou painéis. A única
# coisa que muda, por alguns segundos, é o nível de vidro — e volta sozinho ao que estava.
etapa="${1:-}"
case "$etapa" in antes|depois) ;; *) sed -n '3,4s/^# *//p' "$0"; exit 1 ;; esac
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo."; exit 1; }
R="$HOME/SerraOS-r8"; D="$R/$etapa"; V="$R/pacotes-de-hoje"
cfg="$HOME/.config"; painel="$cfg/plasma-org.kde.plasma.desktop-appletsrc"
[ "$etapa" = depois ] && [ ! -d "$R/antes/config" ] && { echo "Falta rodar a parte \"antes\" primeiro."; exit 1; }
[ "$etapa" = antes ] && [ -d "$R/antes" ] && pacman -Q serraos-pure-glass | grep -q ' 0\.7' && { echo "O PC já está na 0.7.0; o \"antes\" fica como está."; exit 1; }
rm -rf "$D"; mkdir -p "$D/config" "$V"
rel="$D/estado.txt"

# ---------------------------------------------------------------- estado
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc kdeglobals kglobalshortcutsrc plasmanotifyrc serraos-onedrive-painelrc"
for f in $arquivos; do cp "$cfg/$f" "$D/config/" 2>/dev/null; done
ls -A "$cfg/autostart" > "$D/config/autostart" 2>/dev/null
systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > "$D/config/servicos"
desfoque=$(busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur 2>/dev/null)
{
    echo "SerraOS r8 · $etapa · $(date '+%d/%m/%Y %H:%M')"
    echo "Sessão desde: $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
    echo; echo "## Pacotes"
    pacman -Q | grep -E '^serraos-(pure-glass|prova-0|onedrive|visual|aparencia|desktop)'
    pacman -Q plasma-workspace kwin qt6-base linux-serraos 2>/dev/null
    echo "Outras atualizações esperando (última conferência): $(pacman -Qu 2>/dev/null | wc -l)"
    echo; echo "## Pure Glass"
    serraos-pure-glass estado
    command -v serraos-prova-07 >/dev/null && LC_ALL=C serraos-prova-07 estado
    echo "Botões da Central no painel: $(grep -c '^plugin=org.serraos.controle$' "$painel")"
    echo "Desfoque do KWin: $desfoque"
    echo "Hora e temperatura de teste: $(sed -n '/^\[Teste\]/,/^\[/p' "$cfg/serraos-topo-livrerc" | grep -E '^(Hora|Temperatura)=' || echo nenhuma)"
    echo; echo "## Som"
    echo "Saída: $(wpctl inspect @DEFAULT_AUDIO_SINK@ | sed -n 's/.*node.description = //p')"
    wpctl get-volume @DEFAULT_AUDIO_SINK@
    echo; echo "## Brilho"
    for b in $(busctl --user --list tree org.kde.ScreenBrightness 2>/dev/null | grep -E '/display[0-9]+$'); do
        for p in Brightness MaxBrightness; do busctl --user get-property org.kde.ScreenBrightness "$b" org.kde.ScreenBrightness.Display $p; done
    done
    echo; echo "## OneDrive"
    systemctl --user list-units 'serraos-onedrive@*' --all --no-legend --no-pager | awk '{print $1, $3, $4}' | sed 's/^● //'
    echo "Contas conectadas: $(find "$cfg" "$HOME/.local/share" -maxdepth 4 -name refresh_token -size +0 2>/dev/null | wc -l)"
    echo; echo "## Avisos do SerraOS no diário desta sessão"
    journalctl --user --no-pager -o cat --since "$(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service | sed 's/ [A-Z+-][A-Z0-9+-]*$//; s/^[^ ]* //')" 2>/dev/null \
        | grep -i serraos | grep -iE 'error|Cannot|Binding loop|not a type|unavailable|indispon' | sort | uniq -c | sort -rn | head -8
    echo "(fim)"
} > "$rel" 2>&1

if [ "$etapa" = antes ]; then
    echo "Guardando os pacotes de hoje em $V ..."
    for p in serraos-pure-glass serraos-prova-07 serraos-onedrive-painel serraos-visual; do
        v=$(pacman -Q $p 2>/dev/null | cut -d' ' -f2) || continue; [ -n "$v" ] || continue
        a=x86_64; [ $p = serraos-visual ] && a=any
        for s in "" .sig; do
            curl -fsSL -o "$V/$p-$v-$a.pkg.tar.zst$s" "https://github.com/NandoferSilva/serraos/releases/download/repo/$p-$v-$a.pkg.tar.zst$s" || echo "  não baixou: $p-$v$s"
        done
    done
    {
        echo "Para voltar ao que o PC tinha antes da 0.7.0 (uma linha só, no Konsole):"
        echo; echo "  sudo pacman -U $(ls "$V"/*.pkg.tar.zst | grep -v visual | tr '\n' ' ')"
        echo; echo "Depois, sair da sessão e entrar de novo."
        echo "Só o painel do OneDrive:  sudo pacman -U $(ls "$V"/serraos-onedrive-painel*.zst)"
        echo "Só tirar a Central, na 0.7.0:  serraos-pure-glass central retirar"
    } > "$R/COMO-VOLTAR.txt"
    { echo; echo "## Pacotes guardados"; (cd "$V" && ls -1); } >> "$rel"
else
    {
        echo; echo "## O que mudou nas configurações (nada abaixo = igual)"
        for f in $arquivos autostart servicos; do
            for d in antes depois; do
                grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name)|^$' "$R/$d/config/$f" 2>/dev/null > /tmp/r8-$d.txt
            done
            case $f in
                serraos-onedrive-painelrc) cmp -s /tmp/r8-antes.txt /tmp/r8-depois.txt || echo "$f: mudou" ;;
                kglobalshortcutsrc) diff <(grep , /tmp/r8-antes.txt) <(grep , /tmp/r8-depois.txt) | grep '^[<>]' | sed "s/^/$f: /" ;;
                kdeglobals) diff <(grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' /tmp/r8-antes.txt) <(grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' /tmp/r8-depois.txt) | grep '^[<>]' | sed "s/^/$f: /" ;;
                *) diff /tmp/r8-antes.txt /tmp/r8-depois.txt | grep '^[<>]' | sed "s/^/$f: /" ;;
            esac
        done | head -40
        rm -f /tmp/r8-antes.txt /tmp/r8-depois.txt
        echo "(fim)"; echo; echo "## Pontos de restauração"
        sudo -n snapper -c root list 2>/dev/null | tail -n 3
        grep -E 'upgraded|removed|installed' /var/log/pacman.log | grep -E "^\[$(date +%Y-%m-%d)" | sed 's/^\[[^]]*\] \[ALPM\] //' | tail -n 40
    } >> "$rel"
fi

# ---------------------------------------------------------------- recortes da Central: Médio e Desativado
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
    property int falta: 9
    title: "SerraOS r8"; visible: true; visibility: Window.Maximized; color: "#f4f4f4"
    Row { layoutDirection: Qt.RightToLeft; anchors.right: parent.right; Repeater { model: Math.ceil(j.width / 200); Rectangle { required property int index; width: 200; height: j.height; color: index % 2 ? "#101010" : "#f4f4f4" } } }
    Rectangle {
        x: 80; anchors.verticalCenter: parent.verticalCenter; width: 1000; height: 260; radius: 20; color: "#26333F"
        Text {
            anchors.centerIn: parent; color: "white"; font.pixelSize: 34; horizontalAlignment: Text.AlignHCenter
            text: "Foto " + j.a[j.a.length - 1] + " de 2\n\nClique no botão da Central, no alto à direita,\ne tire o mouse de cima dela.\n" + (j.falta > 0 ? "A foto sai sozinha em " + j.falta + " s" : "Fotografando…")
        }
    }
    Timer { interval: 1000; running: true; repeat: true; onTriggered: if (j.falta > 0) j.falta-- }
}
Q
echo
echo "Agora são 2 fotos da Central. Vai abrir uma janela listrada, com as instruções escritas nela."
read -r -p "Aperte Enter para começar… " _
n=0
for nivel in medium off; do
    n=$((n + 1))
    kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --notify $nivel
    sleep 1
    "$qml" "$R/fundo.qml" -- $n >/dev/null 2>&1 & fundo=$!
    sleep 10.5
    t="$D/tela.png"; rm -f "$t"
    spectacle -b -n -f -o "$t" 2>/dev/null
    for _ in $(seq 20); do [ -s "$t" ] && break; sleep 0.5; done
    sleep 0.5; kill $fundo 2>/dev/null; wait $fundo 2>/dev/null; fundo=""
    l=$(ffprobe -v error -show_entries stream=width -of csv=p=0 "$t" 2>/dev/null)
    ffmpeg -v error -y -i "$t" -vf "crop=600:420:$(( ${l:-2560} - 600 )):0" "$D/central-$etapa-$nivel.png" || echo "  a foto $n não saiu"
    rm -f "$t"; sleep 1.5
done
devolver; trap - EXIT; rm -f "$R/fundo.qml"
{ echo; echo "Vidro de volta em: $(kreadconfig6 --file serraos-pure-glassrc --group Materiais --key Transparencia --default 'medium (padrão)')"; } >> "$rel"

# sem o nome do usuário no que vai ser enviado
sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g" "$rel"
z="$R/SerraOS-r8-$etapa.zip"; rm -f "$z"
(cd "$D" && bsdtar -a -cf "$z" estado.txt central-*.png)
echo; echo "Pronto. Me envie o arquivo:  $z"
[ "$etapa" = antes ] && echo "A volta está explicada em:  $R/COMO-VOLTAR.txt"
exit 0
