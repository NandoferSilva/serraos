import sys, os
T = sys.argv[1]; sys.path.insert(0, T); os.environ["QML_IMPORT_PATH"] = T + "/m"
from PySide6.QtQuick import QQuickView, QQuickWindow, QSGRendererInterface; from PySide6.QtWidgets import QApplication; from PySide6.QtCore import QUrl; from PySide6.QtTest import QTest; from PySide6.QtQml import QQmlExpression, qmlContext; from PySide6.QtGui import QColor
import recursos
SOFT = os.environ.get("QT_QUICK_BACKEND") == "software"
if not SOFT: QQuickWindow.setGraphicsApi(QSGRendererInterface.OpenGL)
a = QApplication(sys.argv[:1]); v = QQuickView(); v.engine().addImportPath(T + "/m"); v.setSource(QUrl.fromLocalFile(T + "/cena.qml"))
for e in v.errors(): print(e.toString())
r = v.rootObject(); v.show(); esp = QTest.qWait; F = [0, 0]
def ev(js):
    q = QQmlExpression(qmlContext(r), r, js); x = q.evaluate()
    if q.hasError(): print("ERRO", js, q.error().toString())
    x = x[0] if isinstance(x, tuple) else x
    return x.toVariant() if hasattr(x, "toVariant") else x
def ok(n, c, x=""): F[0 if c else 1] += 1; print("OK    " if c else "FALHOU", n, "·", x)
E = lambda: ev("(function(){const m=mare();return m?[m.estado,+m.nivel.toFixed(3),m.situacao,+m.brilho.toFixed(3),m.oculta,+m.onda.toFixed(2),+m.alvo.toFixed(2)]:null})()")
esp(400)
if SOFT:
    ev("mensagem(40,true)"); esp(500); ok("sem placa de vídeo, a barra do Plasma aparece", ev("nativa(t1)") == 1 and E()[0] == "nada", (ev("nativa(t1)"), E())); print(F); sys.exit(F[1] > 0)
