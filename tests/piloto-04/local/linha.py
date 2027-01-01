"""a conta da linha do som, sem VM"""
import sys, os, json
T = sys.argv[1]; os.environ["QML_IMPORT_PATH"] = T; F = open(os.path.join(T, "ensaio.py")).read(); exec(F[:F.index("a = QApplication")].replace('"""ensaio', 'r"""ensaio'))
a = QApplication(sys.argv[:1]); v = QQuickView(); v.engine().addImportPath(T); av = []; v.engine().warnings.connect(lambda l: [av.append(e.toString()) for e in l]); v.setSource(QUrl.fromLocalFile(T + "/linha.qml")); r = v.rootObject(); v.show(); QTest.qWait(300); F = [0, 0]
def ev(js):
    q = QQmlExpression(qmlContext(r), r, js); x = q.evaluate(); x = x[0] if isinstance(x, tuple) else x
    if q.hasError(): print("ERRO", js, q.error().toString())
    return x.toVariant() if hasattr(x, "toVariant") else x
def ok(n, c, x=""): F[0 if c else 1] += 1; print("OK    " if c else "FALHOU", n, "·", x)
APP, VIRT, FIS, GRAV, MIC = {"media.class": "Stream/Output/Audio"}, {"media.class": "Audio/Sink", "monitor.channel-volumes": "true"}, {"media.class": "Audio/Sink"}, {"media.class": "Stream/Input/Audio"}, {"media.class": "Audio/Source"}
def m(vol, nivel, to=65536, p=APP, mudo=False): return [round(x, 1) for x in ev(f"medir({vol}, {nivel}, {to}, {json.dumps(p)}, {str(mudo).lower()})")]
W = m(.4, 0)[2]; perto = lambda a, b: abs(a - b) <= 1.5; AMP = round(65536 * 1.5)
x = m(.4, .0433); ok("aplicativo a 40%, som forte: raiz cúbica na barra inteira", perto(x[0], .0433 ** (1 / 3) * W), x)
x = m(.4, .0063); ok("aplicativo a 40%, som fraco", perto(x[0], .0063 ** (1 / 3) * W), x)
b = m(.4, .6936 * .064, p=VIRT); c = m(.4, .6936, p=FIS); ok("a mesma música em saída virtual e física: a mesma linha", perto(b[0], c[0]) and b[0] > 80, (b, c))
x = m(.4, 1.0, p=FIS); ok("som no máximo: para antes do botão", x[0] <= x[1] - 10 + .1 and x[0] > x[1] - 20, x)
ok("silêncio, zero e mudo: sem linha", [m(.4, 0)[0], m(0, .5)[0], m(.4, .04, mudo=True)[0], m(.4, .5, p=FIS, mudo=True)[0]] == [0] * 4)
ok("chiado de -66 dB não conta, em qualquer volume", [m(k, .0005 * k ** 3)[0] for k in (.2, .4, 1)] + [m(.4, .0005, p=FIS)[0]] == [0] * 4)
x = [m(.4, 10 ** (d / 20) * .064)[0] for d in range(-62, 1, 2)]; ok("cresce sem degrau do chiado ao máximo", all(q <= w for q, w in zip(x, x[1:])) and x[0] == 0 and max(w - q for q, w in zip(x, x[1:])) < 9, x)
x = m(1.0, 1.0, AMP); ok("escala até 150%, volume 100%: a barra vai a dois terços e a linha até ela", perto(x[1], W * 2 / 3) or abs(x[1] - W * 2 / 3) < 4 and x[0] <= x[1] - 9, x)
x = m(1.5, .5 * 1.0, AMP); y = m(1.5, .5, AMP, FIS); ok("a 150%: aplicativo pela marca de 100%, saída física pela barra", perto(x[0], .5 ** (1 / 3) * W * 2 / 3) and perto(y[0], .5 ** (1 / 3) * W), (x, y))
x = m(.5, .2, p=GRAV); ok("quem grava: o volume dele entra na conta", perto(x[0], .2 ** (1 / 3) * .5 * W), x); x = m(1, .1, p=MIC); ok("microfone: já chega com o volume", perto(x[0], .1 ** (1 / 3) * W), x)
A = m(.4, .0433)[0]; ev("pausar(true)"); a = ev("nivel(s.volume)"); ev("pausar(false)"); b = ev("nivel(s.volume)"); c = ev("nivel(0.04)"); ok("pausa de verdade: a linha some, a amostra guardada não volta, e a primeira nova já vale", A > 50 and a == 0 and b == 0 and c > 50, (A, a, b, c))
ev("pausar(true)"); ev("nativa(true)"); x = ev("nivel(s.volume)"); ev("nativa(false)"); ev("pausar(false)"); ok("com a linha voltar, a pausa também fica como era", x > 0, x)
ev("nativa(true)"); x = m(.4, .0433); ok("linha voltar: como era", perto(x[0], .0433 * x[1]), x); ok("nenhum aviso do QML", not av, av[:5]); print(F); sys.exit(F[1])
