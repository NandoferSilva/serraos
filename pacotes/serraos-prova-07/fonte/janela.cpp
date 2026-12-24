#include "janela.h"

#include <LayerShellQt/Window>

#include <QDebug>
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
            fechar(u"foco"_s);
        }
    });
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

void JanelaControle::abrir(QQuickItem *botao)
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
    Q_EMIT abertaMudou();
    posicionar();
    qGuiApp->installEventFilter(this);
    show();
    requestActivate();
    qInfo().noquote() << "serraos-controle: aberta";
    Q_EMIT abriu();
}

void JanelaControle::fechar(const QString &motivo)
{
    if (!m_aberta) {
        return;
    }
    m_aberta = false;
    m_fechadaHa.start();
    qGuiApp->removeEventFilter(this);
    hide();
    releaseResources(); // fechada, não guarda nada na placa de vídeo
    qInfo().noquote() << "serraos-controle: fechada ·" << motivo;
    Q_EMIT abertaMudou();
    Q_EMIT fechou(motivo);
}

bool JanelaControle::acabouDeFechar() const
{
    return m_fechadaHa.isValid() && m_fechadaHa.elapsed() < 300;
}

bool JanelaControle::eventFilter(QObject *o, QEvent *e)
{
    if (e->type() == QEvent::MouseButtonPress && m_aberta && o != this && o->isWindowType()) {
        // clique em outra janela deste processo (painéis e área de trabalho). O próprio botão cuida dele
        const auto *m = static_cast<QMouseEvent *>(e);
        const bool noBotao = m_botao && o == m_botao->window() && m_botao->contains(m_botao->mapFromScene(m->scenePosition()));
        if (!noBotao) {
            // depois da entrega: o clique segue normalmente para quem o recebeu
            QTimer::singleShot(0, this, [this] { fechar(u"clique no Plasma"_s); });
        }
    }
    return QQuickWindow::eventFilter(o, e);
}

#include "moc_janela.cpp"
