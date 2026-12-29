#!/bin/bash
# SerraOS — ajudante da prova dos indicadores de volume, brilho e microfone (Piloto 02, rodada 2) no PC do Fernando. No Konsole, sem sudo na frente:
#   prova.sh ligar        confere e anota como o PC está, instala a prova e liga
#   prova.sh brilho       desce e sobe o brilho pelo próprio Plasma e devolve o valor
#   prova.sh microfone    silencia e reativa, mostra o estado real a cada mensagem e devolve o que havia
#   prova.sh sumiu        só se o indicador não aparecer: anota o motivo provável, sem mudar nada
#   prova.sh estado       mostra se a prova está ligada
#   prova.sh desligar     volta ao indicador do Plasma, tira o pacote, confere e junta o arquivo para enviar
# Não reinicia nada, não encerra a sessão e não muda teclas, serviços nem preferências.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
[ -d "${HOME:-}" ] || { echo "Pasta do usuário não encontrada."; exit 1; }
R="$HOME/SerraOS-prova-indicadores"; aqui="$(cd "$(dirname "$0")" && pwd)"; cfg="$HOME/.config"; prova=serraos-prova-indicadores; pg=serraos-pure-glass; base=0.7.8-1
painel="$cfg/plasma-org.kde.plasma.desktop-appletsrc"
arquivos="plasma-org.kde.plasma.desktop-appletsrc plasmashellrc serraos-topo-livrerc serraos-pure-glassrc plasmarc plasmaparc powerdevilrc kdedefaults/plasmarc kdeglobals kwinrc kglobalshortcutsrc plasmanotifyrc"
versao() { pacman -Q "$1" 2>/dev/null | cut -d' ' -f2; }
ler() { kreadconfig6 --file "$1" --group "$2" --key "$3" --default "$4"; }
sem_nomes() { sed -i "s#/home/$USER#~#g; s/\b$USER\b/usuario/g; s/\b$(uname -n)\b/pc/g; s/lugar=.*/lugar=(cidade, omitida)/" "$1"; }
sim_nao() { case "$1" in *yes) echo mudo ;; *no) echo ativo ;; *) echo "?" ;; esac; }
nivel() { LC_ALL=C pactl get-$1-volume "@DEFAULT_${1^^}@" 2>/dev/null | grep -o '[0-9]*%' | head -n 1; }
mudo() { sim_nao "$(LC_ALL=C pactl get-$1-mute "@DEFAULT_${1^^}@" 2>/dev/null)"; }
aparelho() { LC_ALL=C pactl get-default-$1 2>/dev/null; }
tela() { busctl --user get-property org.kde.ScreenBrightness "$1" org.kde.ScreenBrightness.Display "$2" 2>/dev/null | cut -d' ' -f2- | tr -d '"'; }
brilhos() { local t; for t in $(busctl --user --list tree org.kde.ScreenBrightness 2>/dev/null | grep -E '/display[0-9]+$'); do echo "$(tela "$t" Label) $(tela "$t" Brightness) de $(tela "$t" MaxBrightness)"; done; }
niveis() { local n; n=$(nivel source); echo "volume: $(nivel sink), $(mudo sink)"; echo "microfone: ${n:-sem microfone}, $(mudo source)"; echo "brilho: $(brilhos | tr '\n' ';' | sed 's/;$//')"; }
visivel() { echo "indicador do Plasma $(ler plasmarc OSD Enabled true) · volume $(ler plasmaparc General VolumeOsd true) · mudo $(ler plasmaparc General MuteOsd true) · microfone $(ler plasmaparc General MicrophoneSensitivityOsd true) · acima de 100% $(ler plasmaparc General RaiseMaximumVolume false)"; }
servico_de_som() { busctl --user get-property org.kde.kded6 /modules/audioshortcutsservice org.kde.plasma.audioshortcuts contextConnected 2>/dev/null | grep -q true && echo ligado || echo "NÃO ligado"; }
atalho() { busctl --user call org.kde.kglobalaccel "/component/$1" org.kde.kglobalaccel.Component invokeShortcut s "$2" >/dev/null 2>&1; }
soma() { pacman -Qlq $pg | while read -r f; do [ -f "$f" ] && [ ! -L "$f" ] && sha256sum "$f"; done | sha256sum | cut -c1-16; }
pausa() { read -r -p "$1" _ || true; }
ligada() { pacman -Q $prova >/dev/null 2>&1 && $prova estado 2>/dev/null | grep -q "prova: ligada"; }
precisa() { ligada || { echo "A prova não está ligada. Rode antes:  bash $aqui/prova.sh ligar"; exit 1; }; }

