#!/bin/bash
# SerraOS — ajudante da conferência da 0.7.17-1 no PC do Fernando (Piloto 06, rodada 3). No Konsole, sem sudo na frente:
#   conferencia.sh antes       antes de atualizar: anota versão, preferências, tela, energia e som
#   conferencia.sh telas       cena 1: Configurações da tela
#   conferencia.sh discos      cena 2: Discos e dispositivos, com um pendrive de teste se houver
#   conferencia.sh energia     cena 3: Gerenciamento de energia
#   conferencia.sh fim         confere tudo e junta o arquivo para enviar
# Só lê: não instala, não muda a tela, não monta nem formata nada. O nome e o conteúdo do pendrive não são anotados.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-0.7.17"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; pg=serraos-pure-glass; nova=0.7.17-1; velha=0.7.16-1; hash=7b40093fd8d2a7766b190319727477e6b87ccf29a763f75bb3b8202688861204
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
no_uso() { local p; p=$(pgrep -u "$(id -u)" -xo plasmashell) && [ $(($(date +%s) - $(ps -o etimes= -p "$p"))) -gt "$(stat -c %Y "/var/lib/pacman/local/$pg-$(versao $pg)/desc")" ]; }
precisa() {
    [ -f "$R/antes/estado.txt" ] || { echo "Falta o \"antes\". Me avise."; exit 1; }
    [ "$(versao $pg)" = "$nova" ] || { echo "O Pure Glass instalado é o $(versao $pg), e não o $nova. Atualize antes:  sudo pacman -Syu"; exit 1; }
    no_uso || { echo "A versão nova ainda não entrou. Encerre a sessão, entre de novo e repita. Se já fez isso, me avise."; exit 1; }
}
anotar() {
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q $pg serraos-visual plasma-workspace kwin qt6-base dolphin mangohud linux-serraos mesa 2>/dev/null
        LC_ALL=C pacman -Qkk $pg 2>&1 | tail -n 1
        echo "Pacotes de prova: $(pacman -Qq | grep -E 'serraos.*(prova|mare)' | tr '\n' ' ' | grep . || echo nenhum)"
        serraos-pure-glass estado 2>/dev/null | grep -iE 'progresso|dock|miniatura|na tela|controle|bandeja|linha|transfer|discos'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+|Vrr: *[a-zA-Z]+' | tr '\n' ' ')"
        echo "Tema: $(tema) · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)')"
        echo "Dock: $(ler_dock)"
        echo "Sino sempre à vista: $(grep -E '^shownItems=.*notifications' "$cfg/plasma-org.kde.plasma.desktop-appletsrc" >/dev/null && echo sim || echo não)"
        echo "Volume máximo aumentado: $(ler plasmaparc General RaiseMaximumVolume false)"
        echo "Perfil de energia: $(perfil) · oferecidos: $(perfis)"
        bloqueios
        python3 -I "$aqui/aparelhos.py"
        f="/var/cache/pacman/pkg/$pg-$nova-x86_64.pkg.tar.zst"; [ -f "$f" ] && { [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$hash" ] && echo "Arquivo baixado: é o mesmo que foi ensaiado" || echo "Arquivo baixado: DIFERENTE do ensaiado"; }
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
# partições de discos USB: quantas há e quantas estão montadas. Nomes não saem
usb() { lsblk -J -o NAME,TRAN,MOUNTPOINT,FSTYPE,SIZE,FSUSE% 2>/dev/null | python3 -I -c '
import json, sys
n = m = 0; e = []
def ve(x, t):
    global n, m
    t = x.get("tran") or t
    if t == "usb" and x.get("fstype"):
        n += 1; e.append((x.get("fstype") or "") + " " + (x.get("size") or "") + (" · usado " + x["fsuse%"] if x.get("fsuse%") else "")); m += bool(x.get("mountpoint"))
    for c in x.get("children", []): ve(c, t)
for x in json.load(sys.stdin)["blockdevices"]: ve(x, "")
print({"n": n, "m": m, "e": ", ".join(e) or "nenhuma"}[sys.argv[1]])' "$1"; }
# quem está tocando, com o volume de cada um. O que está tocando (o título) não sai
apps() { python3 -I - <<'P'
import json, subprocess
try: l = json.loads(subprocess.run(["pactl", "-f", "json", "list", "sink-inputs"], capture_output=True, text=True).stdout or "[]")
except ValueError: l = []
s = {}
for x in l:
    v = "/".join(sorted({c["value_percent"] for c in x["volume"].values()})); s[f"{x['properties'].get('application.name', '?')} {v}{' mudo' if x['mute'] else ''}{' pausado' if x.get('corked') else ''}"] = 1
print("Aplicativos: " + (" · ".join(s) or "nenhum tocando"))
P
}
em_uso() { python3 -I "$aqui/aparelhos.py" | grep '^Saída.*em uso' | sed 's/ · em uso//' || echo "Saída: não achei"; }
sem_linha() { nota "Estado ($(date '+%H:%M:%S')): $(apps) · $(em_uso)"; echo "   Feche o painel e abra de novo em Aplicativos."; pausa "Enter quando reabrir… "; sn "Depois de reabrir, a linha apareceu?"; }

case "${1:-}" in
antes)
    v=$(versao $pg); case "$v" in "$velha") ;; "$nova") echo "Você já tinha atualizado: anoto como está agora." ;; *) echo "O Pure Glass instalado é o ${v:-?}, e não o $velha. Nada foi feito. Me avise antes de seguir."; exit 1 ;; esac
    for x in python3 pactl bluetoothctl busctl; do command -v $x >/dev/null || { echo "Falta o programa $x, usado nos testes. Me avise."; exit 1; }; done
    [ -f "$aqui/aparelhos.py" ] || { echo "Falta o aparelhos.py ao lado deste arquivo. Extraia o zip inteiro e tente de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/conferencia.sh" "$aqui/aparelhos.py" "$R/"
    anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; : > "$R/testes.txt"
    echo "Anotado:"; sed -n '/^Tema/,$p' "$R/antes/estado.txt" | sed 's/^/  · /'
    [ "$v" = "$nova" ] && exit 0
    echo; echo "Agora atualize:  sudo pacman -Syu"; echo "Depois salve o que estiver aberto, encerre a sessão e entre de novo." ;;
telas)
    precisa; nota "== telas · $(date '+%H:%M:%S') · tema $(tema)"; configuracao > "$R/tela-cena.txt"
    echo; echo "1. Clique na seta da bandeja, no topo, e entre em Configurações da tela."; pausa "Enter com o painel aberto… "
    if [ "$(quantas)" -gt 1 ]; then nota "Há mais de uma tela ligada."; echo "   Só olhe: não clique em \"Só externa\" nem em \"Só integrada\"."; sn "Os cinco comandos aparecem com desenho e legenda, sem corte?"
    else sn "Aparece o desenho do monitor com \"Uma tela conectada\"?"; sn "O desenho e os textos estão bons de ler, sem corte?"; fi
    c=$(bloqueios n)
    echo; echo "2. Ligue a chave \"Habilitar modo de apresentação\"."; pausa "Enter com ela ligada… "; espera "Modo de apresentação ligado, pedidos do painel" bloqueios $((c + 1)) n
    echo "   Agora desligue."; pausa "Enter com ela desligada… "; espera "Modo de apresentação desligado, pedidos do painel" bloqueios "$c" n; sn "A chave acompanhou os dois cliques?"
    configuracao | diff -q - "$R/tela-cena.txt" >/dev/null && nota "Configuração da tela: igual à do começo da cena" || nota "Configuração da tela: MUDOU nesta cena"
    frase "Algo diferente? (Enter se não)" ;;
