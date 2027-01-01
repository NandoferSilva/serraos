#!/bin/bash
# SerraOS — os dois pontos que faltaram na conferência da 0.7.16-1: a edição de um texto copiado e a tecla de volume. No Konsole, sem sudo.
# Do histórico, só lê itens que contêm "ilhete de teste", o texto inventado. Nada do que você copiou é mostrado ou anotado.
set -u
[ "$(id -u)" = 0 ] && { echo "Rode sem sudo na frente."; exit 1; }
R="$HOME/SerraOS-0.7.16"; mkdir -p "$R"; A="$R/falta.txt"; curto="Bilhete de teste do SerraOS"
nota() { echo "$*" | tee -a "$A"; }
pausa() { read -r -p "$1" _ || true; }
sn() { local r; read -r -p "$1 (s/n) " r || r="?"; echo "$1 $r" >> "$A"; }
kl() { busctl --user --json=short call org.kde.klipper /klipper org.kde.klipper.klipper "$@" 2>/dev/null; }
testes() { kl getClipboardHistoryMenu | python3 -I -c 'import json,sys; l=[x for x in json.load(sys.stdin)["data"][0] if "ilhete de teste" in x and len(x) < 90]; print(" | ".join("[" + x.replace("\n", "↵") + "]" for x in l) or "nenhum")'; }
volume() { LC_ALL=C pactl get-sink-volume @DEFAULT_SINK@ | grep -oE '[0-9]+%' | head -n 1; }
echo "== falta · $(date '+%d/%m/%Y %H:%M:%S') · Pure Glass $(pacman -Q serraos-pure-glass | cut -d' ' -f2)" > "$A"
echo; echo "1. Vou copiar o texto \"$curto\"."; pausa "Enter para copiar… "
kl setClipboardContents s "$curto" >/dev/null; sleep 0.5; nota "Copiado: $(testes)"
echo "   Abra a Área de transferência, passe o mouse nesse item e clique no lápis."
echo "   Vá ao fim do texto, escreva mais uma palavra qualquer e clique em Salvar."; pausa "Enter aqui depois de salvar… "; x=$(testes); nota "Depois de Salvar: $x"
echo "   Edite de novo o mesmo item, escreva outra palavra e clique em Cancelar."; pausa "Enter aqui depois de cancelar… "; y=$(testes); nota "Depois de Cancelar: $y"; [ "$x" = "$y" ] && nota "O Cancelar não mudou nada: sim" || nota "O Cancelar não mudou nada: NÃO"
echo "   Apague esse item do teste na lixeira dele."; pausa "Enter quando apagar… "; nota "Itens do teste que sobraram: $(testes)"
echo; echo "2. Feche os painéis. Agora a tecla de volume."; pausa "Enter com tudo fechado… "; nota "Volume antes: $(volume)"
echo "   Aperte UMA vez a tecla de baixar o volume e espere o indicador sumir."; pausa "Enter quando sumir… "; nota "Depois de baixar: $(volume)"; sn "O indicador apareceu no meio da tela?"
echo "   Aperte UMA vez a tecla de aumentar."; pausa "Enter quando sumir… "; nota "Depois de aumentar: $(volume)"; sn "O indicador apareceu de novo?"
echo; echo "Pronto. Copie as linhas abaixo e cole na conversa:"; echo; cat "$A"