anotar() {          # anotar antes|depois: cada arquivo é escrito por cima, nada é apagado
    local f D="$R/$1"; mkdir -p "$D/config/kdedefaults"
    for f in $arquivos; do if [ -f "$cfg/$f" ]; then cp -p "$cfg/$f" "$D/config/$f"; else : > "$D/config/$f"; fi; done
    systemctl --user list-unit-files --state=enabled --no-legend --no-pager | sort > "$D/config/servicos"; niveis > "$D/niveis"
    {
        echo "== $1 · $(date '+%d/%m/%Y %H:%M')"
        pacman -Q $pg serraos-visual plasma-workspace plasma-pa powerdevil kwin qt6-base linux-serraos 2>/dev/null
        pacman -Q $prova 2>/dev/null || echo "Prova: não instalada"
        echo "Arquivos do Pure Glass: $(soma) · $(LC_ALL=C pacman -Qkk $pg 2>&1 | tail -n 1)"
        serraos-pure-glass estado 2>/dev/null | grep -iE 'bandeja|dock|miniatura'
        echo "Tela: $(timeout 10 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE '[0-9]+x[0-9]+@[0-9.]+\*|Scale: *[0-9.]+' | tr '\n' ' ')"
        echo "Tema: $(ler kdeglobals KDE LookAndFeelPackage '?') · troca automática: $(ler kdeglobals KDE AutomaticLookAndFeel false)"
        echo "Vidro: $(ler serraos-pure-glassrc Materiais Transparencia 'medium (padrão)') · desfoque do KWin: $(busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s blur 2>/dev/null)"
        echo "Visibilidade: $(visivel)"
        echo "Serviço de som do KDE: $(servico_de_som)"
        echo "Saída: $(aparelho sink)"; echo "Entrada: $(aparelho source)"; cat "$D/niveis"
        echo "Teclas de brilho: $(grep -E '^(Increase|Decrease) Screen Brightness=' "$cfg/kglobalshortcutsrc" 2>/dev/null | cut -d, -f1 | tr '\n' ' ')"
    } > "$D/estado.txt" 2>&1
}
limpo() {           # limpo antes|depois ARQUIVO: sem o que o Plasma regrava sozinho e sem o liga e desliga do som
    grep -v -E '^(ItemGeometries|lastScreen|popup|DialogHeight|DialogWidth|SortedItems|_k_friendly_name|GlobalMute)|^$' "$R/$1/config/$2" 2>/dev/null | case $2 in
        kglobalshortcutsrc) grep , ;;
        kdeglobals) grep -vE '^(Background|Decoration|Foreground|AccentColor|activeB|activeF|inactiveB|inactiveF)' ;;
        *) cat ;;
    esac
}
comparar() { local f; for f in $arquivos servicos; do diff <(limpo antes "$f") <(limpo depois "$f") | grep '^[<>]' | sed "s#^#$f: #"; done; }
vigia() {           # as mensagens que o Plasma manda ao indicador e, 0,4 s depois, o estado real do aparelho. Só escuta
    python3 -I -u - "$1" <<'P'
import json, os, subprocess, sys, threading, time
alvo = sys.argv[1]; amb = dict(os.environ, LC_ALL="C")
def le(*c):
    try: return subprocess.run(c, capture_output=True, text=True, timeout=3, env=amb).stdout
    except Exception: return ""
def real():
    m = le("pactl", "get-source-mute", "@DEFAULT_SOURCE@"); v = le("pactl", "get-source-volume", "@DEFAULT_SOURCE@")
    return ("mudo" if "yes" in m else "ativo" if "no" in m else "?") + ", " + next((p for p in v.split() if p.endswith("%")), "?")
def depois(t, txt): time.sleep(0.4); print(f"  {t}  {txt}" + (f"   → de verdade: {real()}" if alvo == "microfone" else ""), flush=True)
p = subprocess.Popen(["busctl", "--user", "--json=short", "--match", "type='signal',interface='org.kde.osdService'", "monitor"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
for l in p.stdout:
    try: m = json.loads(l); d = m["payload"]["data"]
    except Exception: continue
    g = time.time(); t = time.strftime("%H:%M:%S", time.localtime(g)) + f".{int(g * 1000) % 1000:03d}"
    if m.get("member") == "osdProgress": txt = f"{d[0]} {d[1]}% de {d[2]}" + (f" · {d[3]}" if d[3] else "")
    elif m.get("member") == "osdText": txt = f"{d[0]} “{d[1]}”"
    else: continue
    threading.Thread(target=depois, args=(t, txt), daemon=True).start()
P
}
V=""
vigiar() { vigia "$1" > >(tee -a "$R/$1.txt") & V=$!; trap parar EXIT; sleep 1; }
parar() { if [ -n "$V" ]; then pkill -u "$(id -u)" -f 'busctl --user --json=short --match type=.signal.,interface=.org.kde.osdService' 2>/dev/null; wait "$V" 2>/dev/null; V=""; fi; trap - EXIT; }

case "${1:-}" in
ligar)
    ligada && { echo "A prova já está ligada. Para sair dela:  bash $R/prova.sh desligar"; exit 0; }
    v=$(versao $pg); [ "$v" = "$base" ] || { echo "O Pure Glass instalado é o $v, e não o $base. Nada foi alterado. Me avise antes de seguir."; exit 1; }
    p=$(versao plasma-workspace); a=$(versao plasma-pa); q=$(versao qt6-base)
    case "$p/$a/$q" in 6.8.4-*/6.8.4-*/6.12.*) ;; *) echo "Este PC tem Plasma $p, plasma-pa $a e Qt $q; a prova foi ensaiada no Plasma 6.8.4 com o Qt 6.12."; echo "Nada foi alterado. Me mande esta mensagem antes de seguir."; exit 1 ;; esac
    [ "${XDG_SESSION_TYPE:-}" = wayland ] || { echo "Abra este comando no Konsole da sua sessão normal (Wayland). Nada foi alterado."; exit 1; }
    k=$(ls "$aqui"/$prova-*.pkg.tar.zst 2>/dev/null | head -n 1); [ -n "$k" ] || { echo "Falta o pacote ao lado deste arquivo. Extraia o zip inteiro e tente de novo. Nada foi alterado."; exit 1; }
    (cd "$aqui" && sha256sum --quiet -c pacote.sha256) || { echo "O pacote não confere com o que foi ensaiado. Nada foi alterado. Baixe o zip de novo."; exit 1; }
    mkdir -p "$R"; [ "$aqui" = "$R" ] || cp "$aqui/prova.sh" "$aqui/pacote.sha256" "$k" "$R/"
    if ! pacman -Q $prova >/dev/null 2>&1; then : > "$R/volta.txt"; : > "$R/brilho.txt"; : > "$R/microfone.txt"; : > "$R/sumiu.txt"; anotar antes; date '+%Y-%m-%d %H:%M:%S' > "$R/desde"; fi
    [ -f "$R/antes/niveis" ] || anotar antes
    echo "Como o PC está agora:"; sed 's/^/  · /' "$R/antes/niveis"; echo "  · $(visivel)"
    echo; echo "Primeiro, o indicador de sempre: aperte uma tecla de volume e veja se ele aparece no centro, embaixo."
    pausa "Depois aperte Enter para instalar a prova (ou Ctrl+C para desistir)… "
    if ! pacman -Q $prova >/dev/null 2>&1; then
        echo ">>> Se for pedida, digite a sua senha: é para instalar o pacote da prova."
        sudo pacman -U --noconfirm "$R/$(basename "$k")" || { echo "A instalação não foi até o fim e nada foi ligado. Me mande o que apareceu."; exit 1; }
    fi
    $prova ativar || { echo "A prova não ligou. O indicador do Plasma continua. Tirando o pacote…"; sudo pacman -R --noconfirm $prova; exit 1; }
    echo; $prova estado | tail -n 1; echo "Aperte uma tecla de volume: agora deve aparecer o desenho novo." ;;
