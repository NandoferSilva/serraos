// SerraOS — Central de Aplicativos
#include "central.h"
#include "apps.h"

#include <KWindowEffects>
#include <LayerShellQt/Window>
#include <QCoreApplication>
#include <QDBusConnection>
#include <QDBusConnectionInterface>
#include <QDBusServiceWatcher>
#include <QFileSystemWatcher>
#include <QProcess>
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

    // Captura de tela (Print): a seleção de área do Spectacle é uma janela comum, que ficaria
    // por baixo da central. Fecha a central logo depois de o Spectacle iniciar (dá tempo de a
    // captura sair com a central na imagem) para a seleção receber o mouse e o teclado.
    auto *spectacle = new QDBusServiceWatcher(u"org.kde.Spectacle"_s, QDBusConnection::sessionBus(),
                                              QDBusServiceWatcher::WatchForRegistration, this);
    connect(spectacle, &QDBusServiceWatcher::serviceRegistered, this, [this] {
        QTimer::singleShot(600, this, &Central::Fechar);
    });

    // Atualização do pacote: o programa em execução continuaria sendo o antigo. Ao trocar o
    // arquivo, a central se reinicia (na hora, se estiver fechada; senão, ao fechar).
    auto *arquivo = new QFileSystemWatcher({u"/usr/bin/serraos-central"_s}, this);
    connect(arquivo, &QFileSystemWatcher::fileChanged, this, [this] {
        m_atualizada = true;
        QTimer::singleShot(3000, this, &Central::reiniciarSeAtualizada); // espera o pacman terminar
    });
}

void Central::reiniciarSeAtualizada()
{
    if (!m_atualizada || m_aberta) {
        return;
    }
    // libera o nome no D-Bus antes, para a versão nova conseguir registrá-lo
    QDBusConnection::sessionBus().unregisterService(u"org.serraos.Central"_s);
    QProcess::startDetached(u"/usr/bin/serraos-central"_s, {});
    QCoreApplication::quit();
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

    // Se outra superfície tomar o teclado (ex.: outra sobreposição), a central fecha
    connect(janela, &QWindow::activeChanged, this, [this] {
        if (m_janela->isActive()) {
            m_ativaNestaAbertura = true;
        } else if (m_aberta && m_ativaNestaAbertura) {
            Fechar();
        }
    });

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
    m_ativaNestaAbertura = false;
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
    if (m_atualizada) {
        QTimer::singleShot(0, this, &Central::reiniciarSeAtualizada);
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
