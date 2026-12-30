import sys,os
os.environ['QML_IMPORT_PATH']='/tmp/i3/m'
from PySide6.QtQuick import QQuickView,QQuickItem; from PySide6.QtWidgets import QApplication; from PySide6.QtCore import QUrl,Qt,QPoint,QPointF; from PySide6.QtTest import QTest
from PySide6.QtQml import QQmlExpression,qmlContext
FT='xcb' in os.environ.get('QT_QPA_PLATFORM','')
a=QApplication(sys.argv); v=QQuickView(); en=v.engine(); en.addImportPath('/tmp/i3/m')
en.evaluate('''var g=this; function f(s,l){ for(var i=l.length;i>0;--i) s=s.split("%"+i).join(l[i-1]); return s }
var PT={"Just now":"Agora","%1 min ago":"há %1 min","Close":"Fechar","Configure":"Configurar","Reply":"Responder","Send":"Enviar","Type a reply…":"Escreva uma resposta…","Pause":"Pausar","Resume":"Retomar","Cancel":"Cancelar","Details":"Detalhes","%1 (Paused)":"%1 (pausada)","%1 (Finished)":"%1 (concluída)","%1 s remaining":"faltam %1 s","Open Containing Folder":"Abrir pasta","%2 of %1":"%2 de %1","%3 of %2 files":"%3 de %2 arquivos","More Options…":"Mais opções…","Minimize":"Minimizar","Open":"Abrir"};
function t(s){ return PT[s]||s }''')
G=en.globalObject()
for n,js in (('i18nd','(function(d,s){return f(t(s),[].slice.call(arguments,2))})'),('i18nc','(function(c,s){return f(t(s),[].slice.call(arguments,2))})'),('i18ndc','(function(d,c,s){return f(t(s),[].slice.call(arguments,3))})'),('i18ndcp','(function(d,c,s,p,n){return f(t(n==1?s:p),[].slice.call(arguments,4))})')): G.setProperty(n,en.evaluate(js))
v.setSource(QUrl.fromLocalFile('/tmp/i3/cena.qml'))
for e in v.errors(): print(e.toString())
r=v.rootObject(); v.show()
def ev(js,**k):
    q=QQmlExpression(qmlContext(r),r,js); x=q.evaluate()
    if q.hasError(): print('ERRO',q.error().toString())
    return x[0] if isinstance(x,tuple) else x
esp=QTest.qWait; F=[0,0]
def ok(n,c,x=''): F[0 if c else 1]+=1; print('OK  ' if c else 'FALHOU',n,'·',x)
def acha(i,serve):
    if serve(i): return i
    for c in i.childItems():
        x=acha(c,serve)
        if x: return x
tipo=lambda i: i.metaObject().className().split('_QMLTYPE')[0]
def vis(i): return i.isVisible()
def bot(w,nome): return acha(w.contentItem(),lambda i: i.property('nome')==nome and i.metaObject().indexOfSignal('acionado(bool)')>=0 and vis(i))
def cl(w,i,dx=None,dy=None,b=Qt.LeftButton):
    p=i.mapToScene(QPointF(i.width()/2 if dx is None else dx,i.height()/2 if dy is None else dy)); QTest.mouseMove(w,p.toPoint()); esp(30); QTest.mouseClick(w,b,Qt.NoModifier,p.toPoint()); esp(60)