estado) pacman -Q $pg; if pacman -Q $prova >/dev/null 2>&1; then $prova estado | tail -n 1; else echo "A prova não está neste PC."; fi ;;
brilho)
    precisa; b0=$(brilhos); echo "Brilho agora: ${b0:-nenhum monitor com brilho ajustável}"; [ -n "$b0" ] || exit 0
    echo "Vou pedir ao Plasma: desce dois pontos, sobe dois. É a mesma ação da tecla de brilho. Olhe o monitor e o indicador."
    pausa "Aperte Enter para começar… "; echo "== $(date '+%H:%M:%S') · começo: $b0" >> "$R/brilho.txt"; vigiar brilho
    for x in Decrease Decrease Increase Increase; do atalho org_kde_powerdevil "$x Screen Brightness"; sleep 3; echo "  brilho: $(brilhos)" | tee -a "$R/brilho.txt"; done
    parar; b1=$(brilhos); echo "Fim: $b1" | tee -a "$R/brilho.txt"; if [ "$b0" = "$b1" ]; then echo "Voltou ao valor do começo."; else echo "Ficou diferente do começo ($b0). Ajuste pela Central, se quiser."; fi ;;
microfone)
    precisa; s=$(aparelho source); case "$s" in ""|@DEFAULT_SOURCE@|*.monitor) echo "Não achei um microfone em uso. Nada foi feito."; exit 0 ;; esac
    n0=$(nivel source); m0=$(mudo source); echo "Microfone: $s"; echo "Agora: $m0, $n0. No fim ele volta a isso."; echo "Faça fora de chamadas ou gravações."
    [ "$m0" = mudo ] && { echo "Ele está mudo no começo: ative-o primeiro pela bandeja e rode de novo."; exit 0; }
    devolver() { trap - EXIT; parar; [ "$(mudo source)" = "$m0" ] || { atalho kmix mic_mute; sleep 0.6; }; [ "$(mudo source)" = "$m0" ] || pactl set-source-mute "$s" 0; pactl set-source-volume "$s" "$n0"; sleep 0.4; echo "Microfone de volta: $(mudo source), $(nivel source)" | tee -a "$R/microfone.txt"; }
    pausa "Aperte Enter para começar… "; echo "== $(date '+%H:%M:%S') · começo: $m0, $n0" >> "$R/microfone.txt"; vigiar microfone; trap devolver EXIT
    passo() { echo; echo "$1" | tee -a "$R/microfone.txt"; sleep 1; }
    passo "Parte 1 · com calma: silencia, espera, reativa."; atalho kmix mic_mute; sleep 3; atalho kmix mic_mute; sleep 3
    for i in 1 2 3; do passo "Parte 2 ($i de 3) · abaixa o nível, silencia e reativa em seguida. Leia a última frase."
        atalho kmix decrease_microphone_volume; sleep 0.15; atalho kmix mic_mute; sleep 0.25; atalho kmix mic_mute; sleep 4; done
    passo "Parte 3 · agora você: Meta + tecla Mudo, para silenciar e reativar, e compare com o que diz \"de verdade\"."
    pausa "Quando terminar, aperte Enter… "; devolver; echo "Pronto. Me conte as frases que apareceram na parte 2." ;;
