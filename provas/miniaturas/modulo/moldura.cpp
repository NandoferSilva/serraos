#include "moldura.h"

#include <KConfig>
#include <KConfigGroup>
#include <KWindowEffects>

#include <QKeyEvent>
#include <QLoggingCategory>
#include <QPainterPath>
#include <QRegion>
#include <QScreen>

Q_LOGGING_CATEGORY(MINIATURAS, "serraos.miniaturas", QtWarningMsg)

using namespace Qt::StringLiterals;

Moldura::Moldura(QObject *parent)
    : QObject(parent)
{
}

Moldura::~Moldura()
{
    despir();
}

QString Moldura::modo()
{
    return KConfig(u"serraos-prova-miniaturasrc"_s).group(u"Prova"_s).readEntry("Modo", u"completo"_s);
}

QString Moldura::faltando()
{
    return KConfig(u"serraos-prova-miniaturasrc"_s).group(u"Prova"_s).readEntry("Faltando", QString());
}

void Moldura::definirAlvo(QQuickItem *item)
{
    if (item == m_alvo) {
        return;
    }
    if (m_alvo) {
        disconnect(m_alvo, nullptr, this, nullptr);
    }
    m_alvo = item;
    if (m_alvo) {
        connect(m_alvo, &QQuickItem::windowChanged, this, &Moldura::conferir);
    }
    conferir();
    Q_EMIT alvoMudou();
}

void Moldura::definirAtiva(bool sim)
{
    if (sim != m_ativa) {
        m_ativa = sim;
        conferir();
        Q_EMIT ativaMudou();
    }
}

void Moldura::definirCartao(const QRectF &r)
{
    if (r != m_cartao) {
        m_cartao = r;
        aplicar();
        Q_EMIT cartaoMudou();
    }
}

void Moldura::definirVidro(bool sim)
{
    if (sim != m_vidro) {
        m_vidro = sim;
        aplicar();
        Q_EMIT cartaoMudou();
    }
}

void Moldura::conferir()
{
    QQuickWindow *janela = m_ativa && m_alvo ? m_alvo->window() : nullptr;
    if (janela == m_janela) {
        return;
    }
    despir();
    if (janela) {
        vestir(janela);
    }
    Q_EMIT vestidaMudou();
}

void Moldura::vestir(QQuickWindow *janela)
{
    QQuickItem *fundo = nullptr;
    if (janela->inherits("PlasmaQuick::PopupPlasmaWindow")) {
        const auto filhos = janela->contentItem()->childItems();
        for (QQuickItem *f : filhos) {
            if (f->inherits("PlasmaQuick::DialogBackground") && faltando() != u"janela"_s) {
                fundo = f;
            }
        }
    }
    if (!fundo || !janela->property("borders").isValid() || !janela->property("margin").isValid()
        || fundo->metaObject()->indexOfSignal("maskChanged()") < 0) {
        // em repouso o Loader mora no painel: só interessa quando sai dele
        if (!m_incompativel && !janela->inherits("PanelView")) {
            m_incompativel = true;
            QMetaObject::invokeMethod(this, &Moldura::incompativelMudou, Qt::QueuedConnection);
            qCWarning(MINIATURAS) << "serraos-miniaturas: a janela de dicas deste Plasma é diferente; o seletor fica nativo" << janela;
        }
        return;
    }
    m_janela = janela;
    m_fundo = fundo;
    fundo->setOpacity(0);
    connect(janela, SIGNAL(bordersChanged()), this, SLOT(semBordas()));
    connect(fundo, SIGNAL(maskChanged()), this, SLOT(aplicar()));
    connect(janela, &QWindow::visibleChanged, this, &Moldura::aplicar);
    connect(janela, &QWindow::heightChanged, this, &Moldura::aplicar, Qt::QueuedConnection);
    // a janela desce sobre a Dock o que a sombra precisa; o cartão fica 10 px acima dela
    const int desce = m_sobraBaixo - 2;
    janela->setProperty("margin", -desce);
    m_limitesDeAntes = janela->property("restrictedPopupGeometry");
    limites();
    semBordas();
    aplicar();
    qCDebug(MINIATURAS) << "serraos-miniaturas: moldura posta";
}

void Moldura::limites()
{
    if (!m_janela) {
        return;
    }
    const auto *icone = m_janela->property("visualParent").value<QQuickItem *>();
    if (const QScreen *s = icone && icone->window() ? icone->window()->screen() : m_janela->screen()) {
        // centralizado no ícone, a pelo menos 12 px das laterais da tela
        const int lado = m_sobraBaixo - 2 - m_lado + 12;
        const QRect r = s->geometry().adjusted(lado, 0, -lado, 0);
        if (m_janela->property("restrictedPopupGeometry").toRect() != r) {
            m_janela->setProperty("restrictedPopupGeometry", r);
        }
    }
}

