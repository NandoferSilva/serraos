#!/usr/bin/env python3
# SerraOS: completa o NotepadNext_pt_BR.ts com as traduções de traducao-pt_BR.tsv
import sys
import xml.etree.ElementTree as ET

ts, tsv = sys.argv[1], sys.argv[2]
tabela = {}
for linha in open(tsv, encoding="utf-8"):
    if not linha.strip() or linha.startswith("#"):
        continue
    ctx, origem, traducao = linha.rstrip("\n").split("\t")
    tabela[(ctx, origem)] = traducao

arvore = ET.parse(ts)
feitas = 0
for contexto in arvore.getroot().iter("context"):
    nome = contexto.find("name").text
    for msg in contexto.iter("message"):
        tr = msg.find("translation")
        chave = (nome, msg.find("source").text)
        if tr is None or tr.get("type") != "unfinished" or chave not in tabela:
            continue
        texto = tabela[chave]
        for filho in list(tr):
            tr.remove(filho)
        if msg.get("numerus") == "yes":
            tr.text = None
            for forma in texto.split(" || "):
                ET.SubElement(tr, "numerusform").text = forma
        else:
            tr.text = texto
        del tr.attrib["type"]
        feitas += 1
arvore.write(ts, encoding="utf-8", xml_declaration=True)
print(f"pt_BR: {feitas} traduções completadas")
