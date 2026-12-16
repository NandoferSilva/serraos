#!/usr/bin/env python3
"""SerraOS: no editor de planilhas, a tradução "pt" (do Brasil) do ONLYOFFICE usa termos de
Portugal: "Folha" no lugar de "Planilha" (as abas novas saíam "Folha1") e até "Lençóis
escondidos" para as planilhas ocultas. Troca só nos textos, nunca nas chaves.
    traducao-planilha.py <pt.json>"""
import json, re, sys

caminho = sys.argv[1]
with open(caminho, encoding="utf-8") as f:
    textos = json.load(f)

trocas = [
    (r"Lençóis escondidos", "Planilhas ocultas"),
    (r"Folha de Cálculo em Branco", "Planilha em branco"),
    (r"folhas? da planilha", "planilha"),
    (r"(F|f)olha de trabalho", lambda m: ("P" if m.group(1) == "F" else "p") + "lanilha"),
    (r"\bFolhas\b", "Planilhas"), (r"\bfolhas\b", "planilhas"),
    (r"\bFolha\b", "Planilha"), (r"\bfolha\b", "planilha"),
]
mudou = 0
for chave, valor in textos.items():
    if not isinstance(valor, str):
        continue
    novo = valor
    for de, para in trocas:
        novo = re.sub(de, para, novo)
    if novo != valor:
        textos[chave] = novo
        mudou += 1

assert textos.get("SSE.Controllers.Main.txtSheet") == "Planilha", "nome padrão da aba não mudou"
with open(caminho, "w", encoding="utf-8") as f:
    json.dump(textos, f, ensure_ascii=False, separators=(",", ":"))
print(f"tradução das planilhas: {mudou} textos ajustados")
