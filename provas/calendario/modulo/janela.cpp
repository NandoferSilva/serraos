#include "janela.h"
#include "diario.h"

#include <LayerShellQt/Window>

#include <QGuiApplication>
#include <QMouseEvent>
#include <QScreen>
#include <QTimer>

#include <cmath>

using namespace Qt::StringLiterals;
using LS = LayerShellQt::Window;

Q_LOGGING_CATEGORY(CALENDARIO, "serraos.calendario", QtWarningMsg)

JanelaCalendario::JanelaCalendario(QWindow *parent)
    : QQuickWindow(parent)
{
    setColor(Qt::transparent);
    setTitle(u"Calendário"_s);
    LS *l = LS::get(this);
    l->setScope(u"serraos-calendario"_s);
    l->setLayer(LS::LayerTop);
    l->setAnchors(LS::Anchors(LS::AnchorTop | LS::AnchorLeft));
    l->setExclusiveZone(-1); // medidas a partir da borda da tela; não reserva espaço
    l->setKeyboardInteractivity(LS::KeyboardInteractivityOnDemand);
    l->setActivateOnShow(true);

    connect(this, &QWindow::activeChanged, this, [this] {
        if (isActive()) {
            m_ativaNestaAbertura = true;
        } else if (m_aberta && m_ativaNestaAbertura) {
            fecharAoSoltar(u"foco"_s);
        }
    });
    m_limite.setSingleShot(true);
    m_limite.setInterval(700);
    connect(&m_limite, &QTimer::timeout, this, [this] { m_apertado = false; fechar(m_pendente); });
    connect(this, &JanelaCalendario::medidasMudaram, this, &JanelaCalendario::posicionar);
}

void JanelaCalendario::definirCartao(const QRectF &r)
{
    if (r == m_cartao) {
        return;
    }
    m_cartao = r;
    setMask(QRegion(r.toAlignedRect()));
    posicionar();
    Q_EMIT cartaoMudou();
}

void JanelaCalendario::posicionar()
{
    // centralizado na hora, sem sair da tela; a sobra da sombra fica por fora do cartão
    const qreal largura = screen() ? screen()->geometry().width() : 0;
    const qreal maximo = largura - m_folga - m_cartao.width();
    // meio pixel vai para a esquerda, como a própria hora faz no painel
    const int esquerda = int(std::ceil(qMax<qreal>(m_folga, qMin(m_centro - m_cartao.width() / 2, maximo)) - 0.5));
    LS::get(this)->setMargins(QMargins(esquerda - qRound(m_cartao.left()), m_topo - qRound(m_cartao.top()), 0, 0));
}

void JanelaCalendario::abrir(QQuickItem *botao)
{
    if (m_aberta || !botao || !botao->window()) {
        return;
    }
    m_botao = botao;
    QScreen *tela = botao->window()->screen();
    setScreen(tela);
    LS::get(this)->setScreen(tela);
    m_aberta = true;
    m_ativaNestaAbertura = false;
    m_apertado = false;
    m_pendente.clear();
    Q_EMIT abertaMudou();
    posicionar();
    qGuiApp->installEventFilter(this);
    show();
    requestActivate();
    qCDebug(CALENDARIO).noquote() << "serraos-calendario: aberta";
    Q_EMIT abriu();
}

void JanelaCalendario::fechar(const QString &motivo)
{
    if (!m_aberta) {
        return;
    }
    m_aberta = false;
    m_limite.stop();
    m_fechadaHa.start();
    qGuiApp->removeEventFilter(this);
    hide();
    releaseResources(); // fechada, não guarda nada na placa de vídeo
    qCDebug(CALENDARIO).noquote() << "serraos-calendario: fechada ·" << motivo;
    Q_EMIT abertaMudou();
    Q_EMIT fechou(motivo);
}

bool JanelaCalendario::acabouDeFechar() const
{
    return m_fechadaHa.isValid() && m_fechadaHa.elapsed() < 300;
}

void JanelaCalendario::fecharAoSoltar(const QString &motivo)
{
    if (!m_apertado) {
        fechar(motivo);
    } else if (m_pendente.isEmpty()) {
        m_pendente = motivo;
        m_limite.start();
    }
}

bool JanelaCalendario::eventFilter(QObject *o, QEvent *e)
{
    // cliques em outras janelas deste processo (painéis e área de trabalho)
    if (m_aberta && o != this && o->isWindowType()) {
        if (e->type() == QEvent::MouseButtonPress) {
            m_apertado = true;
            const auto *m = static_cast<QMouseEvent *>(e);
            // o próprio botão cuida do clique nele
            const bool noBotao = m_botao && o == m_botao->window() && m_botao->contains(m_botao->mapFromScene(m->scenePosition()));
            if (!noBotao) {
                fecharAoSoltar(u"clique no Plasma"_s);
            }
        } else if (e->type() == QEvent::MouseButtonRelease && m_apertado) {
            m_apertado = false;
            if (!m_pendente.isEmpty()) {
                // depois da entrega: o clique segue inteiro para quem o recebeu
                QTimer::singleShot(0, this, [this] { fechar(m_pendente); });
            }
        }
    }
    return QQuickWindow::eventFilter(o, e);
}

#include "moc_janela.cpp"
