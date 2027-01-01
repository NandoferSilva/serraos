"""Um aplicativo inventado que pede para não suspender nem bloquear a tela, enquanto estiver aberto. Só na VM."""
import dbus, signal, sys
b = dbus.SessionBus(); nome, motivo = sys.argv[1:3]
b.get_object("org.freedesktop.PowerManagement.Inhibit", "/org/freedesktop/PowerManagement/Inhibit").Inhibit(nome, motivo, dbus_interface="org.freedesktop.PowerManagement.Inhibit")
b.get_object("org.freedesktop.ScreenSaver", "/ScreenSaver").Inhibit(nome, motivo, dbus_interface="org.freedesktop.ScreenSaver")
signal.pause()
