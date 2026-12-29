import sys,os
os.environ['QT_QPA_PLATFORM']='offscreen'; os.environ['QML_IMPORT_PATH']='/tmp/i/m'; os.environ.setdefault('QT_QUICK_BACKEND','software'); os.environ['QT_LOGGING_RULES']='serraos.indicadores.debug=false'
from PySide6.QtQuick import QQuickView; from PySide6.QtWidgets import QApplication; from PySide6.QtCore import QUrl,QObject,Signal,Slot,Property,QTimer; from PySide6.QtTest import QTest
from PySide6.QtQml import QQmlExpression,qmlContext
class Ap(QObject):
    v=Signal(); m=Signal()
    def __init__(s,vol,mu=False): super().__init__(); s._v=vol; s._m=mu
    volume=Property(float,lambda s:s._v,notify=v); muted=Property(bool,lambda s:s._m,notify=m)
    def sv(s,x):
        if x!=s._v: s._v=x; s.v.emit()
    def sm(s,x):
        if x!=s._m: s._m=x; s.m.emit()
N=65536; pc=lambda p: round(N*p/100)
class Osd(QObject):
    """osd.cpp do 6.8.4: a mesma ordem de escrita, sinal e exibição"""
    osdProgress=Signal(str,int,int,str); osdText=Signal(str,str)
    def __init__(s): super().__init__(); s.w=None; s.on=True; s.t=QTimer(s); s.t.setSingleShot(True); s.t.timeout.connect(s.hide); s.br={}
    def init(s):
        if not s.on: return False
        if not s.w: s.w=r.property('win') if ev('nascer(), true') else None; s.w=r.property('win')
        return True
    def showProgress(s,ic,p,mx,extra=''):
        if not s.init(): return
        val=max(0,min(p,mx))
        for k,x in (('osdMaxValue',mx),('osdValue',val),('osdAdditionalText',extra),('showingProgress',True),('icon',ic)): s.w.setProperty(k,x)
        s.osdProgress.emit(ic,val,mx,extra); s.show()
    def showText(s,ic,t):
        if not s.init(): return
        for k,x in (('showingProgress',False),('osdValue',t),('icon',ic)): s.w.setProperty(k,x)
        s.osdText.emit(ic,t); s.show()
    def show(s): s.w.setProperty('visible',True); s.t.start(1800)
    def hide(s):
        if s.w: s.t.stop(); s.w.setProperty('visible',False); s.w.setProperty('osdValue',0); s.br={}
    def volume(s,p,mx=100):
        if p<=0: return s.showText('audio-volume-muted','Sem áudio')
        s.showProgress('audio-volume-'+('low' if p<=25 else 'medium' if p<=75 else 'high' if p<=100 else 'high-warning' if p<=125 else 'high-danger'),p,mx)
    def mic(s,p):
        if p<=0: return s.showText('microphone-sensitivity-muted','Sem som')
        s.showProgress('microphone-sensitivity-'+('low' if p<=25 else 'medium' if p<=75 else 'high'),p,100)
    def brilho(s,p,i='DP-1',rot='Dell S2721DGF',um=True):
        s.br[i]=(rot,p)
        if len(s.br)==1: s.showProgress('video-display-brightness',p,100,'' if um else rot)
        else: s.showText('video-display-brightness','\n'.join(f'{a}: {b}%' for a,b in s.br.values()))
a=QApplication(sys.argv); v=QQuickView(); v.engine().addImportPath('/tmp/i/m'); S,M,O=Ap(pc(40)),Ap(pc(80)),Osd(); C=v.rootContext()
for k,o in (('pyS',S),('pyM',M),('pyO',O)): C.setContextProperty(k,o)
v.setSource(QUrl.fromLocalFile('/tmp/i/cena.qml'))
for e in v.errors(): print(e.toString())
r=v.rootObject()
def ev(js):
    q=QQmlExpression(qmlContext(r),r,js); x=q.evaluate()
    if q.hasError(): print('ERRO',q.error().toString())
    return x[0] if isinstance(x,tuple) else x
