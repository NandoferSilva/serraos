#!/usr/bin/env python3
"""0.7 r1: leitura das interfaces na VM. Sem pacote novo e sem nenhuma ação de energia ou sessão."""
import sys
sys.path.insert(0, "tests/r14")
from comum import *

log("de pé em", espera_vm())
time.sleep(20)
confere("sessão aberta", entrar())
time.sleep(8)
vm("cat > ler.sh <<'FIM'\n" + open("tests/r07-1/ler.sh").read() + "FIM", mostra=False)
ui("bash ~/ler.sh")
for s, o in (("org.kde.ScreenBrightness", "/org/kde/ScreenBrightness"), ("org.kde.KWin.NightLight", "/org/kde/KWin/NightLight"),
             ("org.freedesktop.Notifications", "/org/freedesktop/Notifications"), ("org.freedesktop.ScreenSaver", "/ScreenSaver"),
             ("org.kde.LogoutPrompt", "/LogoutPrompt"), ("org.kde.Shutdown", "/Shutdown")):
    vm(f"busctl --user introspect {s} {o} --no-pager | grep -vE 'org.freedesktop.DBus|^\\.(Get|GetAll|Set|Ping|GetMachineId|Introspect)' | cut -c1-110")
vm("busctl introspect org.freedesktop.login1 /org/freedesktop/login1 org.freedesktop.login1.Manager --no-pager | grep -E 'Suspend|Reboot|PowerOff|Inhibit|Prepare|BlockInhibited' | cut -c1-120")
vm("cd /usr/lib/qt6/qml/org/kde; ls -d bluezqt notificationmanager kworkspace layershell pulseaudioqt plasma/private/volume plasma/private/sessions plasma/private/brightnesscontrolplugin plasma/networkmanagement plasma/workspace/dbus plasma/private/bluetooth 2>&1; ls /usr/share/plasma/plasmoids /usr/lib/qt6/plugins/plasma/applets | grep -E 'lock_logout|brightness|volume|bluetooth|notifications|networkmanagement'")
vm("ls -d /usr/include/{KF6/KF6PulseAudioQt,KF6/PulseAudioQt,KF6/BluezQt,LayerShellQt,kworkspace6,libnotificationmanager,notificationmanager} 2>&1; pacman -Q plasma-workspace powerdevil plasma-pa bluedevil bluez-qt pulseaudio-qt layer-shell-qt libkscreen")
fim()
