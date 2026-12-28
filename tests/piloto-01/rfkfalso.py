#!/usr/bin/env python3
"""Só para a VM: o outro lado do rfk.c. Um rádio Bluetooth que se liga e desliga, no formato de /dev/rfkill."""
import os, selectors, socket, struct
C = "/run/rfkfalso"; F = "IBBBB"; soft = 0
if os.path.exists(C): os.remove(C)
s = socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET); s.bind(C); os.chmod(C, 0o666); s.listen(16); sel = selectors.DefaultSelector(); sel.register(s, 1); L = []
while True:
    for k, _ in sel.select():
        if k.fileobj is s: 
            c, _ = s.accept()
            try: c.send(struct.pack(F, 0, 2, 0, soft, 0))
            except OSError: c.close(); continue
            L.append(c); sel.register(c, 1); continue
        c = k.fileobj
        try: d = c.recv(64)
        except OSError: d = b""
        if not d: sel.unregister(c); L.remove(c); c.close(); continue
        i, t, op, v, _ = struct.unpack(F, d[:8])
        if op in (2, 3) and t in (0, 2):
            soft = v; print("bloqueio", soft, flush=True)
            for x in L:
                try: x.send(struct.pack(F, 0, 2, 2, soft, 0))
                except OSError: pass
