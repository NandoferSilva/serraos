#!/usr/bin/env python3
"""Fica ligado na serial da VM e digita a frase-senha quando o disco pedir.

    digitar-frase.py SOCKET FRASE
Funciona como alguém no teclado do PC: espera aparecer o pedido de frase-senha
e digita. Continua lendo até a VM desligar.
"""
import re, socket, sys, time

caminho, frase = sys.argv[1], sys.argv[2]
s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
for _ in range(200):
    try:
        s.connect(caminho)
        break
    except OSError:
        time.sleep(0.1)
else:
    sys.exit("serial da VM não apareceu")

pedido = re.compile(rb"enter passphrase", re.I)
buf, vezes = b"", 0
while True:
    try:
        dados = s.recv(4096)
    except OSError:
        break
    if not dados:
        break
    buf = (buf + dados)[-4096:]
    if pedido.search(buf) and vezes < 3:
        time.sleep(1)
        s.sendall(frase.encode() + b"\r")
        vezes += 1
        print(f"[digitar-frase] frase digitada ({vezes}x)", flush=True)
        buf = b""