esp=QTest.qWait; F=[0,0]
def ok(n,c,x=''): F[0 if c else 1]+=1; print('OK  ' if c else 'FALHOU',n,'·',x)
lp=lambda: ev('limpar()')
class Kded:
    """audioshortcutsservice.cpp: pede ao servidor de som e avisa; o estado chega aqui `atraso` ms depois (ou antes, se negativo)"""
    def __init__(s,lat=8): s.v={S:40,M:80}; s.m={S:False,M:False}; s.mx=100; s.lat=lat
    def est(s,o,**k):
        for q,x in k.items(): (s.v if q=='v' else s.m)[o]=x
        def f():
            if 'm' in k: o.sm(k['m'])
            if 'v' in k: o.sv(pc(k['v']))
        f() if s.lat<=0 else QTimer.singleShot(s.lat,f)
    def av(s,o,p): O.volume(p,s.mx) if o is S else O.mic(p)
    def tecla(s,o,d):
        n=max(0,min(s.mx,s.v[o]+d)); s.est(o,m=n==0,v=n); s.av(o,n)
    def mudo(s,o,bruto=False):
        if not s.m[o]: s.est(o,m=True); s.av(o,0)
        else: s.est(o,m=False); s.av(o,pc(s.v[o]) if bruto else s.v[o])
    def central(s,o,n): s.est(o,v=n); QTimer.singleShot(max(1,s.lat+3),lambda: s.av(o,n))
esp(350)
def rodada(lat):
    k=Kded(lat); S.sm(False); S.sv(pc(40)); M.sm(False); M.sv(pc(80)); esp(500); O.hide(); lp(); T=f'[estado {"antes" if lat<=0 else str(lat)+" ms depois"}] '
    k.tecla(S,5); esp(250); x=lp(); ok(T+'tecla +5',x.split(' > ')[-1]=='som:som1:45%' and set(x.split(' > '))<={'som:som1:45%'},x)
    k.mudo(S); esp(250); x=lp(); ok(T+'mudo guarda o nível',set(x.split(' > '))=={'som:mudo:Mudo(45)'},x)
    esp(500); k.mudo(S); esp(250); x=lp(); ok(T+'reativar',set(x.split(' > '))=={'som:som1:45%'},x)
    esp(500); k.mudo(S); esp(500); lp(); k.tecla(S,5); esp(250); x=lp(); ok(T+'subir estando mudo reativa',x.split(' > ')[-1]=='som:som1:50%' and 'Mudo' not in x.split(' > ')[-1],x)
    for _ in range(12): k.tecla(S,5); esp(33)
    esp(250); x=lp().split(' > '); n=[int(y.split(':')[2].strip('%')) for y in x]; ok(T+'segurar a tecla: só sobe',n==sorted(n) and n[-1]==100,x)
    esp(450); k.mudo(S); k_=lp(); esp(450); lp(); k.central(S,30); esp(300); x=lp(); ok(T+'ajuste sem reativar: segue mudo, nível novo',x.split(' > ')[-1]=='som:mudo:Mudo(30)',x)
    k.est(S,m=False); esp(500); k.est(S,v=5); esp(300); lp(); O.hide(); lp(); k.central(S,0); esp(300); x=lp(); ok(T+'zero sem mudo',x.split(' > ')[-1]=='som:som0:0%',x)
    k.est(S,v=5); esp(300); lp(); k.tecla(S,-5); esp(300); x=lp(); ok(T+'tecla até zero: o Plasma também silencia',x.split(' > ')[-1]=='som:mudo:Mudo(0)',x)
    k.tecla(S,30); esp(300); lp()
    k.tecla(M,-5); esp(250); x=lp(); ok(T+'microfone −5',set(x.split(' > '))=={'mic:mic:75%'},x)
    esp(450); k.mudo(M); esp(250); x=lp(); ok(T+'microfone silenciado',set(x.split(' > '))=={'mic:micMudo:Microfone silenciado'},x)
    esp(450); k.mudo(M); esp(250); x=lp(); ok(T+'microfone ativado',set(x.split(' > '))=={'mic:mic:Microfone ativado'},x)
    esp(450); k.mudo(M); esp(450); lp(); k.tecla(M,5); esp(250); x=lp(); ok(T+'subir o microfone mudo: nível',x.split(' > ')[-1]=='mic:mic:80%',x)
    for f in (lambda:k.mudo(S),lambda:k.mudo(S),lambda:k.mudo(S)): f(); esp(20)
    esp(300); x=lp(); ok(T+'mudo três vezes rápido',x.split(' > ')[-1]=='som:mudo:Mudo(30)',x); k.mudo(S); esp(500); lp()
    # troca rápida entre os três
    for f in (lambda:k.tecla(S,5),lambda:O.brilho(60),lambda:k.mudo(M),lambda:k.tecla(S,5),lambda:k.mudo(M),lambda:O.brilho(65),lambda:k.mudo(S),lambda:O.brilho(70)): f(); esp(12)
    f=ev('lig.leitura.atual.tipo+lig.leitura.atual.numero+lig.leitura.atual.apagado+lig.leitura.atual.alerta+lig.leitura.atual.rotulo'); esp(400); x=lp(); ok(T+'volume, brilho e microfone alternados: termina no último, sem resto',x.split(' > ')[-1]=='brilho:brilho:70%' and f=='brilho70%false0',f+' | '+x)
    seq=[y.split(':')[0] for y in x.split(' > ')]; blocos=[seq[0]]
    for y in seq: 
        if y!=blocos[-1]: blocos.append(y)
    ok(T+'nenhum tipo reaparece depois de trocado',blocos==['som','brilho','mic','som','mic','brilho','som','brilho'],blocos); k.mudo(S); esp(500); O.hide(); lp()
