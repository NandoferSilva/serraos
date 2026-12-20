// SerraOS — Central de Aplicativos
#include "central.h"
#include "apps.h"

#include <KWindowEffects>
#include <LayerShellQt/Window>
#include <QCoreApplication>
#include <QPainterPath>
#include <QQuickWindow>
#include <QRegion>
#include <QTimer>

#include <ctime>

using namespace Qt::Literals::StringLiterals;

Central::Central(Apps *apps, QObject *pai)
    : QObject(pai)
    , m_apps(apps)
{
    // Abriu um app: a central fecha (o foco vai para o app que o KWin ativar)
    connect(m_apps, &Apps::aberto, this, [this] {
        Fechar();
    });
}

void Central::configurar(QQuickWindow *escudo, QQuickWindow *janela)
{
    m_escudo = escudo;
    m_janela = janela;
    using LS = LayerShellQt::Window;
    const LS::Anchors todas = LS::Anchors(LS::AnchorTop | LS::AnchorBottom | LS::AnchorLeft | LS::AnchorRight);

    // Escudo: tela inteira (por cima dos painéis), transparente, sem teclado.
    // Só existe com a central aberta; um clique nele fecha a central e não passa adiante.
    LS *e = LS::get(escudo);
    e->setScope(u"serraos-central-escudo"_s);
    e->setLayer(LS::LayerOverlay);
    e->setAnchors(todas);
    e->setExclusiveZone(-1);
    e->setKeyboardInteractivity(LS::KeyboardInteractivityNone);
    e->setActivateOnShow(false);
    e->setWantsToBeOnActiveScreen(true);

    // Central: ocupa a área útil (respeita a barra e a dock), com o teclado só para ela
    // enquanto estiver aberta. O cartão fica no centro dessa área.
    LS *c = LS::get(janela);
    c->setScope(u"serraos-central"_s);
    c->setLayer(LS::LayerOverlay);
    c->setAnchors(todas);
    c->setExclusiveZone(0);
    c->setKeyboardInteractivity(LS::KeyboardInteractivityExclusive);
    c->setWantsToBeOnActiveScreen(true);

    // Mede quanto a central leva para aparecer depois do pedido (Super ou clique). O sinal
    // vem da linha de desenho; o instante é tomado ali mesmo e registrado na linha principal.
    connect(janela, &QQuickWindow::frameSwapped, this, [this] {
        if (m_medindo.exchange(false)) {
            timespec ts;
            clock_gettime(CLOCK_MONOTONIC, &ts); // mesmo relógio do tecla-teste
            const qint64 agora = qint64(ts.tv_sec) * 1000 + ts.tv_nsec / 1000000;
            const int ms = int(m_relogio.elapsed());
            QMetaObject::invokeMethod(this, [this, agora, ms] {
                m_tempoAbertura = ms;
                m_quadros.append(agora);
                if (m_quadros.size() > 100) {
                    m_quadros.removeFirst();
                }
                qInfo("Central de Aplicativos: aberta em %d ms", ms);
            }, Qt::QueuedConnection);
        }
    }, Qt::DirectConnection);
}

QString Central::Quadros() const
{
    QStringList l;
    for (qint64 q : m_quadros) {
        l << QString::number(q);
    }
    return l.join(u' ');
}

void Central::Alternar()
{
    m_aberta ? Fechar() : Mostrar();
}

void Central::Mostrar()
{
    if (m_aberta || !m_janela || !m_escudo) {
        return;
    }
    m_relogio.start();
    m_medindo = true;
    m_apps->conferirMudancas();
    const bool desfoque = KWindowEffects::isEffectAvailable(KWindowEffects::BlurBehind);
    if (desfoque != m_desfoque) {
        m_desfoque = desfoque;
        Q_EMIT desfoqueMudou();
    }
    m_aberta = true;
    Q_EMIT abrindo();
    Q_EMIT abertaMudou();
    m_escudo->show();
    m_janela->show();
    m_janela->requestActivate();
    QTimer::singleShot(0, this, &Central::aplicarDesfoque);
}

void Central::Fechar()
{
    if (!m_aberta) {
        return;
    }
    m_aberta = false;
    Q_EMIT abertaMudou();
    if (m_janela) {
        m_janela->hide();
    }
    if (m_escudo) {
        m_escudo->hide();
    }
    // fechada, a central não desenha nada: devolve a memória de vídeo
    if (m_janela) {
        m_janela->releaseResources();
    }
}

void Central::Sair()
{
    Fechar();
    QCoreApplication::quit();
}

void Central::definirCartao(qreal x, qreal y, qreal largura, qreal altura, qreal raio)
{
    m_cartao = QRectF(x, y, largura, altura);
    m_raio = raio;
    aplicarDesfoque();
}

void Central::aplicarDesfoque()
{
    if (!m_janela || !m_aberta) {
        return;
    }
    if (!m_desfoque || m_cartao.isEmpty()) {
        KWindowEffects::enableBlurBehind(m_janela, false);
        return;
    }
    QPainterPath forma;
    forma.addRoundedRect(m_cartao, m_raio, m_raio);
    KWindowEffects::enableBlurBehind(m_janela, true, QRegion(forma.toFillPolygon().toPolygon()));
}
