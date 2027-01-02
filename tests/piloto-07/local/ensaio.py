"""ensaio local do painel do Tempo. uso: sh tests/piloto-07/local/rodar.sh"""
import sys
from PySide6.QtCore import QUrl, Qt, QPoint
from PySide6.QtGui import QGuiApplication, QFont
from PySide6.QtQuick import QQuickView
from PySide6.QtQml import QQmlExpression
from PySide6.QtTest import QTest
from PySide6.QtCore import qInstallMessageHandler
T = sys.argv[1]; av = []; F = [0]
qInstallMessageHandler(lambda t, c, m: av.append(m))
app = QGuiApplication([]); app.setFont(QFont("Inter", 10)); v = QQuickView(); v.engine().addImportPath(T); v.setSource(QUrl.fromLocalFile(T + "/cena.qml"))
for e in v.errors(): print(e.toString())
r = v.rootObject(); v.show(); v.requestActivate()
def esp(ms): QTest.qWait(ms)
def ev(c):
    x = QQmlExpression(v.engine().contextForObject(r) or v.rootContext(), r, c); k = x.evaluate()
    if x.hasError(): print("ERRO", c, x.error().toString()); return None
    k = k[0] if isinstance(k, tuple) else k; return k.toVariant() if hasattr(k, "toVariant") else k
def ok(n, c, *d):
    F[0] += not c; print("PASSOU" if c else "FALHOU", "·", n, "" if c else d)
def foto(n): esp(250); v.grabWindow().copy(0, 0, round(ev("painel.width")) + 40, round(ev("painel.height")) + 40).save(f"{T}/fotos/{n}.png")
def tecla(k, m=Qt.NoModifier): QTest.keyClick(v, k, m); esp(60)
def um(cond): return f"(function f(i) {{ for (const x of i.children) {{ if (x.visible && ({cond})) return x; const r = f(x); if (r) return r }} return null }})(painel)"
def texto(t): return ev(um(f"x.text !== undefined && String(x.text).indexOf('{t}') >= 0") + " !== null")
esp(300); ev("painel.abrir(false)"); esp(200)
print("medidas", ev("painel.width"), ev("painel.height"))
for c in ("escuro", "claro"):
    ev(f"escuro = {str(c == 'escuro').lower()}"); foto(c + "-horas")
    ev("falso.prox = []; falso.mudou()"); foto(c + "-so-agora"); ok(c + ": sem horas, sem faixa", not texto("Agora"))
    ev("falso.atrasado = true; falso.semRede = true; falso.mudou()"); foto(c + "-sem-rede"); ok(c + ": sem rede, avisa", texto("Sem conexão"))
    ev("falso.atrasado = false; falso.semRede = false; falso.prox = [1,2,3,4].map((n) => ({hora: (19 + n) + 'h', temperatura: 24 - n, icone: ['weather-clouds-night', 'weather-overcast', 'weather-showers-scattered', 'weather-storm'][n - 1], condicao: 'x'})); falso.mudou()")
ev("escuro = true; falso.estado = 3; falso.mudou()"); foto("velha"); ok("leitura velha: diz de quando é, sem número grande", texto("Última leitura às") and texto("indisponível"))
ev("falso.atualizado = new Date(Date.now() - 86400000); falso.mudou()"); esp(100); ok("de outro dia", texto("ontem às"))
ev("falso.atualizado = new Date(Date.now() - 3*86400000); falso.mudou()"); esp(100); ok("de dias antes: com a data", texto("Última leitura em "))
ev("falso.temperatura = undefined; falso.semRede = true; falso.mudou()"); foto("sem-dados"); ok("sem dados: nenhum zero", texto("Ainda não há dados") and not texto("0°"))
ev("falso.estado = 1; falso.semRede = false; falso.mudou()"); foto("carregando")
ev("painel.lugar = ''; falso.estado = 0; falso.mudou()"); foto("sem-cidade"); ok("sem cidade: oferece", texto("Escolher local"))
ev("painel.lugar = 'São Paulo, São Paulo, Brasil||-23.5475||-46.63611'; falso.estado = 2; falso.temperatura = 24; falso.atualizado = new Date(); falso.mudou(); painel.abrir(false)"); esp(200)
anel = um("x.border !== undefined && x.border.width === 2 && x.parent.nome !== undefined") + " !== null"
ok("aberto pelo mouse: sem anel", not ev(anel)); tecla(Qt.Key_Tab); ok("com o Tab: aparece", ev(anel)); foto("anel")
tecla(Qt.Key_Return); ok("Enter abre a busca, com o campo em foco", ev("painel.escolhendo && Window.activeFocusItem.maximumLength === 80")); foto("busca")
[QTest.keyClick(v, k) for k in "sao jose"]; tecla(Qt.Key_Return); ok("Enter busca", ev("buscou") == "sao jose" and ev("painel.buscando"), ev("buscou"))
ev("falso.locais([], true)"); esp(80); ok("busca sem resposta", texto("Não foi possível buscar")); ev("painel.buscar(); falso.locais([], false)"); esp(80); ok("busca sem achado", texto("Nenhuma cidade"))
ev("painel.buscar(); falso.locais([['São José do Vale do Rio Preto, São José do Vale do Rio Preto, Rio de Janeiro, Brasil', -22.15, -42.92], ['São Paulo, São Paulo, São Paulo, Brasil', -23.5475, -46.6361], ['São José dos Campos, São José dos Campos, São Paulo, Brasil', -23.18, -45.88], ['San José, San José, Costa Rica', 9.93, -84.08], ['Medellín, Medellín, Antioquia, Colômbia', 6.25, -75.56]].map((x) => ({ nome: x[0], lugar: x.join('||') })), false)"); foto("achados"); ok("resultados com a sigla do estado", texto("São José do Vale do Rio Preto · RJ") and texto("Medellín · Colômbia"))
tecla(Qt.Key_Down); tecla(Qt.Key_Down); foto("achados-teclado"); tecla(Qt.Key_Escape); ok("Esc volta sem trocar nem fechar", ev("!painel.escolhendo && pedidos.length === 0 && motivo === ''")); tecla(Qt.Key_Escape); ok("o segundo Esc fecha", ev("motivo") == "Esc")
ev("painel.abrirBusca(); painel.buscando = true; falso.locais([{nome: 'São José do Vale do Rio Preto, São José do Vale do Rio Preto, Rio de Janeiro, Brasil', lugar: 'São José do Vale do Rio Preto, São José do Vale do Rio Preto, Rio de Janeiro, Brasil||-22.15||-42.92'}], false)"); esp(80); tecla(Qt.Key_Down); tecla(Qt.Key_Return); ok("Enter escolhe", ev("pedidos.length === 1 && !painel.escolhendo"), ev("pedidos.length"))
ev("falso.condicao = 'pancadas de chuva e neve fracas'; falso.icone = 'weather-storm'; falso.mudou()"); foto("comprido"); ev("escuro = false; painel.escala = 1.5"); foto("comprido-150"); ev("escuro = true"); foto("150")
ok("nada cortado a 150%", ev(um("x.truncated === true") + " === null"))
av = [x for x in dict.fromkeys(av) if "propagateSizeHints" not in x]; ok("nenhum aviso do QML", not av, "\n   ".join(av[:20])); print(F[0], "falhas")
