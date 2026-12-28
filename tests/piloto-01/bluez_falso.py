#!/usr/bin/env python3
"""Só para a VM, que não tem Bluetooth: um serviço org.bluez de faz de conta (adaptador, três aparelhos
pareados e demoras parecidas com as reais). O adaptador do kernel vem do hci_vhci, para o bloqueio (rfkill)
ser o de verdade: ligar o rádio com o bloqueio ainda ativo é recusado, como no BlueZ.
org.serra.Teste em /teste muda as coisas "por fora"."""
import glob, os, sys
import dbus, dbus.service
from dbus.mainloop.glib import DBusGMainLoop
from gi.repository import GLib

DBusGMainLoop(set_as_default=True)
bus = dbus.SystemBus()
PROPS = "org.freedesktop.DBus.Properties"
OBJETOS = {}
MODO = {"radio": "normal", "fone": "falha"}


def diz(*a): print("FALSO", *a, flush=True)


class Erro(dbus.DBusException):
    def __init__(self, nome, msg): super().__init__(msg, name="org.bluez.Error." + nome)


def bloqueado():
    for r in glob.glob("/sys/class/rfkill/rfkill*"):
        if open(r + "/type").read().strip() == "bluetooth" and open(r + "/soft").read().strip() == "1": return True
    return False


class Objeto(dbus.service.Object):
    def __init__(self, caminho, ifaces):
        super().__init__(bus, caminho); self.caminho = caminho; self.i = ifaces; OBJETOS[caminho] = self

    @dbus.service.method(PROPS, in_signature="ss", out_signature="v")
    def Get(self, i, p): return self.i[i][p]

    @dbus.service.method(PROPS, in_signature="s", out_signature="a{sv}")
    def GetAll(self, i): return dbus.Dictionary(self.i.get(i, {}), signature="sv")

    @dbus.service.method(PROPS, in_signature="ssv", out_signature="")
    def Set(self, i, p, v):
        diz("Set", self.caminho.split("/")[-1], p, v)
        if p == "Powered":
            if v and bloqueado(): diz("recusado: bloqueado"); raise Erro("Failed", "Blocked through rfkill")
            if MODO["radio"] == "surdo": return
            GLib.timeout_add(500, radio, bool(v)); return
        self.muda(i, **{p: v})

    @dbus.service.signal(PROPS, signature="sa{sv}as")
    def PropertiesChanged(self, i, m, inv): pass

    def muda(self, i, **m):
        novo = {k: v for k, v in m.items() if self.i[i].get(k) != v}
        if novo:
            self.i[i].update(novo); self.PropertiesChanged(i, dbus.Dictionary(novo, signature="sv"), [])


class Raiz(dbus.service.Object):
    @dbus.service.method("org.freedesktop.DBus.ObjectManager", out_signature="a{oa{sa{sv}}}")
    def GetManagedObjects(self):
        return dbus.Dictionary({dbus.ObjectPath(c): dbus.Dictionary({k: dbus.Dictionary(v, signature="sv") for k, v in o.i.items()}, signature="sa{sv}")
                                for c, o in OBJETOS.items()}, signature="oa{sa{sv}}")

    @dbus.service.signal("org.freedesktop.DBus.ObjectManager", signature="oa{sa{sv}}")
    def InterfacesAdded(self, o, i): pass

    @dbus.service.signal("org.freedesktop.DBus.ObjectManager", signature="oas")
    def InterfacesRemoved(self, o, i): pass


class Gerente(Objeto):
    @dbus.service.method("org.bluez.AgentManager1", in_signature="os")
    def RegisterAgent(self, a, c): pass
    @dbus.service.method("org.bluez.AgentManager1", in_signature="o")
    def UnregisterAgent(self, a): pass
    @dbus.service.method("org.bluez.AgentManager1", in_signature="o")
    def RequestDefaultAgent(self, a): pass
    @dbus.service.method("org.bluez.ProfileManager1", in_signature="osa{sv}")
    def RegisterProfile(self, a, b, c): pass
    @dbus.service.method("org.bluez.ProfileManager1", in_signature="o")
    def UnregisterProfile(self, a): pass


class Adaptador(Objeto):
    @dbus.service.method("org.bluez.Adapter1")
    def StartDiscovery(self): diz("StartDiscovery"); self.muda("org.bluez.Adapter1", Discovering=True)
    @dbus.service.method("org.bluez.Adapter1")
    def StopDiscovery(self): self.muda("org.bluez.Adapter1", Discovering=False)
    @dbus.service.method("org.bluez.Adapter1", in_signature="a{sv}")
    def SetDiscoveryFilter(self, f): pass
    @dbus.service.method("org.bluez.Adapter1", in_signature="o")
    def RemoveDevice(self, d): diz("RemoveDevice!!")


D1 = "org.bluez.Device1"