for lat in (8,0,60): rodada(lat)
# acima de 100
S.sm(False); S.sv(pc(95)); esp(500); k=Kded(8); k.v[S]=95; k.mx=150; lp(); O.hide(); lp()
for _ in range(8): k.tecla(S,5); esp(200)
x=lp(); ok('até 135 com o limite de 150: avisos nas mesmas faixas','100%' in x and '105%!1' in x and '125%!1' in x and '130%!2' in x and x.endswith('135%!2'),x); ok('a barra usa o limite do Plasma',ev('lig.leitura.atual.maximo')==150)
k.mudo(S); esp(300); x=lp(); ok('mudo acima de 100',x.endswith('Mudo(135)'),x); esp(450); k.mudo(S); esp(300); x=lp(); ok('reativar acima de 100',x.endswith('som2:135%!2'),x)
S.sv(pc(120)); k.mx=100; k.v[S]=120; esp(500); lp(); O.volume(120,100); esp(300); x=lp(); ok('120% com o limite de 100: mostra o real',x.endswith('120%!1') and '100%' not in x,x)
# troca de aparelho
S2=Ap(pc(70),True); ev('0'); O.showText('audio-headphones','Fone de Fernando'); esp(20); x=lp(); ok('troca de saída: mensagem nativa',x.endswith('outro:[audio-headphones]:Fone de Fernando'),x)
O.showText('audio-volume-muted','Caixa da sala'); esp(200); x=lp(); ok('nome de aparelho com ícone de mudo não vira “Mudo”',x=='outro:[audio-volume-muted]:Caixa da sala',x)
S.sm(False); S.sv(pc(40)); esp(500); lp(); O.volume(0); esp(300); x=lp(); ok('zero que o estado não explica: volta ao texto do Plasma',x.endswith(':Sem áudio'),x)
# outros
k9=Kded(60); M.sm(False); esp(500); k9.v[M]=80; M.sv(pc(80)); esp(500); O.hide(); lp(); k9.mudo(M); esp(20); k9.mudo(M); esp(400); x=lp(); ok('microfone: silenciar e reativar antes de o estado chegar',x.endswith('mic:mic:Microfone ativado') and '%' not in x,x)
for n,f,q in (('teclado',lambda:O.showText('keyboard-layout','Português (Brasil)'),'outro:[keyboard-layout]:Português (Brasil)'),('energia',lambda:O.showText('battery-profile-performance','Modo de desempenho'),'outro:[battery-profile-performance]:Modo de desempenho'),
    ('brilho do teclado',lambda:O.showProgress('input-keyboard-brightness',50,100),'outro:[input-keyboard-brightness]:50%'),('tocador',lambda:O.showProgress('elisa',35,100,'Elisa'),'outro:[elisa]:35%'),('microfone com nome',lambda:O.showText('microphone-sensitivity-muted','Webcam: Mudo'),'outro:[microphone-sensitivity-muted]:Webcam: Mudo'),('sem ícone',lambda:O.showText('','Área de trabalho 2'),'outro:[]:Área de trabalho 2')): f(); esp(60); x=lp(); ok('outros · '+n,x==q,x)