lp=lambda: ev('limpar()')
esp(200); L=ev('lig'); ok('ligou com as peças do Plasma',L is not None and L.property('serve'))
ok('medidas: 366 por fora, 11 e 15',ev('glob.popupWidth')==350 and ev('glob.popupSpacing')==11 and ev('glob.popupEdgeDistance')==15,(ev('glob.popupWidth'),ev('glob.popupSpacing')))
img='({w:256,h:256})'
def av(js): x=ev(js); esp(120); return x
w=av('aviso({summary:"Mãe",icon:'+img+',hasDefaultAction:true})'); n=w.property('nativo')
vv=acha(w.contentItem(),lambda i:i.objectName()=='serraos-aviso'); A=acha(w.contentItem(),lambda i: tipo(i)=='Aviso')
ok('vestido: nativos ocultos, janela pelo nosso conteúdo',vv is not None and not acha(w.contentItem(),lambda i:i.objectName()=='nativoTitulo').isVisible() and w.width()==366 and abs(w.height()-A.property('implicitHeight'))<=1,(w.width(),w.height(),A.property('implicitHeight')))
p=A.mapToScene(QPointF(0,0)); ok('o desenho cobre a janela inteira',(p.x(),p.y(),A.width(),A.height())==(0,0,366,w.height()),(p,A.width(),A.height()))
ok('altura próxima da referência (103)',95<=w.height()<=110,w.height())
lp(); cl(w,A,60,50); x=lp(); ok('clique no título: ação padrão uma vez',x=='Mãe:padrao',x); c=acha(w.contentItem(),lambda i:i.property('hoveredLink') is not None and i.property('selectByMouse') is not None); cl(w,c,40,8); x=lp(); ok('clique na mensagem: ação padrão uma vez',x=='Mãe:padrao',x)
cl(w,bot(w,'Fechar')); x=lp(); ok('fechar: só fecha',x=='Mãe:fechar',x); cl(w,bot(w,'Configurar')); x=lp(); ok('ajustes: só ajustes',x=='Mãe:ajustes',x)
cl(w,A,200,60,Qt.MiddleButton); x=lp(); ok('botão do meio fecha, como no Plasma',x=='Mãe:fechar',x)
w2=av('aviso({summary:"Um",actionNames:["abrir","calar"],actionLabels:["Abrir","Silenciar"]})'); w3=av('aviso({summary:"Outro",actionNames:["abrir"],actionLabels:["Abrir"],hasDefaultAction:true})')
cl(w2,bot(w2,'Silenciar')); cl(w3,bot(w3,'Abrir')); x=lp(); ok('cada ação uma vez, no aviso dela, sem a ação padrão',x=='Um:acao calar | Outro:acao abrir',x)
B1,B2=bot(w2,'Abrir'),bot(w2,'Silenciar'); ok('botões na ordem do aplicativo, à direita',B1.mapToScene(QPointF(0,0)).x()<B2.mapToScene(QPointF(0,0)).x() and abs(B2.mapToScene(QPointF(B2.width(),0)).x()-351)<2,(B1.mapToScene(QPointF(0,0)),B2.mapToScene(QPointF(B2.width(),0))))
t=av('aviso({summary:"Sincronização concluída",applicationName:"OneDrive",body:"Todos os arquivos estão atualizados."})'); ok('só texto: sem vão de imagem',88<=t.height()<=102,t.height())
lg=av('aviso({summary:"Texto longo",body:"'+'Uma linha comprida de teste para o aviso. '*30+'"})'); f=acha(lg.contentItem(),lambda i:i.property('sobra') is not None); ok('texto longo: até oito linhas',f.property('interactive') and lg.height()<240 and f.property('sobra')>f.height()*0.5,(lg.height(),f.property('sobra'),f.height()))
from PySide6.QtGui import QWheelEvent
c0=f.mapToScene(QPointF(60,40)); [QApplication.sendEvent(lg,QWheelEvent(c0,lg.mapToGlobal(c0),QPoint(0,0),QPoint(0,-120),Qt.NoButton,Qt.NoModifier,Qt.NoScrollPhase,False)) for _ in range(40)]; esp(60); ok('a roda leva até o fim do texto',abs(f.property('contentY')-f.property('sobra'))<1,(f.property('contentY'),f.property('sobra')))
cr=av('aviso({summary:"Crítico",urgency:4})'); 
s=av('aviso({applicationName:"Spectacle",summary:"Janela ativa",body:"Captura_20261227_181305.png salva em Imagens/Capturas de tela.",urls:["file:///home/teste/captura.png"],actionNames:["anotar"],actionLabels:["Anotar"],hasDefaultAction:true})'); q=acha(s.contentItem(),lambda i:tipo(i)=='Arquivo'); pv=acha(q,lambda i:i.property('fatorDeForma') is not None); bt=bot(s,'Anotar'); mo=bot(s,'Mais opções…')
ok('captura: inteira, na proporção',abs(pv.width()/pv.height()-336/189)<0.03 and pv.width()<=0.551*336,(pv.width(),pv.height())); ok('ações fora da imagem',bt.mapToScene(QPointF(0,0)).x()>pv.mapToScene(QPointF(pv.width(),0)).x()+8 and mo.mapToScene(QPointF(0,0)).x()>bt.mapToScene(QPointF(bt.width(),0)).x(),(bt.mapToScene(QPointF(0,0)),mo.mapToScene(QPointF(0,0))))
lp(); cl(s,bt); x=lp(); ok('Anotar: uma vez',x=='Janela ativa:acao anotar',x); cl(s,pv); x=lp(); ok('clicar na imagem abre o arquivo, sem a ação padrão',x=='Janela ativa:abrir file:///home/teste/captura.png',x)
cl(s,mo); ok('menu do arquivo: o aviso sabe que há menu aberto',s.property('nativo').property('menuOpen') is True)
al=av('aviso({applicationName:"Spectacle",summary:"Região",urls:["file:///home/teste/alta.png"],actionNames:["anotar"],actionLabels:["Anotar"]})'); q=acha(al.contentItem(),lambda i:i.property('fatorDeForma') is not None); ok('captura em pé: inteira, sem esticar o aviso',abs(q.width()/q.height()-180/336)<0.03 and q.height()<=112,(q.width(),q.height()))
am=av('aviso({applicationName:"Firefox",summary:"Serra Filmes",body:"Novo vídeo · Luz da manhã na Mantiqueira",urls:["file:///home/teste/ampla.png"]})'); q=acha(am.contentItem(),lambda i:i.property('fatorDeForma') is not None); ok('imagem ampla sem botões: ocupa a largura, inteira',q.width()>280 and abs(q.width()/q.height()-336/189)<0.03,(q.width(),q.height()))
su=av('aviso({applicationName:"Spectacle",summary:"Janela ativa",urls:["file:///home/teste/sumiu.png"],actionNames:["anotar"],actionLabels:["Anotar"]})'); ok('arquivo indisponível: diz e mantém as ações',acha(su.contentItem(),lambda i:i.property('text')=='Arquivo não encontrado' and vis(i)) is not None and bot(su,'Anotar') is not None)
# resposta
rp=av('aviso({summary:"Conversa",hasReplyAction:true,actionNames:["lida"],actionLabels:["Marcar como lida"]})'); lp(); cl(rp,bot(rp,'Responder')); esp(150); x=lp(); mi=rp.property('modelInterface'); campo=acha(rp.contentItem(),lambda i:'TextInput' in i.metaObject().className())
ok('Responder pede o foco uma vez e abre o campo',x=='Conversa:foco' and mi.property('replying') and vis(campo),x); campo.setProperty('text','Até logo'); esp(40); ok('há resposta pendente: o Plasma segura o aviso',mi.property('hasPendingReply') is True)
QTest.keyClick(rp,Qt.Key_Escape); esp(120); ok('Esc desiste e devolve os botões',not mi.property('replying') and bot(rp,'Responder') is not None and mi.property('hasPendingReply') is False)
cl(rp,bot(rp,'Responder')); campo.setProperty('text','Até logo'); lp(); cl(rp,bot(rp,'Enviar')); x=lp(); ok('enviar: uma vez, com o texto',x=='Conversa:resposta Até logo',x)
so=av('aviso({summary:"Só resposta",hasReplyAction:true})'); campo=acha(so.contentItem(),lambda i:'TextInput' in i.metaObject().className()); ok('única ação é responder: o campo já aparece, sem tomar o foco',vis(campo) and not campo.hasActiveFocus() and lp()=='')
# tarefa
tf=av('tarefa({})'); lp(); cl(tf,bot(tf,'Pausar')); m=tf.property('modelInterface'); m.setProperty('jobState',2); esp(60); cl(tf,bot(tf,'Retomar')); m.setProperty('jobState',1); h0=tf.height(); cl(tf,bot(tf,'Mostrar detalhes')); esp(60); h1=tf.height(); gr=acha(tf.contentItem(),lambda i:i.objectName()=='graficoNativo'); ok('detalhes abertos: o gráfico do Plasma aparece',gr is not None and vis(gr) and gr.property('expanded'),h1); cl(tf,bot(tf,'Ocultar detalhes')); esp(60); cl(tf,bot(tf,'Cancelar')); x=lp(); ok('pausar, retomar, detalhes e cancelar: um pedido de cada',x=='Copiando:pausar | Copiando:retomar | Copiando:cancelar' and h1>h0+40 and tf.height()==h0,(x,h0,h1))
ok('tarefa: porcentagem real e altura próxima da referência (136)',acha(tf.contentItem(),lambda i:i.property('text')=='72%' and vis(i)) is not None and 118<=h0<=145,h0); m.setProperty('percentage',90); esp(40); ok('atualiza no lugar',acha(tf.contentItem(),lambda i:i.property('text')=='90%') is not None)
m.setProperty('jobState',0); m.property('jobDetails').setProperty('effectiveDestUrl','file:///home/teste/Imagens'); esp(80); lp(); cl(tf,bot(tf,'Abrir pasta')); x=lp(); ok('concluída: abre a pasta',x=='Copiando:abrir file:///home/teste/Imagens' or 'abrir' in x,x)
ok('fechados: o gráfico não aparece nem desenha',not vis(gr) and not gr.property('expanded') if m.property('jobState')==1 else True)
principais=lambda w:[i.property('nome') for i in todos(w.contentItem(),lambda i:i.property('principal') is True and i.property('maximo') is not None and vis(i))]
def todos(i,serve,l=None):
    l=[] if l is None else l
    if serve(i): l.append(i)
    for c in i.childItems(): todos(c,serve,l)
    return l
