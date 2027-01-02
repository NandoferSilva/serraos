#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.18-1 no PC do Fernando (Piloto 07, rodada 2). No Konsole, sem sudo na frente:
#   conferencia.sh antes       antes de atualizar: anota versões, cidade, bandeja e preferências
#   conferencia.sh tempo       cena 1: o painel do Tempo
#   conferencia.sh cidade      cena 2: a cidade e a bandeja
#   conferencia.sh teclado     cena 3: ponteiro e teclado na grade
#   conferencia.sh fim         confere tudo e junta o arquivo para enviar
# Só lê: não instala, não troca a cidade e não consulta o serviço do tempo. O nome da cidade não sai no arquivo.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.18"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; pg=serraos-pure-glass; nova=0.7.18-1; velha=0.7.17-1; cl=serraos-clima; clnova=0.1.2-1; hash=6f734a73e4f320a38e77336caf3c01cf61f310624dd78c281a4c12a71294ee9c; hashcl=430fd02df6ffc6a8a98d6cbb79db88cdc4fb2c1d0ce982d07705b8791f7b4cec
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc plasmaparc kdedefaults/plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc knighttimerc"
versao() { pacman -Q "$1" 2>/dev/null | cut -d' ' -f2; }
ler() { kreadconfig6 --file "$1" --group "$2" --key "$3" --default "$4"; }
sem_nomes() { sed -i -E "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g; s/\b(lugar|nomeLugar|placeInfo|placeDisplayName|Latitude|Longitude)=.*/\1=(omitido)/; s/clima pronto \(.*\)/clima pronto (cidade omitida)/" "$1"; }
silencio() { busctl --user get-property org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited 2>/dev/null | grep -q true && echo ligado || echo desligado; }
pausa() { read -r -p "$1" _ || true; }
sn() { local r; read -r -p "$1 (s/n) " r || r="?"; echo "$1 $r" >> "$R/testes.txt"; }
frase() { local r; read -r -p "$1 " r || r=""; echo "$1 ${r:-(nada)}" >> "$R/testes.txt"; }
nota() { echo "$*" | tee -a "$R/testes.txt"; }
tema() { ler kdeglobals KDE LookAndFeelPackage '?'; }
no_uso() { local p; p=$(pgrep -u "$(id -u)" -xo plasmashell) && [ $(($(date +%s) - $(ps -o etimes= -p "$p"))) -gt "$(stat -c %Y "/var/lib/pacman/local/$pg-$(versao $pg)/desc")" ]; }
precisa() {
    [ -f "$R/antes/estado.txt" ] || { echo "Falta o \"antes\". Me avise."; exit 1; }
    [ "$(versao $pg)" = "$nova" ] || { echo "O Pure Glass instalado é o $(versao $pg), e não o $nova. Atualize antes:  sudo pacman -Syu"; exit 1; }
    [ "$(versao $cl)" = "$clnova" ] || { echo "O clima instalado é o $(versao $cl), e não o $clnova. Me avise antes de seguir."; exit 1; }
    no_uso || { echo "A versão nova ainda não entrou. Encerre a sessão, entre de novo e repita. Se já fez isso, me avise."; exit 1; }
}
anotar() {
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q $pg $cl serraos-visual plasma-workspace kwin qt6-base dolphin mangohud linux-serraos mesa 2>/dev/null
        for p in $pg $cl; do LC_ALL=C pacman -Qkk $p 2>&1 | tail -n 1; done
        echo "Pacotes de prova: $(pacman -Qq | grep -E 'serraos.*(prova|mare)' | tr '\n' ' ' | grep . || echo nenhum)"
        serraos-pure-glass estado 2>/dev/null | grep -iE 'progresso|dock|miniatura|na tela|controle|bandeja|linha|transfer|discos|tempo'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+|Vrr: *[a-zA-Z]+' | tr '\n' ' ')"
        echo "Tema: $(tema) · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)')"
        echo "Dock: $(ler_dock)"
        echo "Sino sempre à vista: $(grep -E '^shownItems=.*notifications' "$cfg/plasma-org.kde.plasma.desktop-appletsrc" >/dev/null && echo sim || echo não)"
        python3 -I "$aqui/cidades.py"
        echo "Volume máximo aumentado: $(ler plasmaparc General RaiseMaximumVolume false)"
        echo "Perfil de energia: $(perfil) · oferecidos: $(perfis)"
        bloqueios
        python3 -I "$aqui/aparelhos.py"
for x in "$pg-$nova $hash" "$cl-$clnova $hashcl"; do f="/var/cache/pacman/pkg/${x% *}-x86_64.pkg.tar.zst"; [ -f "$f" ] && { [ "$(sha256sum "$f" | cut -d' ' -f1)" = "${x#* }" ] && echo "Arquivo baixado, ${x% *}: é o mesmo que foi ensaiado" || echo "Arquivo baixado, ${x% *}: DIFERENTE do ensaiado"; }; done
        echo "Não perturbe: $(silencio)"
    } > "$D/estado.txt" 2>&1
    configuracao > "$D/tela.txt"
}
ler_dock() { busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s 'panels().forEach(function (p) { if (p.location === "bottom") print("esconder: " + p.hiding + ", altura: " + p.height); });' 2>/dev/null | sed 's/^s "//; s/"$//; s/\\n//g'; }
limpo() { grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|Seen)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
    kglobalshortcutsrc) grep , ;; plasmaparc) grep -v '^RaiseMaximumVolume=false$' ;; kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;; *) cat ;; esac; }