O.hide(); lp(); O.brilho(50); esp(30); O.brilho(80,'DP-2','LG'); esp(60); x=lp(); ok('dois monitores: texto por monitor, sem percentual único',x.endswith('brilho:brilho:Dell S2721DGF: 50%\nLG: 80%') ,x); h2=ev('win.height'); O.hide(); O.brilho(50,um=False); esp(40); ok('um monitor com nome',ev('lig.leitura.atual.rotulo')=='Dell S2721DGF'); ok('altura volta',ev('win.height')==46 and h2>46,(h2,ev('win.height')))
# janela
ok('uma janela só',ev('nasceram')==1); O.hide(); esp(20); ok('some e fica vazio',ev('lig.leitura.atual.forma')=='nada' and not ev('win.visible')); O.volume(45); ok('reaparece já no valor',ev('lig.leitura.atual.numero')=='45%' and ev('win.width')==296 and ev('win.height')==46,(ev('win.width'),ev('win.height')))
O.hide(); O.on=False; lp(); k.tecla(S,-5); esp(200); ok('preferência de ocultar: nada aparece',not ev('win.visible') and lp()==''); O.on=True
# retirar e pôr de volta
O.volume(45); ev('(carregada=false,1)'); esp(50); ok('retirar: conteúdo e fundo nativos',ev('win.mainItem.objectName')=='OsdItem' and ev('win.contentItem.children.length')==2 and ev('win.contentItem.children[0].opacity')==1 and ev('win.width')==286 and ev('win.height')==56,(ev('win.contentItem.children.length'),ev('win.width'),ev('win.height'))); O.volume(50); esp(200); O.hide()
ev('(carregada=true,1)'); esp(300); lp(); O.volume(55); esp(30); ok('pôr de volta com a janela já criada',lp().startswith('som:som1:55%') and ev('win.mainItem.objectName')!='OsdItem')
O.hide(); M.sv(pc(80)); M.sm(True); esp(700); lp(); O.mic(80); esp(60); x1=lp(); esp(300); x2=lp(); ok('a tecla diz “80%” e o microfone continua silenciado: corrige em seguida',x1.endswith('Microfone ativado') and x2.endswith('Microfone silenciado'),(x1,x2)); M.sm(False); esp(300)
O.hide(); esp(300); lp(); ev('(usar=false,1)'); esp(30); O.volume(60); esp(300); ok('quem prefere o do Plasma: nativo na hora, sem nenhuma linha nossa',ev('win.mainItem.objectName')=='OsdItem' and lp() in ('','-') and ev('win.contentItem.children.length')==2)
O.hide(); ev('(usar=true,1)'); esp(30); O.volume(65); esp(30); ok('e de volta ao do SerraOS, sem reiniciar',lp().endswith('som:som1:65%') and ev('win.mainItem.objectName')!='OsdItem'); O.hide()
print(F)
# fotos
import itertools
os.makedirs('/tmp/i/f',exist_ok=True)
def foto(n): esp(260); r.property('win').grabWindow().save(f'/tmp/i/f/{n}.png')
for tema,fundo,papel in (('escuro','#26333F','#5d7078'),('claro','#F0F4F7','#c3cfd2')):
    ev(f'(tema.backgroundColor="{fundo}",papel="{papel}",1)')
    for e,pt in ((1,10),(1.5,15)):
        ev(f'(tema.defaultFont=Qt.font({{family:"Inter",pointSize:{pt}}}),1)'); s=f'{tema}-{e}-'; k=Kded(5); S.sm(False); S.sv(pc(40)); M.sm(False); M.sv(pc(80)); esp(500)
        k.tecla(S,5); foto(s+'vol45'); k.v[S]=95; k.tecla(S,5); foto(s+'vol100'); k.v[S]=45; k.est(S,v=45); esp(450); k.mudo(S); foto(s+'mudo'); esp(450); k.mudo(S); esp(450); k.central(S,0); foto(s+'zero'); O.brilho(70); foto(s+'brilho'); O.hide(); O.brilho(70,um=False); foto(s+'brilho-nome'); O.brilho(35,'DP-2','LG UltraGear'); foto(s+'brilho-2'); O.hide()
        k.tecla(M,-5); foto(s+'mic75'); esp(450); k.mudo(M); foto(s+'micmudo'); esp(450); k.mudo(M); foto(s+'micativo'); S.sv(pc(120)); k.v[S]=110; k.mx=150; k.tecla(S,5); foto(s+'vol115'); k.v[S]=130; k.tecla(S,5); foto(s+'vol135'); O.showText('keyboard-layout','Português (Brasil)'); foto(s+'teclado')
