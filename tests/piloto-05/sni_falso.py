#!/usr/bin/env python3
"""itens de bandeja de teste, com nomes inventados: um de nome comprido e um que muda de visibilidade. uso: sni_falso.py ID TITULO DICA DESCRICAO ICONE"""
import sys, os, dbus, dbus.service, dbus.mainloop.glib
from gi.repository import GLib
I, TIT, DICA, DESC, ICO = sys.argv[1:6]; SNI = "org.kde.StatusNotifierItem"
dbus.mainloop.glib.DBusGMainLoop(set_as_default=True); b = dbus.SessionBus(); nome = f"org.kde.StatusNotifierItem-{os.getpid()}-1"; bn = dbus.service.BusName(nome, b)
class Item(dbus.service.Object):
    estado = "Passive"
    def p(s): return {"Category": "ApplicationStatus", "Id": I, "Title": TIT, "Status": s.estado, "WindowId": dbus.Int32(0), "IconName": ICO, "OverlayIconName": "", "AttentionIconName": "", "ItemIsMenu": False, "Menu": dbus.ObjectPath("/SemMenu"),
                      "ToolTip": dbus.Struct(("", dbus.Array([], signature="(iiay)"), DICA, DESC), signature="sa(iiay)ss")}
    @dbus.service.method(dbus.PROPERTIES_IFACE, "ss", "v")
    def Get(s, i, n): return s.p()[n]
    @dbus.service.method(dbus.PROPERTIES_IFACE, "s", "a{sv}")
    def GetAll(s, i): return s.p()
    @dbus.service.signal(SNI, "s")
    def NewStatus(s, e): pass
    @dbus.service.method(SNI, "ii")
    def Activate(s, x, y): print("ATIVADO", I, flush=True)
    @dbus.service.method(SNI, "ii")
    def ContextMenu(s, x, y): pass
    @dbus.service.method("org.serraos.Teste", "s")
    def Estado(s, e): s.estado = str(e); s.NewStatus(s.estado)
o = Item(b, "/StatusNotifierItem"); dbus.service.BusName(f"org.serraos.Teste.{I}", b, do_not_queue=True)
_g = dbus.service.BusName(f"org.serraos.Teste.{I}", b)
b.get_object("org.kde.StatusNotifierWatcher", "/StatusNotifierWatcher").RegisterStatusNotifierItem(nome, dbus_interface="org.kde.StatusNotifierWatcher"); GLib.MainLoop().run()
