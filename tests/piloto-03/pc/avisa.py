#!/usr/bin/env python3
"""Manda um aviso ao Plasma e espera a resposta, só com o Python básico. O notify-send não serve aqui: ele fecha o aviso sozinho no fim do tempo,
e no teste quem decide isso tem de ser o Plasma. Nada sai deste computador.
uso: avisa.py TEMPO_MS ORIGEM TÍTULO TEXTO APLICATIVO|- FICA(0|1) ação=Rótulo…
A primeira linha é o número do aviso. Depois, uma linha por resposta. Com FICA=1 ele continua vivo depois que o aviso expira, para as ações valerem no histórico."""
import os, re, socket, struct, sys, time
tempo, origem, titulo, texto, app, fica = int(sys.argv[1]), *sys.argv[2:6], sys.argv[6] == "1"; acoes = [x for a in sys.argv[7:] for x in a.split("=", 1)]
class M:
    """o formato do D-Bus: cada valor alinhado ao seu tamanho"""
    def __init__(s): s.b = bytearray()
    def al(s, n): s.b += b"\0" * (-len(s.b) % n)
    def u(s, v): s.al(4); s.b += struct.pack("<I", v); return s
    def i(s, v): s.al(4); s.b += struct.pack("<i", v); return s
    def s(s, v): e = v.encode(); s.u(len(e)); s.b += e + b"\0"; return s
    def g(s, v): s.b += bytes([len(v)]) + v.encode() + b"\0"; return s
    def lista(s, f, n=4):
        s.u(0); p = len(s.b); s.al(n); ini = len(s.b); f(s); s.b[p - 4:p] = struct.pack("<I", len(s.b) - ini); return s
serie = 0
def chamar(dest, caminho, iface, membro, assina="", corpo=b""):
    global serie; serie += 1; h = M(); h.b += b"l\x01\0\x01"; h.u(len(corpo)); h.u(serie)
    def campos(m):
        for cod, t, v in ((1, "o", caminho), (2, "s", iface), (3, "s", membro), (6, "s", dest), (8, "g", assina)):
            if v: m.al(8); m.b += bytes([cod]); m.g(t); (m.g if t == "g" else m.s)(v)
    h.lista(campos, 8); h.al(8); s.sendall(bytes(h.b) + corpo); return serie
end = os.environ.get("DBUS_SESSION_BUS_ADDRESS") or f"unix:path=/run/user/{os.getuid()}/bus"; m = re.search(r"unix:(path|abstract)=([^,;]+)", end)
s = socket.socket(socket.AF_UNIX); s.connect(("\0" if m[1] == "abstract" else "") + m[2]); s.sendall(b"\0AUTH EXTERNAL " + str(os.getuid()).encode().hex().encode() + b"\r\n")
if not s.recv(512).startswith(b"OK"): sys.exit("o barramento recusou")
s.sendall(b"BEGIN\r\n"); buf = b""
def ler(ate):
    """devolve (tipo, resposta a, membro, corpo), ou None quando o prazo acaba"""
    global buf
    while True:
        if len(buf) >= 16:
            tam, _, campos = struct.unpack("<III", buf[4:16]); total = 16 + campos + (-campos % 8) + tam
            if len(buf) >= total:
                msg, buf = buf[:total], buf[total:]; r = membro = None; p = 16
                while p < 16 + campos:
                    p += -p % 8; cod, n = msg[p], msg[p + 1]; t = chr(msg[p + 2]); p += 3 + n
                    if t == "g": p += msg[p] + 2; continue
                    p += -p % 4; v = struct.unpack_from("<I", msg, p)[0]; p += 4
                    if t != "u": x = msg[p:p + v].decode(); p += v + 1
                    if cod == 5: r = v
                    if cod == 3: membro = x
                return msg[1], r, membro, msg[total - tam:]
        falta = ate - time.time()
        if falta <= 0: return None
        s.settimeout(falta)
        try: d = s.recv(65536)
        except TimeoutError: return None
        if not d: return None
        buf += d
N, P = "org.freedesktop.Notifications", "/org/freedesktop/Notifications"
chamar("org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus", "Hello")
chamar("org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus", "AddMatch", "s", bytes(M().s(f"type='signal',interface='{N}'").b))
c = M().s(origem).u(0).s("dialog-information").s(titulo).s(texto).lista(lambda m: [m.s(a) for a in acoes])
def dicas(m):
    if app != "-": m.al(8); m.s("desktop-entry"); m.g("s"); m.s(app); m.al(8); m.s("x-kde-appname"); m.g("s"); m.s(app.rsplit(".", 1)[-1])
n = chamar(N, P, N, "Notify", "susssasa{sv}i", bytes(c.lista(dicas, 8).i(tempo).b)); num = None; fim = time.time() + 600
while (r := ler(fim)) is not None:
    tipo, resp, membro, corpo = r
    if tipo == 3 and resp == n: sys.exit("o Plasma recusou o aviso")
    if tipo == 2 and resp == n: num = struct.unpack("<I", corpo[:4])[0]; print(num, flush=True)
    if tipo != 4 or num is None or len(corpo) < 8: continue
    q, v = struct.unpack("<II", corpo[:8])
    if q != num: continue
    if membro == "ActionInvoked": print(corpo[8:8 + v].decode(), flush=True); fim = min(fim, time.time() + 2)      # mais 2 s, para ver se responde duas vezes
    if membro == "NotificationClosed" and not (fica and v == 1): fim = min(fim, time.time() + 2)