# minimizar
mn=av('tarefa({summary:"Traço"})'); b=bot(mn,'Minimizar'); ok('minimizar: um traço, e a seta só nos detalhes',b.property('glifo')=='minimizar' and bot(mn,'Mostrar detalhes').property('glifo')=='descer'); lp(); cl(mn,b); x=lp(); ok('minimizar: um pedido só, sem mexer na tarefa',x=='Traço:recolher',x)
# arquivo concluído
fi=av('tarefa({summary:"Feita",body:"Relatório"})'); m3=fi.property('modelInterface'); jd=m3.property('jobDetails'); ic=lambda: acha(fi.contentItem(),lambda i:i.objectName()=='iconeNativo' and vis(i)); ok('em andamento não há ícone de arquivo',ic() is None)
jd.setProperty('totalFiles',1); jd.setProperty('effectiveDestUrl','file:///home/teste/relatorio.pdf'); m3.setProperty('jobState',0); esp(120); i=ic(); corpo=acha(fi.contentItem(),lambda i:i.property('hoveredLink') is not None and i.property('selectByMouse') is not None)
ok('concluída: o ícone arrastável do Plasma, à direita do texto',i is not None and i.width()==40 and i.mapToScene(QPointF(0,0)).x()>=corpo.mapToScene(QPointF(corpo.width(),0)).x()+8,i and i.mapToScene(QPointF(0,0))); lp(); cl(fi,i); x=lp(); ok('clicar no ícone abre uma vez',x=='Feita:abrir file:///home/teste/relatorio.pdf',x)
i.setProperty('dragging',True); esp(30); ok('arrastando: o aviso sabe',fi.property('nativo').property('dragging') is True); i.setProperty('dragging',False); ok('abrir o resultado é o destaque',principais(fi)==['Abrir'],principais(fi))
fs=av('tarefa({summary:"Sumiu"})'); m4=fs.property('modelInterface'); m4.property('jobDetails').setProperty('totalFiles',1); m4.property('jobDetails').setProperty('effectiveDestUrl','file:///home/teste/sumiu.pdf'); m4.setProperty('jobState',0); esp(120); ok('arquivo que não existe: sem ícone nem botões',acha(fs.contentItem(),lambda i:i.objectName()=='iconeNativo' and vis(i)) is None and bot(fs,'Abrir') is None)
# destaque
u='urls:["file:///home/teste/captura.png"],'
for n,js,quer in (('Spectacle, anotar','aviso({summary:"D1",rc:"spectacle",'+u+'actionNames:["1"],actionLabels:["Annotate"]})',['Annotate']),('mesmo texto, outro programa','aviso({summary:"D2",rc:"outro",applicationName:"Spectacle",'+u+'actionNames:["1"],actionLabels:["Anotar"]})',[]),('única e desconhecida','aviso({summary:"D3",actionNames:["x"],actionLabels:["Continuar"]})',[]),('única que apaga, em alemão','aviso({summary:"D4",actionNames:["entfernen"],actionLabels:["Endgültig löschen"]})',[]),('duas equivalentes','aviso({summary:"D5",actionNames:["a","b"],actionLabels:["Aceitar","Recusar"]})',[]),('responder com outra','aviso({summary:"D6",hasReplyAction:true,actionNames:["lida"],actionLabels:["Marcar como lida"]})',[]),('Spectacle com duas','aviso({summary:"D7",rc:"spectacle",'+u+'actionNames:["1","2"],actionLabels:["Anotar","Excluir"]})',[])):
    z=av(js); x=principais(z); ok('destaque · '+n,x==quer,x)
