#!/usr/bin/env bash
# Roda a VM de teste: UEFI com Secure Boot (OVMF secboot) e TPM 2.0 (swtpm).
#   tests/vm-qemu.sh SERIAL.log MINUTOS [argumentos extras do qemu]
# Usa vars.fd (NVRAM, persiste entre execuções), disco.qcow2 e tpm/ (estado do TPM).
# Com DIGITAR_FRASE definido, digita a frase-senha na serial quando o disco pedir.
set -uo pipefail
serial=$1 minutos=$2; shift 2
mkdir -p tpm
swtpm socket --tpm2 --tpmstate dir="$PWD/tpm" \
  --ctrl type=unixio,path="$PWD/tpm/sock" --log file="$PWD/tpm/swtpm.log" &
swtpm_pid=$!
for _ in {1..50}; do [[ -S tpm/sock ]] && break; sleep 0.1; done
rm -f serial.sock "$serial"
digitador=""
if [[ -n ${DIGITAR_FRASE:-} ]]; then
  python3 "$(dirname "$0")/digitar-frase.py" "$PWD/serial.sock" "$DIGITAR_FRASE" &
  digitador=$!
fi
timeout "${minutos}m" qemu-system-x86_64 -enable-kvm -machine q35,smm=on -cpu host -smp 4 -m 6144 \
  -global driver=cfi.pflash01,property=secure,value=on \
  -global ICH9-LPC.disable_s3=1 \
  -drive if=pflash,format=raw,unit=0,readonly=on,file="$OVMF_CODE" \
  -drive if=pflash,format=raw,unit=1,file=vars.fd \
  -chardev socket,id=chrtpm,path="$PWD/tpm/sock" \
  -tpmdev emulator,id=tpm0,chardev=chrtpm -device tpm-tis,tpmdev=tpm0 \
  -drive file=disco.qcow2,if=virtio,format=qcow2 \
  -nic "user,model=virtio-net-pci${REDE:-}" \
  -chardev "socket,id=s0,path=$PWD/serial.sock,server=on,wait=off,logfile=$serial" \
  -serial chardev:s0 -display none -no-reboot "$@"
echo "qemu terminou com código $?"
kill "$swtpm_pid" 2>/dev/null; wait "$swtpm_pid" 2>/dev/null
[[ -n $digitador ]] && { kill "$digitador" 2>/dev/null; wait "$digitador" 2>/dev/null; }
tail -n 80 "$serial"
exit 0
