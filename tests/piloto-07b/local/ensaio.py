"""ensaio local da previsão. uso: sh tests/piloto-07b/local/rodar.sh"""
import sys
from PySide6.QtCore import QUrl, Qt, QLocale, qInstallMessageHandler
from PySide6.QtGui import QGuiApplication, QFont
from PySide6.QtQuick import QQuickView
from PySide6.QtQml import QQmlExpression
from PySide6.QtTest import QTest
T = sys.argv[1]; av = []; F = [0]; qInstallMessageHandler(lambda t, c, m: av.append(m)); QLocale.setDefault(QLocale("pt_BR"))
app = QGuiApplication([]); app.setFont(QFont("Inter", 10)); v = QQuickView(); v.engine().addImportPath(T + "/m"); v.setSource(QUrl.fromLocalFile(T + "/p/org.serraos.bandeja/contents/ui/cena.qml"))
for e in v.errors(): print(e.toString())
r = v.rootObject(); v.show(); v.requestActivate()
def esp(ms): QTest.qWait(ms)
def ev(c):
    x = QQmlExpression(v.engine().contextForObject(r) or v.rootContext(), r, c); k = x.evaluate()
    if x.hasError(): print("ERRO", c, x.error().toString()); return None
    k = k[0] if isinstance(k, tuple) else k; return k.toVariant() if hasattr(k, "toVariant") else k