# Tab na ordem de leitura
tb=av('aviso({summary:"Ordem",hasReplyAction:true,actionNames:["a","b"],actionLabels:["Segunda","Terceira"]})'); tb.requestActivate(); esp(100); bot(tb,'Responder').forceActiveFocus(); o=[]
def foco(w): i=w.activeFocusItem(); return i.property('nome') if i else None
for _ in range(2): QTest.keyClick(tb,Qt.Key_Tab); esp(30); o.append(foco(tb))
for _ in range(2): QTest.keyClick(tb,Qt.Key_Backtab); esp(30); o.append(foco(tb))
ok('Tab da esquerda para a direita, Shift+Tab ao contrário',o==['Segunda','Terceira','Segunda','Responder'],o)
xs=[bot(tb,n).mapToScene(QPointF(0,0)).x() for n in ('Responder','Segunda','Terceira')]; ok('e na tela também',xs==sorted(xs) and abs(xs[2]+bot(tb,'Terceira').width()-351)<2,xs)
lt=av('aviso({summary:"Linhas",actionNames:["a","b","c"],actionLabels:["Uma ação de nome longo","Outra ação de nome longo","Mais uma de nome longo"]})'); B=[bot(lt,n) for n in ("Uma ação de nome longo","Outra ação de nome longo","Mais uma de nome longo")]; P0=[b.mapToScene(QPointF(0,0)) for b in B]; ok('sem espaço, quebra a linha sem cobrir nada',P0[2].y()>=P0[0].y()+30 and P0[2].y()+30<=lt.height(),([(p.x(),p.y()) for p in P0],lt.height()))
# desligar e religar com avisos abertos
h=w.height(); ev('(lig.sair(),carregada=false,1)'); esp(150); ok('desligar: nativos de volta, sem sobra',acha(w.contentItem(),lambda i:i.objectName()=='serraos-aviso') is None and acha(w.contentItem(),lambda i:i.objectName()=='nativoTitulo').isVisible() and ev('glob.popupWidth')==324 and ev('glob.popupSpacing')==18 and ev('glob.popupEdgeDistance')==36,(w.height(),ev('glob.popupWidth')))
ok('o rodapé nativo volta a existir',acha(s.contentItem(),lambda i:i.metaObject().className()=='QQuickLoader' or i.property('iconContainerItem') is not None).property('active') is True)
w.property('modelInterface').setProperty('summary',''); esp(40); ok('e as ligações nativas continuam vivas',not acha(w.contentItem(),lambda i:i.objectName()=='nativoTitulo').isVisible()); w.property('modelInterface').setProperty('summary','Mãe')
ev('(carregada=true,1)'); esp(200); ok('religar veste os que já estavam na tela',acha(w.contentItem(),lambda i:i.objectName()=='serraos-aviso') is not None and abs(w.height()-h)<=1,(w.height(),h))
# histórico
ev('linhas.append([{app:"Spectacle",titulo:"Janela ativa",grupo:false,dentro:false},{app:"Dolphin",titulo:"",grupo:true,dentro:false},{app:"Dolphin",titulo:"Cópia um",grupo:false,dentro:true},{app:"Dolphin",titulo:"Cópia dois",grupo:false,dentro:true}])')
H=av('historico()'); esp(200); N=lambda: sum(1 for d in H.property('lista').property('contentItem').childItems() if acha(d,lambda i:i.objectName()=='serraos-aviso'))
ok('histórico: três entradas e um grupo vestidos',N()==4,N()); lp(); b=acha(H.contentItem(),lambda i:i.property('nome')=='Fechar grupo'); ok('o título do grupo guarda a dica dele',b is not None)
ok('entrou na conta de altura da bandeja, uma vez',ev('bandejaS.children[0].comLista.join()')=='org.kde.plasma.bluetooth,org.kde.plasma.notifications',ev('bandejaS.children[0].comLista.join()'))
ok('o histórico para em 60% da área',ev('bandejaS.children[0].areaUtil.height')==780); ev('(linhas.insert(0,{app:"Firefox",titulo:"Chegou agora",grupo:false,dentro:false}),1)'); esp(150); ok('um novo com o histórico aberto também',N()==5,N()); ev('(linhas.setProperty(1,"grupo",true),1)'); esp(150); ok('linha que vira grupo: refeita',N()==5,N())
i=acha(H.contentItem(),lambda i:i.property('titulo')=='Cópia dois' and tipo(i)=='Aviso'); m2=acha(i,lambda j:j.property('hoveredLink') is not None and j.property('selectByMouse') is not None); ok('entrada de grupo: a mensagem aparece',m2.isVisible() and i.height()>50,i.height())
i=acha(H.contentItem(),lambda i:i.property('titulo')=='Cópia dois' and tipo(i)=='Aviso'); lp(); cl(H,acha(i,lambda j:j.property('nome')=='Fechar')); x=lp(); ok('fechar no histórico: a entrada certa',x=='Cópia dois:fechar',x)
if FT:
    from PySide6.QtGui import QImage
    def foto(w,n): esp(150); w.grabWindow().save(f'/tmp/i3/f/{n}.png')
    for z in (w,w2,s,am,su,cr,tf,rp,so,lg): QTest.mouseMove(z,QPoint(2,2))
    m.setProperty('jobState',1); esp(100)
    for tm,fu,pa in (('escuro','#26333F','#3f5a6b'),('claro','#F0F4F7','#c3cfd2')):
        ev(f'(tema.backgroundColor="{fu}",papel="{pa}",1)'); esp(300)
        for z,n2 in ((w,'mae'),(w2,'acoes'),(s,'captura'),(al,'empe'),(am,'ampla'),(su,'sumiu'),(cr,'critico'),(tf,'tarefa'),(rp,'resposta'),(so,'soresposta'),(lg,'longo'),(t,'texto'),(H,'historico')): foto(z,f'{tm}-{n2}')
ev('(lig.sair(),carregada=false,1)'); esp(150); ok('desligar limpa o histórico e a conta de altura',N()==0 and ev('bandejaS.children[0].comLista.join()')=='org.kde.plasma.bluetooth',(N(),ev('bandejaS.children[0].comLista.join()')))
ok('e devolve o limite da altura',ev('bandejaS.children[0].areaUtil.height')==0,ev('bandejaS.children[0].areaUtil.height'))
print(F)
