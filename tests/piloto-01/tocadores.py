#!/usr/bin/env python3
"""Só para a VM: tocadores de faz de conta no D-Bus (MPRIS), com dados fictícios. Uso: tocadores.py NOME...  Cada ordem
recebida vai para /tmp/ordens.txt com o nome de quem a recebeu. org.serra.Teste.Muda(json) troca qualquer coisa."""
import json, sys
import dbus, dbus.service
from dbus.mainloop.glib import DBusGMainLoop
from gi.repository import GLib
DBusGMainLoop(set_as_default=True)
PROPS, RAIZ, TOCA = "org.freedesktop.DBus.Properties", "org.mpris.MediaPlayer2", "org.mpris.MediaPlayer2.Player"
def variante(m):
    d = {"mpris:trackid": dbus.ObjectPath("/serra/faixa/%d" % m.get("n", 1)), "xesam:title": m.get("titulo", "")}
    if m.get("autor"): d["xesam:artist"] = dbus.Array([m["autor"]], signature="s")
    if m.get("album"): d["xesam:album"] = m["album"]
    if m.get("capa"): d["mpris:artUrl"] = m["capa"]
    if m.get("dur"): d["mpris:length"] = dbus.Int64(int(m["dur"] * 1e6))
    return dbus.Dictionary(d, signature="sv")
class Tocador(dbus.service.Object):
    def __init__(self, chave, nome, icone, simples=False):
        self.chave = chave; self.bus = dbus.SessionBus(private=True); self.bn = dbus.service.BusName(f"org.mpris.MediaPlayer2.{chave}", self.bus)
        super().__init__(self.bus, "/org/mpris/MediaPlayer2"); self.pos = 0
        self.i = {RAIZ: dict(CanQuit=True, CanRaise=True, HasTrackList=False, Identity=nome, DesktopEntry=icone, SupportedUriSchemes=dbus.Array([], signature="s"), SupportedMimeTypes=dbus.Array([], signature="s")),
                  TOCA: dict(PlaybackStatus="Paused", LoopStatus="None", Shuffle=False, Rate=1.0, MinimumRate=0.25, MaximumRate=2.0, Volume=0.5, CanGoNext=True, CanGoPrevious=True, CanPlay=True, CanPause=True, CanSeek=True, CanControl=True, Metadata=variante(dict(titulo="Faixa de teste", autor="Autor de teste", dur=200)))}
        if simples:                 # um tocador que não conhece ordem aleatória, repetição nem velocidade
            for k in ("LoopStatus", "Shuffle", "MinimumRate", "MaximumRate"): self.i[TOCA].pop(k)
    def diz(self, *a): open("/tmp/ordens.txt", "a").write(self.chave + " " + " ".join(str(x) for x in a) + "\n")
    @dbus.service.method(PROPS, in_signature="ss", out_signature="v")
    def Get(self, i, p): return dbus.Int64(self.pos) if p == "Position" else self.i[i][p]
    @dbus.service.method(PROPS, in_signature="s", out_signature="a{sv}")
    def GetAll(self, i):
        d = dict(self.i[i])
        if i == TOCA: d["Position"] = dbus.Int64(self.pos)
        return dbus.Dictionary(d, signature="sv")
    @dbus.service.method(PROPS, in_signature="ssv")
    def Set(self, i, p, v): self.diz("Set", p, v); self.muda(i, **{p: v})
    @dbus.service.signal(PROPS, signature="sa{sv}as")
    def PropertiesChanged(self, i, m, inv): pass
    def muda(self, i, **m): self.i[i].update(m); self.PropertiesChanged(i, dbus.Dictionary(m, signature="sv"), [])
    @dbus.service.signal(TOCA, signature="x")
    def Seeked(self, p): pass
    def ordem(nome, efeito=None):
        def f(self):
            self.diz(nome)
            if efeito: efeito(self)
        f.__name__ = nome; return f
    Play = dbus.service.method(TOCA)(ordem("Play", lambda s: s.muda(TOCA, PlaybackStatus="Playing")))
    Pause = dbus.service.method(TOCA)(ordem("Pause", lambda s: s.muda(TOCA, PlaybackStatus="Paused")))
    PlayPause = dbus.service.method(TOCA)(ordem("PlayPause", lambda s: s.muda(TOCA, PlaybackStatus="Paused" if s.i[TOCA]["PlaybackStatus"] == "Playing" else "Playing")))
    Stop = dbus.service.method(TOCA)(ordem("Stop", lambda s: s.muda(TOCA, PlaybackStatus="Stopped")))
    Next = dbus.service.method(TOCA)(ordem("Next"))
    Previous = dbus.service.method(TOCA)(ordem("Previous"))
    Raise = dbus.service.method(RAIZ)(ordem("Raise"))
    Quit = dbus.service.method(RAIZ)(ordem("Quit", lambda s: GLib.timeout_add(50, s.sair)))
    def sair(self): self.remove_from_connection(); self.bus.close(); VIVOS.pop(self.chave, None); return False
    @dbus.service.method(TOCA, in_signature="ox")
    def SetPosition(self, t, p): self.diz("SetPosition", int(p)); self.pos = int(p); self.Seeked(dbus.Int64(p))
    @dbus.service.method("org.serra.Teste", in_signature="s")
    def Muda(self, j):
        m = json.loads(j); f = m.pop("faixa", None); 
        if "pos" in m: self.pos = int(m.pop("pos") * 1e6)
        r = {k: v for k, v in m.items() if k in self.i[RAIZ]}; t = {k: v for k, v in m.items() if k not in r}
        for k in [k for k, v in t.items() if v is None]: self.i[TOCA].pop(k, None); t.pop(k)
        if f is not None: t["Metadata"] = variante(f)
        if r: self.muda(RAIZ, **r)
        if t: self.muda(TOCA, **t)
VIVOS = {}
for a in sys.argv[1:]: k, nome, icone, *r = a.split("="); VIVOS[k] = Tocador(k, nome, icone, bool(r))
GLib.timeout_add(500, lambda: True); GLib.MainLoop().run()
