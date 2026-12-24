#!/bin/bash
# 0.7 r1 · só lê: o que o sistema oferece para a Central de Controle. Não muda nada.
u() { busctl --user get-property "$1" "$2" "$3" "$4" 2>&1 | cut -c1-120; }
echo "== monitor"; timeout 8 kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -iE '^output|bright|ddc|dimm|hdr|scale'
grep -oE '"(detectedDdcCi|allowDdcCi|allowSdrSoftwareBrightness)": *[a-z]+' ~/.config/kwinoutputconfig.json | sort | uniq -c
S=org.kde.ScreenBrightness
for d in $(busctl --user get-property $S /org/kde/ScreenBrightness $S DisplaysDBusNames | grep -o '"[^"]*"' | tr -d '"'); do
  echo "$d · $(u $S /org/kde/ScreenBrightness/$d $S.Display Label) · $(u $S /org/kde/ScreenBrightness/$d $S.Display Brightness) de $(u $S /org/kde/ScreenBrightness/$d $S.Display MaxBrightness)"; done
echo "== luz noturna"; for p in available enabled running inhibited currentTemperature; do echo "$p $(u org.kde.KWin.NightLight /org/kde/KWin/NightLight org.kde.KWin.NightLight $p)"; done
echo "== nao perturbe"; u org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Inhibited
echo "== som"; timeout 4 wpctl get-volume @DEFAULT_AUDIO_SINK@; timeout 4 wpctl inspect @DEFAULT_AUDIO_SINK@ | grep -E 'node.description'
echo "== bluetooth"; timeout 4 bluetoothctl show 2>&1 | grep -E 'Powered|No default'; echo "pareados $(timeout 4 bluetoothctl devices Paired 2>/dev/null | grep -c ^Device) · conectados $(timeout 4 bluetoothctl devices Connected 2>/dev/null | grep -c ^Device)"
echo "== rede"; nmcli -t -f TYPE,STATE,CONNECTIVITY,DEVICE device 2>/dev/null | grep -vE '^(loopback|wifi-p2p)' || nmcli -t -f TYPE,STATE,DEVICE device
echo "== energia"; for m in CanSuspend CanHibernate CanReboot CanPowerOff; do echo "$m $(busctl call org.freedesktop.login1 /org/freedesktop/login1 org.freedesktop.login1.Manager $m)"; done
cat /sys/power/mem_sleep; echo "confirmar saida: $(kreadconfig6 --file ksmserverrc --group General --key confirmLogout --default 'true (padrao)')"
systemd-inhibit --list --no-legend --no-pager | awk '{print $1}' | sort | uniq -c
