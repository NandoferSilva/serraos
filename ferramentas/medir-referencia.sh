#!/usr/bin/env bash
# Mede o sistema atual e grava o resultado em ~/medicao-<sistema>-<data>.txt
# Usado para comparar o SerraOS com a CachyOS no mesmo PC.
# Rode com o PC parado (sem jogos ou navegador abertos), 5 minutos depois de ligar.

set -uo pipefail
sistema=$(. /etc/os-release; echo "${ID:-desconhecido}")
saida="$HOME/medicao-$sistema-$(date +%Y%m%d-%H%M).txt"
exec > >(tee "$saida") 2>&1

echo "== Sistema"
. /etc/os-release; echo "$PRETTY_NAME"
uname -r
echo
echo "== Tempo de inicialização"
systemd-analyze 2>/dev/null || echo "indisponível"
echo
echo "== Memória em repouso"
free -m
echo
echo "== Agendador e energia"
cat /sys/kernel/sched_ext/root/ops 2>/dev/null || echo "sched_ext: nenhum ativo"
cat /sys/devices/system/cpu/amd_pstate/status 2>/dev/null
cat /sys/devices/system/cpu/cpu0/cpufreq/energy_performance_preference 2>/dev/null
echo
echo "== CPU: 7-Zip (compressão e descompressão, 3 rodadas)"
if ! command -v 7z >/dev/null; then
  sudo pacman -S --needed --noconfirm 7zip >/dev/null 2>&1 || sudo pacman -S --needed --noconfirm p7zip >/dev/null 2>&1
fi
for _ in 1 2 3; do
  7z b 2>/dev/null | grep -E '^(Avr|Tot):'
done
echo
echo "== Disco: leitura sequencial do SSD (3 rodadas)"
disco=$(findmnt -no SOURCE / | sed 's/\[.*//')
raiz=$(lsblk -no PKNAME "$(readlink -f "$disco")" 2>/dev/null | tail -n1)
for _ in 1 2 3; do
  sudo hdparm -t "/dev/${raiz:-nvme0n1}" 2>/dev/null | grep -i 'reads' || echo "hdparm indisponível"
done
echo
echo "Resultado salvo em: $saida"
