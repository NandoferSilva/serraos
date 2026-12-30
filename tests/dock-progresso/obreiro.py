#!/usr/bin/env python3
"""Só na VM: tarefas de faz de conta, pelo mesmo serviço que o Dolphin usa, para comandar o avanço, a pausa e o fim com exatidão. Nenhum arquivo é copiado.
Também manda o progresso pela via direta, a dos programas que não passam pelas tarefas do Plasma."""
import dbus, dbus.service
from dbus.mainloop.glib import DBusGMainLoop
from gi.repository import GLib
DBusGMainLoop(set_as_default=True); bus = dbus.SessionBus(); V = {}; A = {}
D = lambda d: dbus.Dictionary(d, signature="sv")
def srv(): return dbus.Interface(bus.get_object("org.kde.kuiserver", "/JobViewServer"), "org.kde.JobViewServerV2")
class Obreiro(dbus.service.Object):
    @dbus.service.method("org.serra.Obreiro", in_signature="ssu")
    def Nova(self, n, app, p):
        V[n] = dbus.Interface(bus.get_object("org.kde.kuiserver", srv().requestView(app, 3, D({"immediate": dbus.Boolean(True), "title": f"Tarefa de teste {n}"}))), "org.kde.JobViewV3"); self.Vai(n, p)
    @dbus.service.method("org.serra.Obreiro", in_signature="su")
    def Vai(self, n, p): V[n].update(D({"percent": dbus.UInt32(p), "infoMessage": "teste"}))
    @dbus.service.method("org.serra.Obreiro", in_signature="sb")
    def Pausa(self, n, s): V[n].update(D({"suspended": dbus.Boolean(s)}))
    @dbus.service.method("org.serra.Obreiro", in_signature="suu")
    def Anda(self, n, ate, ms):
        """um por cento a cada tantos milissegundos"""
        A.setdefault(n, [0]); A[n] = [int(A[n][0])]
        def passo(l=A[n]):
            if A.get(n) is not l or l[0] >= ate: return False
            l[0] += 1; self.Vai(n, l[0]); return True
        GLib.timeout_add(ms, passo)
    @dbus.service.method("org.serra.Obreiro", in_signature="su")
    def Fim(self, n, erro): A.pop(n, None); V.pop(n).terminate(dbus.UInt32(erro), "" if erro == 0 else "cancelada", D({}))
    @dbus.service.signal("com.canonical.Unity.LauncherEntry", signature="sa{sv}")
    def Update(self, uri, props): pass
    @dbus.service.method("org.serra.Obreiro", in_signature="sdb")
    def Direto(self, app, p, v): self.Update("application://" + app + ".desktop", D({"progress": dbus.Double(p), "progress-visible": dbus.Boolean(v)}))
nome = dbus.service.BusName("org.serra.Obreiro", bus); o = Obreiro(bus, "/teste"); GLib.MainLoop().run()
