"""Só para a VM, onde não há processador com perfis: um org.freedesktop.UPower.PowerProfiles de faz de conta, com três perfis. O painel, o powerdevil e a conversa entre eles são os de verdade.
segurar NOME MOTIVO (em org.serra.Teste) imita um aplicativo que pede o desempenho."""
import dbus, dbus.service, sys
from dbus.mainloop.glib import DBusGMainLoop
from gi.repository import GLib
DBusGMainLoop(set_as_default=True); bus = dbus.SystemBus(); I = "org.freedesktop.UPower.PowerProfiles"; P = "org.freedesktop.DBus.Properties"
class F(dbus.service.Object):
    v = {"ActiveProfile": "balanced", "PerformanceInhibited": "", "PerformanceDegraded": "", "Version": "0.30", "Actions": dbus.Array([], "s"), "ActionsInfo": dbus.Array([], "a{sv}"), "BatteryAware": True, "ActiveProfileHolds": dbus.Array([], "a{sv}"),
         "Profiles": dbus.Array([dbus.Dictionary({"Profile": p, "Driver": "multiple", "PlatformDriver": "platform_profile", "CpuDriver": "amd_pstate"}, "sv") for p in ("power-saver", "balanced", "performance")], "a{sv}")}
    @dbus.service.method(P, "ss", "v")
    def Get(self, i, n): return self.v[n]
    @dbus.service.method(P, "s", "a{sv}")
    def GetAll(self, i): return self.v
    @dbus.service.method(P, "ssv")
    def Set(self, i, n, x): print("PEDIDO", n, x, flush=True); self.v[n] = x; self.PropertiesChanged(I, {n: x}, [])
    @dbus.service.signal(P, "sa{sv}as")
    def PropertiesChanged(self, i, m, f): pass
    @dbus.service.method(I, "sss", "u")
    def HoldProfile(self, p, r, a): return 1
    @dbus.service.method(I, "u")
    def ReleaseProfile(self, c): pass
    @dbus.service.method("org.serra.Teste", "ss")
    def segurar(self, nome, motivo): self.v["ActiveProfileHolds"] = dbus.Array([dbus.Dictionary({"Profile": "performance", "Reason": motivo, "ApplicationId": nome}, "sv")] if nome else [], "a{sv}"); self.v["ActiveProfile"] = "performance" if nome else "balanced"; self.PropertiesChanged(I, {k: self.v[k] for k in ("ActiveProfileHolds", "ActiveProfile")}, [])
n = [dbus.service.BusName(x, bus, replace_existing=True, do_not_queue=True) for x in (I, "net.hadess.PowerProfiles")]
PED = [0]
def troca(): PED[0] ^= 1; f.segurar(*(("Jogo de teste", "partida em andamento") if PED[0] else ("", ""))); print("APLICATIVO", PED[0], flush=True); return True
GLib.unix_signal_add(GLib.PRIORITY_DEFAULT, 10, troca)      # kill -USR1: o aplicativo pede, e depois solta
f = F(bus, "/org/freedesktop/UPower/PowerProfiles"); print("no ar", flush=True); GLib.MainLoop().run()