class Aparelho(Objeto):
    @dbus.service.method(D1, async_callbacks=("ok", "erro"))
    def Connect(self, ok, erro):
        diz("Connect", self.i[D1]["Name"])
        if self.i[D1]["Icon"] == "audio-headset" and MODO["fone"] == "falha":
            GLib.timeout_add(3000, lambda: erro(Erro("Failed", "br-connection-page-timeout"))); return
        def pronto(): self.muda(D1, Connected=True); bateria(self); GLib.timeout_add(300, lambda: ok()); return False
        GLib.timeout_add(2500, pronto)
    @dbus.service.method(D1, async_callbacks=("ok", "erro"))
    def Disconnect(self, ok, erro):
        diz("Disconnect", self.i[D1]["Name"])
        def pronto(): self.muda(D1, Connected=False); ok(); return False
        GLib.timeout_add(1200, pronto)
    @dbus.service.method(D1)
    def Pair(self): diz("Pair!!")


def bateria(o):
    if o.i[D1]["Icon"] == "input-gaming" and "org.bluez.Battery1" not in o.i:
        o.i["org.bluez.Battery1"] = {"Percentage": dbus.Byte(80)}
        raiz.InterfacesAdded(dbus.ObjectPath(o.caminho), {"org.bluez.Battery1": dbus.Dictionary(o.i["org.bluez.Battery1"], signature="sv")})


def radio(v):
    if not v:
        for a in aparelhos: a.muda(D1, Connected=False)
    adaptador.muda("org.bluez.Adapter1", Powered=v); diz("rádio", v); return False


class Teste(dbus.service.Object):
    @dbus.service.method("org.serra.Teste", in_signature="ib")
    def Conectado(self, n, v): aparelhos[n].muda(D1, Connected=bool(v)); bateria(aparelhos[n]) if v else None
    @dbus.service.method("org.serra.Teste", in_signature="ss")
    def Modo(self, k, v): MODO[str(k)] = str(v)
    @dbus.service.method("org.serra.Teste", in_signature="b")
    def Radio(self, v): radio(bool(v))
    @dbus.service.method("org.serra.Teste")
    def Chega(self): a = novo(len(aparelhos)); raiz.InterfacesAdded(dbus.ObjectPath(a.caminho), {k: dbus.Dictionary(v, signature="sv") for k, v in a.i.items()})


def vigiar(fd, _):
    os.read(fd, 8)
    if bloqueado() and adaptador.i["org.bluez.Adapter1"]["Powered"]: radio(False)
    return True


os.system("modprobe hci_vhci; modprobe rfkill")
try:
    vhci = os.open("/dev/vhci", os.O_RDWR); os.write(vhci, b"\xff\x00")   # adaptador do kernel que não responde
except OSError as e: diz("sem vhci:", e)
raiz = Raiz(bus, "/")
Gerente("/org/bluez", {"org.bluez.AgentManager1": {}, "org.bluez.ProfileManager1": {}})
adaptador = Adaptador("/org/bluez/hci0", {"org.bluez.Adapter1": dict(Address="00:11:22:33:44:00", AddressType="public", Name="vm", Alias="vm", Class=dbus.UInt32(0), Powered=True,
    Discoverable=False, DiscoverableTimeout=dbus.UInt32(0), Pairable=True, PairableTimeout=dbus.UInt32(0), Discovering=False, UUIDs=dbus.Array([], signature="s"), Modalias="usb:v1D6Bp0246d0540")})
aparelhos = []
TIPOS = (("Controle de teste", "input-gaming", 0x000508), ("Fone de teste", "audio-headset", 0x240404), ("Mouse de teste", "input-mouse", 0x000580))
def novo(n):
    nome, icone, classe = TIPOS[n % 3]; nome += "" if n < 3 else f" {n + 1}"; end = f"00:11:22:33:44:{n + 1:02X}"
    a = Aparelho("/org/bluez/hci0/dev_" + end.replace(":", "_"), {D1: dict(Address=end, AddressType="public", Name=nome, Alias=nome, Class=dbus.UInt32(classe), Icon=icone,
        Paired=True, Bonded=True, Trusted=True, Blocked=False, LegacyPairing=False, Connected=n == 2, ServicesResolved=False, UUIDs=dbus.Array([], signature="s"), Adapter=dbus.ObjectPath("/org/bluez/hci0"))})
    aparelhos.append(a); return a
for n in range(int(sys.argv[1]) if len(sys.argv) > 1 else 3): novo(n)
Teste(bus, "/teste")
try:
    r = os.open("/dev/rfkill", os.O_RDONLY); GLib.io_add_watch(r, GLib.IO_IN, vigiar)
except OSError as e: diz("sem rfkill:", e)
nome = dbus.service.BusName("org.bluez", bus)
diz("no ar · rfkill:", [open(x + "/name").read().strip() for x in glob.glob("/sys/class/rfkill/rfkill*")])
GLib.MainLoop().run()
