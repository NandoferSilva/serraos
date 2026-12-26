#include "janela.h"
#include "diario.h"

#include <LayerShellQt/Window>

#include <QGuiApplication>
#include <QMouseEvent>
#include <QScreen>
#include <QTimer>

using namespace Qt::StringLiterals;
using LS = LayerShellQt::Window;

JanelaControle::JanelaControle(QWindow *parent)
    : QQuickWindow(parent)
{
    setColor(Qt::transparent);
    setTitle(u"Central de Controle"_s);
    LS *l = LS::get(this);
    l->setScope(u"serraos-controle"_s);
    l->setLayer(LS::LayerTop);
    l->setAnchors(LS::Anchors(LS::AnchorTop | LS::AnchorRight));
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
    connect(this, &JanelaControle::medidasMudaram, this, &JanelaControle::posicionar);
}

void JanelaControle::definirCartao(const QRectF &r)
{
    if (r == m_cartao) {
        return;
    }
    m_cartao = r;
    setMask(QRegion(r.toAlignedRect()));
    posicionar();
    Q_EMIT cartaoMudou();
}

void JanelaControle::posicionar()
{
    // margens da janela = distância do cartão às bordas da tela menos a sobra da sombra
    const int sobraDireita = width() - qRound(m_cartao.right());
    LS::get(this)->setMargins(QMargins(0, m_topo - qRound(m_cartao.top()), m_lateral - sobraDireita, 0));
}

void JanelaControle::abrir(QQuickItem *botao, bool discreta)
{
    if (m_aberta || !botao || !botao->window()) {
        return;
    }
    m_botao = botao;
    QScreen *tela = botao->window()->screen();
    setScreen(tela);
    LS *l = LS::get(this);
    l->setScreen(tela);
    l->setKeyboardInteractivity(discreta ? LS::KeyboardInteractivityNone : LS::KeyboardInteractivityOnDemand);
    l->setActivateOnShow(!discreta);
    m_aberta = true;
    m_ativaNestaAbertura = false;
    m_apertado = false;
    m_pendente.clear();
    Q_EMIT abertaMudou();
    posicionar();
    qGuiApp->installEventFilter(this);
    show();
    if (!discreta) {
        requestActivate();
    }
    qCDebug(CONTROLE).noquote() << "serraos-controle: aberta" << (discreta ? "· sem foco" : "");
    Q_EMIT abriu();
}

void JanelaControle::fechar(const QString &motivo)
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
    qCDebug(CONTROLE).noquote() << "serraos-controle: fechada ·" << motivo;
    Q_EMIT abertaMudou();
    Q_EMIT fechou(motivo);
}

void JanelaControle::focar()
{
    if (!m_aberta || isActive()) {
        return;
    }
    // ao passar a aceitar o teclado, o KWin ativa a superfície
    LS::get(this)->setKeyboardInteractivity(LS::KeyboardInteractivityOnDemand);
    requestUpdate();
}

bool JanelaControle::acabouDeFechar() const
{
    return m_fechadaHa.isValid() && m_fechadaHa.elapsed() < 300;
}

void JanelaControle::fecharAoSoltar(const QString &motivo)
{
    if (m_persistente) {
        return;
    }
    if (!m_apertado) {
        fechar(motivo);
    } else if (m_pendente.isEmpty()) {
        m_pendente = motivo;
        m_limite.start();
    }
}

bool JanelaControle::eventFilter(QObject *o, QEvent *e)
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
