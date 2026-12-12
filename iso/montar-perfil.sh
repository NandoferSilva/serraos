#!/usr/bin/env bash
# Monta o perfil do archiso do SerraOS a partir do perfil "releng" oficial do Arch.
set -euo pipefail
RAIZ=$(cd "$(dirname "$0")/.." && pwd)
PERFIL=${1:-/tmp/perfil-serraos}

rm -rf "$PERFIL"
cp -a /usr/share/archiso/configs/releng "$PERFIL"

# Identidade
sed -i \
  -e 's|^iso_name=.*|iso_name="serraos"|' \
  -e 's|^iso_label=.*|iso_label="SERRAOS_$(date +%Y%m)"|' \
  -e 's|^iso_publisher=.*|iso_publisher="SerraOS <https://github.com/NandoferSilva/serraos>"|' \
  -e 's|^iso_application=.*|iso_application="Instalador do SerraOS"|' \
  "$PERFIL/profiledef.sh"
sed -i '/^file_permissions=(/a\  ["/usr/local/bin/serraos-instalar"]="0:0:755"\n  ["/usr/local/bin/serraos-instalar-auto"]="0:0:755"' \
  "$PERFIL/profiledef.sh"

# Pacotes extras
grep -Ev '^\s*(#|$)' "$RAIZ/iso/pacotes.txt" >> "$PERFIL/packages.x86_64"

# Repositório da fábrica durante a montagem da ISO
cat >> "$PERFIL/pacman.conf" <<'CONF'

[serraos]
SigLevel = Required DatabaseRequired
Server = https://github.com/NandoferSilva/serraos/releases/download/repo
CONF

# Arquivos do sistema live
cp -a "$RAIZ/iso/airootfs/." "$PERFIL/airootfs/"
install -Dm644 "$RAIZ/pacotes/serraos-base/pacman.conf" "$PERFIL/airootfs/etc/serraos/pacman.conf"
# shellcheck disable=SC2016
printf '%s\n' 'Server = https://geo.mirror.pkgbuild.com/$repo/os/$arch' > "$PERFIL/airootfs/etc/serraos/serraos-canal"
mkdir -p "$PERFIL/airootfs/etc/systemd/system/multi-user.target.wants"
ln -sf /etc/systemd/system/serraos-instalar-auto.service \
  "$PERFIL/airootfs/etc/systemd/system/multi-user.target.wants/serraos-instalar-auto.service"

cat > "$PERFIL/airootfs/etc/motd" <<'MOTD'

  Bem-vindo ao instalador do SerraOS.
  Para instalar, digite:  serraos-instalar

MOTD
echo "Perfil montado em $PERFIL"
