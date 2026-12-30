#!/usr/bin/env python3
"""Só na VM: um aplicativo de faz de conta, que continua vivo depois de avisar. Sem ele, o Plasma tira as ações do aviso quando quem mandou sai.
Guarda em ~/sinais o que o Plasma devolve: sinal, número do aviso e texto. Nada é enviado a ninguém."""
import dbus, dbus.service, json, os
from dbus.mainloop.glib import DBusGMainLoop
from gi.repository import GLib
DBusGMainLoop(set_as_default=True); bus = dbus.SessionBus()
N = "org.freedesktop.Notifications"
o = bus.get_object(N, "/org/freedesktop/Notifications", follow_name_owner_changes=True); srv = dbus.Interface(o, N)
for s in ("ActionInvoked", "NotificationReplied", "NotificationClosed"):
    bus.add_signal_receiver(lambda i, t, s=s: open(os.path.expanduser("~/sinais"), "a").write(json.dumps([s, int(i), str(t)], ensure_ascii=False) + "\n"), signal_name=s, dbus_interface=N)
T = {"s": dbus.String, "y": dbus.Byte, "b": dbus.Boolean, "as": lambda v: dbus.Array(v, signature="s")}
class Emissor(dbus.service.Object):
    @dbus.service.method("org.serra.Emissor", in_signature="s", out_signature="u")
    def Envia(self, j):
        d = json.loads(j); return srv.Notify(d["app"], dbus.UInt32(0), d["icone"], d["titulo"], d["corpo"], dbus.Array(d["acoes"], signature="s"), dbus.Dictionary({k: T[t](v) for k, (t, v) in d["hints"].items()}, signature="sv"), dbus.Int32(d["t"]))
    @dbus.service.method("org.serra.Emissor", in_signature="u")
    def Fecha(self, ate):
        for i in range(1, ate + 1):
            try: srv.CloseNotification(dbus.UInt32(i))
            except dbus.DBusException: pass
nome = dbus.service.BusName("org.serra.Emissor", bus); e = Emissor(bus, "/"); GLib.MainLoop().run()