sumiu)
    mkdir -p "$R"; { echo "== $(date '+%d/%m/%Y %H:%M:%S') · sessão desde $(systemctl --user show -p ActiveEnterTimestamp --value plasma-plasmashell.service)"
        echo "Prova: $(ligada && echo ligada || echo desligada)"; echo "Visibilidade: $(visivel)"; echo "Serviço de som do KDE: $(servico_de_som)"; echo "Saída: $(aparelho sink)"; niveis
        echo "Diário:"; journalctl --user -b --no-pager -o short-precise 2>/dev/null | grep -iE 'serraos-indicadores|audioshortcuts|osdService|plasma-pa|pulseaudio' | tail -n 25; echo "(fim)"; } | tee -a "$R/sumiu.txt"
    echo; echo "Agora vou mandar uma mensagem de volume direto ao Plasma, sem mexer no som. Olhe o centro da tela."; pausa "Aperte Enter… "
    busctl --user call org.kde.plasmashell /org/kde/osdService org.kde.osdService volumeChanged i "$(nivel sink | tr -d %)" >/dev/null 2>&1; sleep 2
    read -r -p "Apareceu? (s/n) " r || r="?"; echo "Mensagem direta apareceu: $r" >> "$R/sumiu.txt"; sem_nomes "$R/sumiu.txt"; echo "Me envie o arquivo:  $R/sumiu.txt" ;;