comparar() { local f; for f in $arquivos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }

# a configuração inteira da tela, para comparar antes e depois
configuracao() { timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g'; }
quantas() { configuracao | grep -cE '^[[:space:]]*connected|^Output:.* connected'; }
perfil() { powerprofilesctl get 2>/dev/null || echo "não oferecido"; }
perfis() { local p; p=$(powerprofilesctl list 2>/dev/null | grep -oE '^[* ] [a-z-]+:' | tr -d '*: ' | tr '\n' ' '); echo "${p:-nenhum}"; }
# quem pede para não suspender: o Plasma (o bloqueio manual e o modo de apresentação) e quantos outros aplicativos
bloqueios() { python3 -I - "${1:-}" <<'P'
import json, subprocess, sys
l = []
for s in ("org.kde.Solid.PowerManagement.PolicyAgent", "org.kde.Solid.PowerManagement"):
    r = subprocess.run(["busctl", "--user", "--json=short", "get-property", s, "/org/kde/Solid/PowerManagement/PolicyAgent", "org.kde.Solid.PowerManagement.PolicyAgent", "RequestedInhibitions"], capture_output=True, text=True)
    if r.returncode == 0: l = json.loads(r.stdout)["data"]; break
else: print("?" if sys.argv[1] else "Bloqueios de suspensão: não consegui ler"); sys.exit()
p = sum("plasmashell" in x[1] for x in l); o = sorted({x[1] for x in l if "plasmashell" not in x[1]})
print(p if sys.argv[1] else f"Bloqueios de suspensão: pelo painel (manual ou apresentação) {p} · de outros aplicativos {len(o)}{': ' + ', '.join(o) if o else ''}")
P
}
# espera o valor chegar, e anota o observado ao lado do esperado
espera() { local k v; for k in 1 2 3 4 5 6 7 8; do v=$($2 ${4:-}); [ "$v" = "$3" ] && break; sleep 0.7; done; nota "$1: esperado $3, observado $v"; }
# o que a cena não pode mudar: cidades, dia e noite, e tema
guardado() { python3 -I "$aqui/cidades.py" tudo | sha256sum | cut -c1-16; ler kdeglobals KDE AutomaticLookAndFeel false; }

case "${1:-}" in
antes)
    v=$(versao $pg); case "$v" in "$velha") ;; "$nova") echo "Você já tinha atualizado: anoto como está agora." ;; *) echo "O Pure Glass instalado é o ${v:-?}, e não o $velha. Nada foi feito. Me avise antes de seguir."; exit 1 ;; esac
    for x in python3 pactl bluetoothctl busctl; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Me avise."; exit 1; }; done
    [ -f "$aqui/aparelhos.py" ] && [ -f "$aqui/cidades.py" ] || { echo "Falta um arquivo ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/conferencia.sh" "$aqui/aparelhos.py" "$aqui/cidades.py" "$R/"
    anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/testes.txt"
    echo "Anotado:"; sed -n '/^Tema/,$p' "$R/antes/estado.txt" | sed 's/^/  · /'
    [ "$v" = "$nova" ] && exit 0
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois salve o que estiver aberto, encerre a sessão e entre de novo." ;;
tempo)
    precisa; nota "== tempo · $(date '+%H:%M:%S') · tema $(tema)"
    echo; echo "Responder aqui no Konsole fecha o painel do Tempo. Faça cada parte inteira e só depois responda."
    echo; echo "1. Clique na temperatura, no canto superior esquerdo, e olhe o painel."
    echo "   Se aparecer \"Buscando o tempo…\" ou \"Tempo indisponível\", espere uns 2 minutos e abra de novo."
    pausa "Enter depois de olhar… "
    sn "Aparecem a sua cidade, a serra e \"Atualizado às…\", com o crédito do Open-Meteo?"; sn "A temperatura grande é a mesma do topo?"
    h=$(date +%-H); l=""; for k in 1 2 3 4; do l="$l$(printf '%02dh' $(((h + k) % 24))) "; done
    nota "Horas esperadas às $(date '+%H:%M'): Agora $l"; sn "A faixa mostra Agora e, depois, $l?"; sn "Os textos e desenhos estão bons de ler, sem corte?"
    frase "Precisou esperar os dados chegarem? (Enter se não)"
    echo; echo "2. Abra o painel, guarde o horário de \"Atualizado às\", clique fora e abra de novo. Depois aperte Esc."; pausa "Enter quando terminar… "
    sn "Clicar fora fechou o painel?"; sn "Ao abrir de novo, o horário era o mesmo?"; sn "Esc fechou?"
    echo; echo "3. Abra o painel mais uma vez e tire um print só dele (Spectacle, região retangular). Guarde para me mandar."; pausa "Enter quando terminar… "
    frase "Algo diferente? (Enter se não)" ;;