discos)
    precisa; nota "== discos · $(date '+%H:%M:%S') · tema $(tema)"; n0=$(usb n); m0=$(usb m); nota "No começo: $n0 partições USB, $m0 montadas"
    r=""; read -r -p "Você tem à mão um pendrive de teste, sem nada pessoal? (s/n) " r || r="?"; echo "Tem pendrive de teste? (s/n) $r" >> "$R/testes.txt"
    case "$r" in s*|S*) ;; *)
        echo; echo "Sem problema. Clique na seta da bandeja e entre em Discos e dispositivos."; pausa "Enter com o painel aberto… "; sn "O painel aparece inteiro e bom de ler?"; frase "O que ele mostra: lista vazia, ou alguma unidade? (sem citar nomes)"; nota "Unidade removível: não testada"; exit 0 ;; esac
    echo; echo "1. Conecte o pendrive e espere uns 3 segundos. Depois clique na seta da bandeja e entre em Discos e dispositivos."; pausa "Enter com o painel aberto… "; espera "Partições USB" usb $((n0 + 1)) n; nota "Formato e tamanho: $(usb e)"
    sn "O nome do pendrive aparece inteiro?"; sn "O botão está fácil de achar, ao lado do nome ou embaixo dele?"
    echo; echo "2. Clique em \"Montar e abrir\"."; pausa "Enter quando a janela abrir… "; espera "Partições USB montadas" usb $((m0 + 1)) m; sn "O Dolphin abriu no pendrive certo?"
    echo "   Abra de novo o painel Discos e dispositivos."; pausa "Enter com o painel aberto… "; sn "Aparecem a barra e o espaço livre?"; nota "Espaço, pelo sistema: $(usb e)"
    echo; echo "3. Feche a janela do Dolphin. No painel, clique em \"Remover com segurança\". NÃO tire o pendrive ainda."; pausa "Enter quando o painel responder… "; espera "Partições USB montadas" usb "$m0" m
    if [ "$(usb m)" = "$m0" ]; then sn "O painel avisou que já pode remover?"; echo "   Agora pode tirar o pendrive."; else echo "   Ele ainda está montado: deixe conectado, feche o que estiver usando o pendrive e clique de novo em \"Remover com segurança\"."; pausa "Enter quando o painel responder… "; espera "Partições USB montadas, segunda vez" usb "$m0" m; frase "O que o painel disse?"; if [ "$(usb m)" = "$m0" ]; then echo "   Agora pode tirar o pendrive."; else echo "   Continua montado. Não tire o pendrive: me avise."; fi; fi
    pausa "Enter quando terminar… "; espera "Partições USB no fim" usb "$n0" n; frase "Algo diferente? (Enter se não)" ;;