def ok(n, c, *d): F[0] += not c; print("PASSOU" if c else "FALHOU", "·", n, "" if c else d)
def foto(n): esp(250); v.grabWindow().copy(0, 0, min(760, round(ev("painel.width")) + 40), round(ev("painel.height")) + 40).save(f"{T}/fotos/{n}.png")
def tecla(k, m=Qt.NoModifier): QTest.keyClick(v, k, m); esp(60)
def todos(cond, que): return ev(f"(function () {{ const l = []; (function f(i) {{ for (const x of i.children) if (x.visible) {{ if ({cond}) l.push({que}); f(x) }} }})(painel); return l }})()")
def textos(): return todos("x.lineCount !== undefined && x.text", "x.text")
def tem(t): return any(t in x for x in textos())
def por(c): ev(c); esp(80)
esp(400); print("medidas", ev("painel.width"), ev("painel.height"), textos())
for c in ("claro", "escuro"): ev(f"escuro = {str(c == 'escuro').lower()}"); foto(c)
ok("tudo junto: sete dias e três medições", tem("Hoje") and all(tem(x) for x in ("Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "934,60", "79", "5,3", "Sensação de 27 °C", "Vento 1,6 m/s", "São Paulo · SP", "Dados do Open-Meteo")))
b = todos("x.objectName === 'intervalo'", "[x.x / x.parent.width, (x.x + x.width) / x.parent.width]"); ok("uma escala só: 19 a 31", abs(b[1][0]) < 0.001 and abs(b[2][1] - 1) < 0.001 and abs(b[3][0] - 1 / 12) < 0.01 and abs(b[3][1] - 9 / 12) < 0.01, b)
por("falso.forecast = previsao({ temperature: 0, windchill: 0, windSpeed: 0, windGust: 0, humidity: 0 }, [dia(0, true, 'weather-snow', 'neve', 0, -4, 0), dia(1, false, 'weather-snow', 'neve', 0, -12, -3)])"); foto("zeros"); ok("zero é um valor", tem("0%") and tem("-12°") and tem("Sem vento") and tem("Sensação de 0 °C") and tem("0,0"), textos())
por("falso.forecast = previsao({ windchill: undefined, windGust: undefined, pressure: undefined }, semana.slice(0, 3).concat([dia(3, false, 'weather-storm', 'trovoada', undefined, 20, 28), dia(4, false, 'weather-clouds', 'nublado', 20, undefined, 28), dia(5, false, undefined, undefined, 3, undefined, undefined), dia(6, false, 'weather-rain', 'chuva', 80, 20, 28)]))"); foto("parcial"); t = textos(); ok("falta parcial: traço, e nunca 0%", "—" in t and "0%" not in t and not tem("Pressão") and not tem("Rajada") and not tem("Sensação") and tem("Algumas informações"), t); ok("sem um extremo, sem barra", len(todos("x.objectName === 'intervalo'", "1")) == 5)
por("falso.forecast = previsao({}, [dia(0, true, 'weather-clear', 'ensolarado', undefined, 20, 20), dia(1, false, 'weather-clear', 'ensolarado', undefined, 20, 20)])"); foto("igual"); ok("semana toda igual: sem barra e sem a coluna da chuva", not todos("x.objectName === 'intervalo'", "1") and not tem("Chuva"))
por("app.weatherPlaceInfo = 'São José do Vale do Rio Preto, São José do Vale do Rio Preto, Rio de Janeiro, Brasil||-22.15||-42.92'; falso.forecast = previsao({ dewpoint: 18.4, visibility: 9.7, pressureTendency: 'subindo', currentConditions: 'pancadas de chuva e neve fracas' }, semana, doisAvisos)"); foto("comprido"); ok("campos a mais e avisos", all(tem(x) for x in ("Ponto de orvalho", "Visibilidade", "Tendência", "alagamentos", "Mais informações")), textos())
por("texto = 15"); foto("comprido-150"); ok("nada cortado a 150%", not todos("x.truncated === true", "x.text"), todos("x.truncated === true", "x.text")); por("altoDaJanela = 0; painel.width = 432"); foto("bandeja-150"); ok("150% na largura da bandeja: nada cortado", not todos("x.truncated === true", "x.text")); por("altoDaJanela = 560"); foto("baixa-150")
tecla(Qt.Key_End); ok("End mostra o crédito", ev("painel.altura") > 560 and ev("painel.children.length") > 0 and todos("x.contentY !== undefined && x.contentHeight > 600", "x.contentY + x.height - x.contentHeight")[0] > -1); foto("baixa-fim"); tecla(Qt.Key_Home); tecla(Qt.Key_Tab); tecla(Qt.Key_Tab); ok("o Tab traz o crédito à vista", todos("x.activeFocus && x.texto !== undefined", "[x.texto, x.mapToItem(painel, 0, x.height).y <= painel.height]")[-1] == ["Dados do Open-Meteo", True], todos("x.activeFocus", "String(x)"))
por("altoDaJanela = 0; texto = 10; app.weatherPlaceInfo = 'São Paulo, São Paulo, Brasil||-23.5475||-46.63611'; falso.forecast = previsao(); painel.width = 300"); foto("estreita"); ok("estreita: nada cortado", not todos("x.truncated === true", "x.text")); por("painel.width = 432")
por("falso.status = 1; falso.forecast = null"); ok("buscando de novo: o que havia fica", tem("24") and not tem("Não foi possível")); por("falso.status = 0"); foto("sem-rede"); ok("a tentativa falhou: a leitura anterior, com o aviso", tem("24") and tem("Não foi possível atualizar"), textos())
por("falso.forecast = previsao({ temperature: 19 })"); ok("recuperou", tem("19") and not tem("Não foi possível"))
por("falso.forecast = previsao({ observationTimestamp: new Date(Date.now() - 3 * 3600000) }); falso.forecast = null"); foto("sem-dados"); ok("velha demais: indisponível, sem número", tem("Previsão indisponível") and not tem("°"), textos())
por("falso.forecast = previsao(); app.weatherPlaceInfo = 'San José, San José, Costa Rica||9.9||-84'; falso.forecast = null"); ok("outra cidade sem resposta: nada da anterior", tem("Ainda não há dados de San José") and not tem("24"), textos()); por("falso.status = 1"); foto("buscando"); ok("buscando", tem("Buscando"))
por("app.weatherPlaceInfo = ''; falso.status = 2"); foto("sem-cidade"); [tecla(Qt.Key_Tab) for _ in range(3) if not todos("x.activeFocus && x.texto === 'Definir local…'", "1")]; tecla(Qt.Key_Return); ok("sem cidade: o botão nativo de configurar", tem("Definir local") and ev("pediuConfigurar") == 1)
av = [x for x in dict.fromkeys(av) if "propagateSizeHints" not in x]; ok("nenhum aviso do QML", not av, "\n   ".join(av[:25])); print(F[0], "falhas")