cidade)
    precisa; nota "== cidade · $(date '+%H:%M:%S') · tema $(tema)"; g0=$(guardado); python3 -I "$aqui/cidades.py" | tee -a "$R/testes.txt"
    echo; echo "1. Olhe a barra do topo, à direita."; sn "A nuvem da previsão saiu?"; sn "O sino, a nuvem do OneDrive e os outros ícones continuam lá?"
    echo; echo "2. Clique na seta da bandeja e entre em Previsão do tempo."; pausa "Enter depois de olhar… "; sn "A previsão estava na lista da seta?"; sn "Ela mostra a sua cidade?"
    echo; echo "3. Agora sem escolher nenhuma cidade nova:"; echo "   abra o Tempo no canto esquerdo e clique em Mudar local;"; echo "   digite  sao jose  e aperte Enter;"; echo "   desça algumas linhas com a seta para baixo;"; echo "   aperte Esc uma vez."; pausa "Enter quando terminar… "
    sn "Apareceu a lista, com a sigla do estado nas cidades do Brasil?"; sn "As setas andaram pela lista, com o contorno?"; sn "Esc voltou para o tempo da sua cidade?"
    [ "$(guardado)" = "$g0" ] && nota "Cidade, dia e noite e troca de tema: iguais aos do começo da cena" || nota "Cidade, dia e noite ou troca de tema: MUDOU nesta cena"
    frase "Algo diferente? (Enter se não)" ;;
teclado)
    precisa; nota "== teclado · $(date '+%H:%M:%S') · tema $(tema)"; [ "$(grep -c '^pin=true' "$cfg/plasma-org.kde.plasma.desktop-appletsrc")" = 0 ] || { nota "O alfinete da bandeja está ligado"; echo "   Solte o alfinete no alto do painel antes de seguir."; }
    echo; echo "Responder aqui fecha o painel. Faça cada parte inteira e só depois responda."
    echo; echo "1. Clique na seta da bandeja. Passe o mouse em Cofres e saia para uma área vazia da tela, sem clicar."; pausa "Enter quando terminar… "
    sn "Com o mouse em Cofres, só o fundo suave, sem contorno?"; sn "Ao sair, não ficou nada marcado?"
    echo; echo "2. Clique na seta de novo e deixe o mouse parado em Cofres. Aperte Tab uma vez. Depois use as setas do teclado. Por fim, mexa o mouse."; pausa "Enter quando terminar… "
    sn "O primeiro Tab mostrou o contorno em Cofres?"; sn "As setas levaram o contorno para outros itens?"; sn "Ao mexer o mouse, o contorno sumiu?"
    echo; echo "3. Abra a lista da seta e aperte Esc. Abra outra vez e clique numa área vazia."; pausa "Enter quando terminar… "; sn "Fechou nas duas vezes?"
    frase "Algo diferente? (Enter se não)" ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); anotar depois; mudou=$(comparar)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|serraos')
    D=$(journalctl --user -b --no-pager -o short 2>/dev/null | grep -E 'serraos-(controles|bandeja|indicador[a-z]*):|serraos/(controles|bandeja|indicador[a-z]*)|PainelControles|Moldura.qml|Dicas.qml|plasmoids/org.serraos.topo.clima|serraos-topo: (sem|a previs|o nascer|clima)|SerraOS clima' | grep -v COMMAND | tail -n 40)
    { echo "SerraOS · Piloto 07 · rodada 2 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Versão nova no Plasma em uso: $(no_uso && echo sim || echo NÃO)"
      echo; echo "== Testes"; cat "$R/testes.txt"; echo "(fim)"
      echo; echo "== Configuração da tela: $(diff -q "$R/antes/tela.txt" "$R/depois/tela.txt" >/dev/null && echo igual || { echo mudou; diff "$R/antes/tela.txt" "$R/depois/tela.txt" | grep '^[<>]' | head -n 10; })"
      prev='hiddenItems=.*org.kde.plasma.weather|previsaoForaDaBarra=true'
      echo; echo "== Mudanças previstas: a previsão sai da barra"; echo "$mudou" | grep -E "$prev"; echo "(fim)"
      echo; echo "== Outras mudanças nas configurações (nada abaixo = igual)"; echo "$mudou" | grep -vE "$prev"; echo "(fim)"
      echo; echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário nesta sessão (nada abaixo = nenhum)"; echo "$D"; echo "(fim)"; } > "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    for t in tempo cidade teclado; do grep -q "^== $t " "$R/testes.txt" || echo "Falta a cena: $t. Se não for fazer agora, tudo bem, fica pendente."; done
    echo "Me envie o arquivo:  $R/estado.txt  e o print do painel do Tempo" ;;
*) sed -n '3,7s/^# *//p' "$0"; exit 1 ;;
esac