quadros = [0]; v.frameSwapped.connect(lambda: quadros.__setitem__(0, quadros[0] + 1))
def conta(ms): esp(200); q = quadros[0]; esp(ms); return quadros[0] - q
ok("uma água por tarefa, e nenhuma onde falta a peça", E() is not None and E()[0] == "nada", E()); ok("em repouso, nenhum quadro", conta(1500) == 0)
ev("tarefa('org.kde.dolphin',1,0)"); ev("mensagem(0,true)"); esp(300); ok("em 0%, nada à vista", E()[1] == 0 and ev("nativa(t1)") == 0, E())
ev("muda(0,'percentage',38); mensagem(38,true)"); esp(90); m = E()[1]; esp(900); ok("sobe suave até o valor, sem passar", 0 < m < 0.38 and E()[1] == 0.38, (m, E())); ok("a tarefa é reconhecida", E()[2] == "andando", E()); n = conta(1500); ok("em movimento, de 20 a 30 quadros por segundo", 26 <= n <= 50, n)
b = []
for _ in range(80): esp(50); b.append(E()[3])
ok("o reflexo passa uma vez a cada 3,15 s", max(b) == 0.69 and 12 <= sum(x > 0 for x in b) <= 50, sum(x > 0 for x in b))
ev("muda(0,'jobState',2)"); esp(700); e = E(); n = conta(1200); ok("pausada: congela, sem reflexo e sem quadros", e[2] == "pausada" and e[3] == 0 and E()[5] == e[5] and n == 0, (e, n))
ev("muda(0,'jobState',1)"); esp(300); ok("retomada: anda de novo", E()[5] > e[5] and E()[2] == "andando", E())
ev("tarefa('org.kde.dolphin',1,0); mensagem(19,true)"); esp(900); ok("entra outra: a média cai, e o nível desce", E()[1] == 0.19, E())
ev("muda(0,'jobState',2)"); esp(300); ok("pausa de uma só: segue em movimento", E()[2] == "andando" and conta(600) > 10, E()); ev("muda(1,'jobState',2)"); esp(700); ok("as duas pausadas: repousa", E()[2] == "pausada" and conta(900) == 0, E())
ev("mensagem(21,true)"); esp(600); ok("se a conta não fecha com a do Plasma, não se afirma a pausa", E()[2] == "?", E())
ev("tarefa('outro.app',1,50)"); esp(200); ok("tarefa de outro aplicativo não interfere", E()[2] == "?", E()); ev("mensagem(19,true)"); esp(600)
ev("muda(1,'jobError',1); muda(1,'jobState',0); muda(0,'jobState',1); mensagem(38,true)"); esp(800); ok("cancelar uma: vale a que sobrou", E()[1] == 0.38, E())
ev("muda(0,'jobError',1); muda(0,'jobState',0); muda(0,'updated',new Date(Date.now()+1000)); mensagem(0,false)"); esp(120); e = E(); esp(400); ok("cancelar a última: some de onde está", e[0] == "saindo" and e[1] == 0.38 and E()[0] == "nada", (e, E())); n = conta(1200); ok("e nada mais se redesenha", n <= 1, n)      # um quadro é a lista de tarefas saindo da memória
esp(700); ev("banco.guardadas = []; tarefa('org.kde.dolphin',1,70)"); ev("mensagem(70,true)"); esp(300); ok("a nova começa de novo", E()[0] == "cheia" and E()[1] == 0.7, E())
i = ev("banco.lista.count") - 1; ev(f"muda({i},'jobState',0); muda({i},'updated',new Date(Date.now()+9000)); mensagem(0,false)"); mx = 0
for _ in range(12): esp(25); mx = max(mx, E()[1])
esp(300); ok("concluída: completa e some", mx > 0.9 and E()[0] == "nada", (mx, E()))
ev("mensagem(50,true)"); esp(300); ok("sem tarefa conhecida: não se sabe", E()[2] == "?", E()); esp(5200); ok("e o movimento repousa depois do último avanço", conta(1000) == 0, E()); ev("mensagem(51,true)"); ok("e volta com um avanço", conta(1000) > 15)
ev("mensagem(52,true)"); esp(300); ev("janela(true,true)"); esp(100); n = conta(1000); ev("mensagem(53,true)"); esp(100); e = E(); ok("com uma janela em tela cheia na frente: parada, com o valor em dia", n == 0 and e[1] == 0.53 and e[3] == 0, (n, e)); ev("janela(true,false)"); ev("mensagem(51,true)"); ok("sem ela, volta", conta(800) > 10)
ev("unidades.longDuration = 0"); esp(300); ok("animações desligadas: só o nível", conta(900) == 0 and E()[1] == 0.51, E()); ev("mensagem(80,true)"); esp(80); ok("e o nível acompanha na hora", E()[1] == 0.8, E()); ev("mensagem(0,false)"); esp(80); ok("e o fim é seco", E()[0] == "nada", E()); ev("unidades.longDuration = 200")
ev("mensagem(120,true)"); esp(200); ok("valor fora da régua: fica o do Plasma", ev("nativa(t1)") == 1 and E()[0] == "nada", ev("nativa(t1)")); ev("mensagem(0,false)")
ev("nada(50,true)"); esp(200); ok("onde falta a peça, o Plasma aparece", ev("nativa(t2)") == 1); ev("nada(0,false)")
ev("banco.guardadas = []; mensagem(50,true); tarefa('org.kde.dolphin',1,50)"); esp(900); o = E()[5]; R = []
for faz in ("mares.tarefas = [t1, t2, t3]", "mares.tarefas = [t3, t1, t2]", "nascer()", "morrer()", "mares.tarefas = [t1, t2]"): ev(faz); esp(400); e = E(); R.append((faz, ev("nativa(t1)"), ev("quantas()"), e and e[0], e and e[1], bool(e) and e[5] > o)); o = e[5] if e else 0
ok("abrir, mover e fechar outro ícone no meio de uma tarefa: a mesma água, sem a barra do Plasma", all(x[1:] == (0, 1, "cheia", 0.5, True) for x in R), R)
ev("mares.tarefas = []"); esp(300); a = (ev("nativa(t1)"), ev("quantas()")); ev("mares.tarefas = [t1, t2]"); esp(300); ok("desligar e ligar no meio: a do Plasma, e depois a água", a == (1, 0) and ev("nativa(t1)") == 0 and ev("quantas()") == 1, (a, ev("nativa(t1)"), ev("quantas()")))
ev("mares.tarefas = []; mares.tarefas = [t1, t2]"); esp(300); ok("e também na mesma hora", ev("nativa(t1)") == 0 and ev("quantas()") == 1, (ev("nativa(t1)"), ev("quantas()"))); ev("mensagem(0,false)"); esp(600)
if not os.environ.get("FOTOS"): ev("mensagem(50,true)"); esp(300); ev("mares.destroy()"); esp(200); ok("desligada no meio de uma tarefa, devolve a barra do Plasma", ev("nativa(t1)") == 1, ev("nativa(t1)"))
# fotos para comparar com a referência, com QT_SCALE_FACTOR=4
if os.environ.get("FOTOS"):
    ev("mensagem(38,true)"); esp(300); v.resize(160, 64)
    for cor in ("false", "true"):
        ev(f"escuro = {cor}")
        for p, t in ((12, 700), (38, 700), (38, 3550), (62, 3680), (92, 3900)):
            ev(f"mensagem({p},true)"); esp(1300); ev("unidades.longDuration = 0"); esp(400); ev(f"(function(){{const m=mare(); m.nivel = {p/100}; m.onda = {t}*.0028; m.volta = {t % 3150}; m.brilho = {0.69 * min(1, max(0, (p / 100 - .16) / .09)) if t % 3150 < 1060 else 0}}})()"); esp(120)
            v.grabWindow().save(f"{T}/q-{'e' if cor == 'true' else 'c'}-{p}-{t}.png"); ev("unidades.longDuration = 200")
print(F); sys.exit(F[1] > 0)
