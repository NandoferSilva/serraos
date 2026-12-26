#include "janela.h"

#include <LayerShellQt/Window>

#include <QGuiApplication>
#include <QMouseEvent>
#include <QScreen>
#include <QTimer>

#include <cmath>

using namespace Qt::StringLiterals;
using LS = LayerShellQt::Window;

QList<JanelaPainel *> JanelaPainel::s_abertas;

JanelaPainel::JanelaPainel(QWindow *parent)
    : QQuickWindow(parent)
{
    setColor(Qt::transparent);
    LS *l = LS::get(this);
    l->setLayer(LS::LayerTop);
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
    connect(this, &JanelaPainel::medidasMudaram, this, &JanelaPainel::posicionar);
}

JanelaPainel::~JanelaPainel()
{
    s_abertas.removeAll(this);
}

void JanelaPainel::definirNome(const QString &nome)
{
    if (!m_nome.isEmpty()) {
        return; // é a identidade da superfície: não muda
    }
    m_nome = nome;
    m_categoria = "serraos." + nome.toUtf8();
    m_diario = std::make_unique<QLoggingCategory>(m_categoria.constData(), QtWarningMsg);
    LS::get(this)->setScope(u"serraos-"_s + nome);
}

void JanelaPainel::definirCartao(const QRectF &r)
{
    if (r == m_cartao) {
        return;
    }
    m_cartao = r;
    setMask(QRegion(r.toAlignedRect()));
    posicionar();
    Q_EMIT cartaoMudou();
}

void JanelaPainel::posicionar()
{
    // margens da janela = distância do cartão às bordas da tela menos a sobra da sombra
    LS *l = LS::get(this);
    const int alto = m_topo - qRound(m_cartao.top());
    if (m_centro < 0) {
        l->setAnchors(LS::Anchors(LS::AnchorTop | LS::AnchorRight));
        l->setMargins(QMargins(0, alto, m_lateral - (width() - qRound(m_cartao.right())), 0));
    } else {
        l->setAnchors(LS::Anchors(LS::AnchorTop | LS::AnchorLeft));
        l->setMargins(QMargins(esquerda() - qRound(m_cartao.left()), alto, 0, 0));
    }
}

int JanelaPainel::esquerda() const
{
    // sem sair da tela; meio pixel vai para a esquerda, como a própria hora faz no painel
    const qreal maximo = (screen() ? screen()->geometry().width() : 0) - m_folga - m_cartao.width();
    return int(std::ceil(qMax<qreal>(m_folga, qMin(m_centro - m_cartao.width() / 2, maximo)) - 0.5));
}

QRectF JanelaPainel::cartaoNaTela() const
{
    const qreal x = m_centro < 0 ? (screen() ? screen()->geometry().width() : 0) - m_lateral - m_cartao.width() : esquerda();
    return QRectF(QPointF(x, m_topo), m_cartao.size());
}

void JanelaPainel::abrir(QQuickItem *botao, bool discreta)
{
    if (m_aberta || !m_diario || !botao || !botao->window()) {
        return;
    }
    m_botao = botao;
    // superfície nova a cada abertura: a anterior guardava a escala da tela em que foi usada, e o painel
    // aparecia levemente borrado depois de a escala mudar (aqui, e não ao fechar, porque o fechamento pode
    // vir de dentro de um evento da própria janela)
    if (handle()) {
        destroy();
    }
    QScreen *tela = botao->window()->screen();
    setScreen(tela);
    LS *l = LS::get(this);
    l->setScreen(tela);
    l->setKeyboardInteractivity(discreta ? LS::KeyboardInteractivityNone : LS::KeyboardInteractivityOnDemand);
    l->setActivateOnShow(!discreta);
    // um painel por vez. O aviso que aparece sozinho não tira o painel em uso, a não ser que o cobrisse
    const auto outras = s_abertas;
    for (JanelaPainel *outra : outras) {
        if (!discreta || (outra->screen() == tela && outra->cartaoNaTela().intersects(cartaoNaTela()))) {
            outra->fechar(u"outro painel"_s);
        }
    }
    s_abertas.append(this);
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
    qCDebug((*m_diario)).noquote().nospace() << "serraos-" << m_nome << ": aberta" << (discreta ? " · sem foco" : "");
    Q_EMIT abriu();
}

void JanelaPainel::fechar(const QString &motivo)
{
    if (!m_aberta) {
        return;
    }
    m_aberta = false;
    s_abertas.removeAll(this);
    m_limite.stop();
    m_fechadaHa.start();
    qGuiApp->removeEventFilter(this);
    hide();
    releaseResources(); // fechada, não guarda nada na placa de vídeo
    qCDebug((*m_diario)).noquote().nospace() << "serraos-" << m_nome << ": fechada · " << motivo;
    Q_EMIT abertaMudou();
    Q_EMIT fechou(motivo);
}

void JanelaPainel::focar()
{
    if (!m_aberta || isActive()) {
        return;
    }
    // ao passar a aceitar o teclado, o KWin ativa a superfície
    LS::get(this)->setKeyboardInteractivity(LS::KeyboardInteractivityOnDemand);
    requestUpdate();
}

bool JanelaPainel::acabouDeFechar() const
{
    return m_fechadaHa.isValid() && m_fechadaHa.elapsed() < 300;
}

void JanelaPainel::fecharAoSoltar(const QString &motivo)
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

bool JanelaPainel::eventFilter(QObject *o, QEvent *e)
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