desligar)
    [ -f "$R/antes/estado.txt" ] || { echo "Não achei o registro do começo (o \"ligar\" não foi feito neste PC)."; exit 1; }
    desde=$(cat "$R/desde" 2>/dev/null || date '+%Y-%m-%d 00:00:00')
    avisos=$(journalctl --user --since "$desde" --no-pager -o cat 2>/dev/null | grep -E 'serraos-indicadores:|org.serraos.indicadores|prova.indicadores|segfault|core dumped' | grep -v 'Started \|COMMAND' | sort | uniq -c | sort -rn | head -12)
    quedas=$(coredumpctl list --since "$desde" --no-legend --no-pager 2>/dev/null | grep -cE 'plasmashell|kwin|kded6'); quedas=${quedas:-0}
    if pacman -Q $prova >/dev/null 2>&1; then
        $prova voltar | tee "$R/volta.txt"; sleep 2
        echo; echo "Aperte uma tecla de volume: deve aparecer o indicador antigo, do Plasma."; read -r -p "Apareceu? (s/n) " r || r="?"; echo "Indicador nativo conferido por Fernando: $r" >> "$R/volta.txt"
        echo ">>> Falta tirar o pacote: digite a sua senha, se for pedida, e espere o \"Pronto\"."
        sudo pacman -R --noconfirm $prova || { echo "O pacote ainda não saiu. Rode este comando de novo; se repetir, me mande o que apareceu."; exit 1; }
    fi
    sleep 3; anotar depois; sobra=""
    for x in /usr/bin/$prova /usr/lib/qt6/qml/org/serraos/indicadores /usr/share/plasma/plasmoids/org.serraos.prova.indicadores; do [ -e "$x" ] && sobra="$sobra $x"; done
    grep -q "org.serraos.prova.indicadores" "$painel" && sobra="$sobra (item no topo)"
    mudou=$(comparar)
    { echo "SerraOS · Piloto 02 · rodada 2 no PC"; (cd "$R" && sha256sum $prova-*.pkg.tar.zst); echo; cat "$R/antes/estado.txt"; echo; cat "$R/depois/estado.txt"
      echo; echo "== O que a volta disse"; cat "$R/volta.txt" 2>/dev/null
      echo; echo "== O que mudou nas configurações (nada abaixo = igual)"; echo "$mudou"; echo "(fim)"
      echo; echo "== Pure Glass: $([ "$(grep '^Arquivos' "$R/antes/estado.txt")" = "$(grep '^Arquivos' "$R/depois/estado.txt")" ] && echo 'igual, arquivo por arquivo' || echo DIFERENTE)"
      echo "== Sobras da prova: ${sobra:-nenhuma}"; echo "== Quedas do Plasma, do KWin ou do serviço de som durante a prova: $quedas"
      echo; echo "== Avisos da prova no diário (nada abaixo = nenhum)"; echo "$avisos"; echo "(fim)"
      for f in brilho microfone sumiu; do [ -s "$R/$f.txt" ] && { echo; echo "== Registro: $f"; cat "$R/$f.txt"; }; done; } > "$R/estado.txt"
    sem_nomes "$R/estado.txt"
    echo; if [ -z "$sobra" ] && ! pacman -Q $prova >/dev/null 2>&1 && grep -q "Pure Glass: igual" "$R/estado.txt"; then echo "Pronto. A prova saiu e o PC está na $base, como antes."; else echo "Atenção: sobrou alguma coisa da prova. Me mande o arquivo abaixo."; fi
    if cmp -s "$R/antes/niveis" "$R/depois/niveis"; then echo "Volume, microfone e brilho iguais aos do começo."; else echo "Diferente do começo:"; diff "$R/antes/niveis" "$R/depois/niveis" | sed -n 's/^< /  era:   /p; s/^> /  agora: /p'; fi
    [ -z "$mudou" ] || echo "Alguma configuração ficou diferente do começo; está anotado no arquivo."
    echo "Me envie o arquivo:  $R/estado.txt" ;;
*) sed -n '3,8s/^# *//p' "$0"; exit 1 ;;
esac
