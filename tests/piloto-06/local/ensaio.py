"""ensaio local dos painéis de hardware. uso: sh tests/piloto-06/local/rodar.sh"""
import sys, os
T, A = sys.argv[1:3]; F = open(os.path.join(A, "ensaio.py")).read(); exec(F[:F.index("v.rootContext()")].replace("sys.argv[1]", "T"))
v.rootContext().setContextProperty("ESC", bool(os.environ.get("ESCURO"))); v.setSource(QUrl.fromLocalFile(T + "/hardware.qml")); [print(e.toString()) for e in v.errors()]; exec(F[F.index("r = v.rootObject()"):F.index("esp(400)")])
esp(400); antes = ev("foto(painel, '') + foto(lista, '')"); ev("ligar()"); esp(500); P = lambda n: v.grabWindow().save(f"{T}/h{os.environ.get('PT', '')}-{n}{'-e' if os.environ.get('ESCURO') else ''}.png")
P("uma"); h1 = ev("painel.implicitHeight"); M = ev("medidas()"); print(M)
ok("uma tela: cinco botões fora, orientação no lugar", ev("fila.visible") is False and ev("aviso.opacity") == 0, h1)
ok("nome curto: ação ao lado; comprido ou com recusa: embaixo, sem cortar", M["curta"][2] < 8 and M["curtam"][2] < 8 and M["longa"][2] > 30 and M["longam"][2] > 50 and M["recusa"][2] > 50 and M["recusac"][2] > 50 and not any(m[5] for m in M.values()), M)
ev("longa.deviceIsBusy = true"); esp(200); m = ev("medidas()"); ok("trabalhando, nada muda de lugar", abs(m["longa"][0] - M["longa"][0]) < 1, (m["longa"], M["longa"])); ev("longa.deviceIsBusy = false"); esp(200)
ev("telas = 2"); esp(400); P("duas"); ok("duas telas: os cinco voltam", ev("fila.visible") and ev("botoes().every((b) => b.visible && b.enabled && b.contentItem.opacity === 0)"), ev("painel.implicitHeight"))
ev("botoes()[2].forceActiveFocus(Qt.TabFocusReason)"); esp(200); P("foco"); ev("telas = 1"); esp(400); ok("a segunda tela sai com o teclado num comando: ele passa para a chave", ev("chave.activeFocus && chave.visualFocus"), ev("String(Window.window ? 1 : 0)") if False else ""); ok("e a altura volta", ev("painel.implicitHeight") == h1, (ev("painel.implicitHeight"), h1))
ev("telas = 2; pt = 15"); esp(500); P("150-duas"); os.environ.get("PT") != "15" or ok("150%: nenhuma legenda cortada", not ev("botoes().some((b) => { for (const t of b.children) for (const x of t.children) if (x.truncated || (x.lineCount !== undefined && x.contentWidth > x.width + 1)) return true; return false })")); ev("telas = 1"); esp(400); P("150-uma"); ev("pt = 10"); esp(300)
ev("desligar()"); esp(300); d = ev("foto(painel, '') + foto(lista, '')"); dif = [(x, y) for x, y in zip(antes.split("\n"), d.split("\n")) if x != y]; ok("ao desligar, tudo volta ao que era", not dif, dif[:4])
av = [x for x in dict.fromkeys(av)]; ok("nenhum aviso do QML", not av, "\n   ".join(av[:25])); print(F)
