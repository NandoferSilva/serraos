#!/usr/bin/env python3
"""Rodada 5: quantas vezes Anterior e Próximo faltam ao abrir o Firefox, na 0.7.2 e na candidata."""
import os
os.environ["SO_ABERTURAS"] = "1"; os.environ["ABERTURAS"] = "12"
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bateria.py"); __file__ = p
exec(compile(open(p).read(), p, "exec"))