void Moldura::definirLado(int px)
{
    if (px != m_lado) {
        m_lado = px;
        limites();
        Q_EMIT cartaoMudou();
    }
}

void Moldura::despir()
{
    if (!m_janela) {
        return;
    }
    QQuickWindow *janela = m_janela;
    m_janela = nullptr;
    disconnect(janela, nullptr, this, nullptr);
    if (m_fundo) {
        disconnect(m_fundo, nullptr, this, nullptr);
        m_fundo->setOpacity(1);
    }
    m_fundo = nullptr;
    janela->setProperty("margin", 0);
    janela->setProperty("restrictedPopupGeometry", m_limitesDeAntes);
    // de volta com as bordas, o próprio Plasma refaz a máscara, o desfoque e a sombra
    janela->setProperty("borders", QVariant::fromValue(Qt::Edges(Qt::TopEdge | Qt::LeftEdge | Qt::RightEdge | Qt::BottomEdge)));
    qCDebug(MINIATURAS) << "serraos-miniaturas: moldura retirada";
}

void Moldura::semBordas()
{
    // a cada posição nova o Plasma devolve as bordas (e com elas a sombra e as margens do estilo)
    if (m_janela && m_janela->property("borders").value<Qt::Edges>() != Qt::Edges()) {
        m_janela->setProperty("borders", QVariant::fromValue(Qt::Edges()));
    }
}

void Moldura::aplicar()
{
    if (!m_janela || m_cartao.isEmpty()) {
        return;
    }
    // a janela pode guardar uma folga do estilo em volta do conteúdo: o desfoque e o mouse contam a partir dela
    QRectF cartao = m_cartao;
    if (m_alvo) {
        const QPointF canto = m_alvo->mapToScene(QPointF(0, 0));
        cartao.translate(canto);
        const int folga = qBound(0, qRound(m_janela->height() - canto.y() - m_alvo->height()), 16);
        const int margem = -(m_sobraBaixo - 2 + folga);
        if (m_janela->property("margin").toInt() != margem) {
            m_janela->setProperty("margin", margem);
        }
    }
    QPainterPath caminho;
    caminho.addRoundedRect(cartao, m_raio, m_raio);
    KWindowEffects::enableBackgroundContrast(m_janela, false);
    KWindowEffects::enableBlurBehind(m_janela, m_vidro, m_vidro ? QRegion(caminho.toFillPolygon().toPolygon()) : QRegion());
    // recebe o mouse no cartão e no vão até a Dock; o resto da sombra deixa passar
    m_janela->setMask(QRegion(cartao.toAlignedRect().adjusted(0, 0, 0, 2)));
    m_janela->update();
}

void Moldura::aoTeclar(QQuickItem *item, const QJSValue &funcao)
{
    if (m_janelaDaDock) {
        m_janelaDaDock->removeEventFilter(this);
        disconnect(m_janelaDaDock, nullptr, this, nullptr);
    }
    m_janelaDaDock = item && funcao.isCallable() ? item->window() : nullptr;
    m_aoTeclar = funcao;
    if (m_janelaDaDock) {
        m_janelaDaDock->installEventFilter(this);
        // Sem o fundo nativo, o Plasma calcula a área que recebe o ponteiro antes de a janela da Dock crescer e não
        // refaz depois: o ícone que acaba de entrar ficava em parte sem resposta. Já era assim na 0.7.2.
        connect(m_janelaDaDock, &QWindow::widthChanged, this, &Moldura::areaDaDock, Qt::QueuedConnection);
        areaDaDock();
    }
}

void Moldura::areaDaDock()
{
    if (!m_janelaDaDock) {
        return;
    }
    QRect r = m_janelaDaDock->mask().boundingRect();
    if (!r.isEmpty() && (r.left() != 0 || r.width() != m_janelaDaDock->width())) {
        qCDebug(MINIATURAS) << "serraos-miniaturas: área da Dock" << r << "->" << m_janelaDaDock->width();
        r.setLeft(0);
        r.setWidth(m_janelaDaDock->width());
        m_janelaDaDock->setMask(r);
        m_janelaDaDock->requestUpdate();
    }
}

bool Moldura::eventFilter(QObject *o, QEvent *e)
{
    if (e->type() == QEvent::KeyPress && o == m_janelaDaDock && m_aoTeclar.isCallable()) {
        auto *k = static_cast<QKeyEvent *>(e);
        const auto livres = k->key() == Qt::Key_Backtab ? Qt::KeypadModifier | Qt::ShiftModifier : Qt::KeyboardModifiers(Qt::KeypadModifier);
        if ((k->modifiers() & ~livres) == Qt::NoModifier && m_aoTeclar.call({k->key()}).toBool()) {
            return true;
        }
    }
    return QObject::eventFilter(o, e);
}

#include "moc_moldura.cpp"