energia)
    precisa; nota "== energia · $(date '+%H:%M:%S') · tema $(tema)"; p0=$(perfil); nota "No começo: perfil $p0 · oferecidos: $(perfis)"; nota "$(bloqueios)"
    echo; echo "1. Clique na seta da bandeja e entre em Gerenciamento de energia."; pausa "Enter com o painel aberto… "; sn "Os cartões e os textos estão bons de ler, sem corte?"
    if [ "$p0" = "não oferecido" ] || [ "$(perfis | wc -w)" -lt 2 ]; then sn "O painel explica que os perfis não estão disponíveis?"
    else
        sn "A barra de perfil aparece, com o nome do perfil em uso?"; r=""; echo; read -r -p "2. Algum jogo ou tarefa pesada rodando agora? (s/n) " r || r="?"; echo "Algum jogo ou tarefa pesada rodando? (s/n) $r" >> "$R/testes.txt"
        case "$r" in s*|S*) nota "Troca de perfil: não testada, para não atrapalhar" ;; *)
            echo "   Clique em outra posição da barra."; pausa "Enter depois de trocar… "; sleep 1; p1=$(perfil); nota "Depois de trocar: esperado diferente de $p0, observado $p1"; sn "O nome do perfil mudou no painel?"
            echo "   Agora volte a barra para a posição do começo ($p0)."; pausa "Enter depois de voltar… "; espera "Perfil de volta" perfil "$p0"; [ "$(perfil)" = "$p0" ] || { echo "   Ainda está em $(perfil). Ajuste a barra até voltar a $p0."; pausa "Enter quando voltar… "; espera "Perfil de volta, segunda vez" perfil "$p0"; } ;; esac
    fi
    nota "$(bloqueios)"
    echo; r=""; read -r -p "3. Tem música ou vídeo tocando agora? Se não tiver, responda n e pronto. (s/n) " r || r="?"
    case "$r" in s*|S*) nota "$(apps) · $(em_uso)"; echo "   Abra Volume → Aplicativos."; pausa "Enter com o painel aberto… "; r=""; read -r -p "A linha do som aparece na barra de quem está tocando? (s/n) " r || r="?"; echo "A linha do som aparece? (s/n) $r" >> "$R/testes.txt"; case "$r" in n*|N*) sem_linha ;; esac ;; *) nota "Volume: nada tocando" ;; esac
    frase "Algo diferente? (Enter se não)" ;;
fim)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do \"antes\"."; exit 1; }
    desde=$(cat "$R/desde"); anotar depois; mudou=$(comparar)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -E 'plasmashell|kwin|kded6|krunner|serraos')
    D=$(journalctl --user -b --no-pager -o short 2>/dev/null | grep -E 'serraos-(controles|bandeja|indicador[a-z]*):|serraos/(controles|bandeja|indicador[a-z]*)|PainelControles|Moldura.qml|Dicas.qml' | grep -v COMMAND | tail -n 40)
    { echo "SerraOS · Piloto 06 · rodada 3 no PC"; echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== PC ligado desde $(uptime -s) · Plasma desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
      echo; echo "== Pacotes trocados desde o \"antes\""; d=$(date -d "$desde" '+%Y-%m-%dT%H:%M:%S'); awk -v d="$d" '/\[ALPM\] (upgraded|installed|removed|downgraded)/ && substr($1,2,19) >= d {print substr($1,13,8), $3, $4, $5, $6, $7}' /var/log/pacman.log; echo "(fim)"
      echo; echo "== Versão nova no Plasma em uso: $(no_uso && echo sim || echo NÃO)"
      echo; echo "== Testes"; cat "$R/testes.txt"; echo "(fim)"
      echo; echo "== Configuração da tela: $(diff -q "$R/antes/tela.txt" "$R/depois/tela.txt" >/dev/null && echo igual || { echo mudou; diff "$R/antes/tela.txt" "$R/depois/tela.txt" | grep '^[<>]' | head -n 10; })"
      echo; echo "== Mudanças nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Quedas"; echo "${quedas:-nenhuma}"
      echo; echo "== Diário nesta sessão (nada abaixo = nenhum)"; echo "$D"; echo "(fim)"; } > "$R/estado.txt"; sem_nomes "$R/estado.txt"
    v=$(versao $pg); if [ "$v" = "$nova" ]; then echo "Pure Glass $nova instalado."; else echo "Atenção: o Pure Glass é o ${v:-?}."; fi
    for t in telas discos energia; do grep -q "^== $t " "$R/testes.txt" || echo "Falta a cena: $t. Se não for fazer agora, tudo bem, fica pendente."; done
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,7s/^# *//p' "$0"; exit 1 ;;
esac
