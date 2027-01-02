"""ensaio local dos trajes, sem VM. uso: sh tests/piloto-04/local/rodar.sh"""
import sys, os
T = sys.argv[1]; os.environ["QML_IMPORT_PATH"] = T
from PySide6.QtCore import QObject, Property, Signal, QUrl; from PySide6.QtGui import QColor, QFont; from PySide6.QtQuick import QQuickView, QQuickItem; from PySide6.QtWidgets import QApplication; from PySide6.QtTest import QTest; from PySide6.QtQml import QmlElement, QmlAttached, QQmlExpression, qmlContext, qmlRegisterType, QmlUncreatable
QML_IMPORT_NAME = "org.kde.kirigami"; QML_IMPORT_MAJOR_VERSION = 1
class ThemeA(QObject):
    m = Signal()
    @Property(QColor, constant=True)
    def backgroundColor(s): return QColor("#26333f" if os.environ.get("ESCURO") else "#eff0f1")
    @Property(QFont, constant=True)
    def defaultFont(s): f = QFont("Inter"); f.setPointSize(int(os.environ.get("PT", 10))); return f
@QmlElement
@QmlAttached(ThemeA)
class Theme(QObject):
    @staticmethod
    def qmlAttachedProperties(self, o): return ThemeA(o)
class CU(QObject): pass
a = QApplication(sys.argv[:1]); v = QQuickView(); v.engine().addImportPath(T); av = []
v.engine().warnings.connect(lambda l: [av.append(e.toString()) for e in l])
v.rootContext().setContextProperty("ESC", bool(os.environ.get("ESCURO"))); v.setSource(QUrl.fromLocalFile(T + "/cena.qml")); [print(e.toString()) for e in v.errors()]
r = v.rootObject(); v.show(); esp = QTest.qWait; F = [0, 0]
def ev(js):
    q = QQmlExpression(qmlContext(r), r, js); x = q.evaluate(); x = x[0] if isinstance(x, tuple) else x
    if q.hasError(): print("ERRO", js, q.error().toString())
    return x.toVariant() if hasattr(x, "toVariant") else x
def ok(n, c, x=""): F[0 if c else 1] += 1; print("OK    " if c else "FALHOU", n, "·", x)
esp(400); ev("lista2.model.append({Section: 'B', n: 'z'})"); esp(200); ev("lista2.model.remove(2)"); esp(200); antes = ev("foto(painel, '')")
for q in ("org.kde.plasma.volume", "org.kde.plasma.bluetooth"):
    ev(f"ligar('{q}')"); esp(500); n = ev("conta(painel)"); print(q, "trajes", n, "passadas", ev("roupa.passadas")); v.grabWindow().save(f"{T}/{q.split('.')[-1]}.png"); ok("veste os controles", n >= 25, n)
    if "bluetooth" in q: ok("a chave vai para a direita e ocupa a linha", ev("chave.width") > 350 and ev("chave.indicator.opacity") == 0, (ev("chave.width"),))
    ok("peça que não é reconhecida fica nativa e à vista", ev("estranha.background.opacity") == 1 and ev("conta(estranha)") == 0); ok("o que é nosso não recebe clique, foco nem nome", ev("(function f(i){ return (i.objectName === 'serraos-traje' && (i.enabled || i.activeFocusOnTab)) || [...i.children].some(f) })(painel)") is False)
    p0 = ev("roupa.passadas"); esp(1000); ok("em repouso, nenhuma passada a mais", ev("roupa.passadas") == p0)
    ev("lista2.model.append({Section: 'B', n: 'z'})"); esp(300); ok("item novo é vestido", ev("conta(lista2.itemAtIndex(2))") >= 2, ev("conta(lista2.itemAtIndex(2))")); ev("lista2.model.remove(2)"); esp(200)
    ev("desligar()"); esp(300); d = ev("foto(painel, '')"); A, D = antes.split("\n"), d.split("\n"); dif = [(x, y) for x, y in zip(A, D) if x != y]; ok("ao desligar, tudo volta ao que era", not dif and len(A) == len(D) and ev("conta(painel)") == 0, (dif[:6], len(A), len(D), ev("conta(painel)")))
av = [x for x in dict.fromkeys(av)]; ok("nenhum aviso do QML", not av, "\n   ".join(av[:25])); print(F)
