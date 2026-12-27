// SerraOS — prova das miniaturas da Dock: veste a janela de dica do Plasma (a mesma onde ele mostra as miniaturas)
// com a moldura do SerraOS, só enquanto o seletor da Dock está nela. A janela é uma só para todas as dicas do
// Plasma: quando outra dica a usa, tudo volta ao que era, antes do primeiro quadro dela.
//
// DEPENDE DE DETALHES INTERNOS DO PLASMA 6.8 (libplasma), conferidos ao vestir; se algum faltar, não veste e o
// seletor fica nativo:
//   - a janela é uma PlasmaQuick::PopupPlasmaWindow; "borders" e "margin" são propriedades públicas dela
//   - o fundo dela é um filho da classe PlasmaQuick::DialogBackground, com o sinal maskChanged()
//   - "restrictedPopupGeometry" (propriedade dinâmica) diz onde ela pode ficar
#pragma once

#include <QJSValue>
#include <QPointer>
#include <QQmlEngine>
#include <QQuickItem>
#include <QQuickWindow>
#include <QRectF>

class Moldura : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(QQuickItem *alvo READ alvo WRITE definirAlvo NOTIFY alvoMudou) // o item que o Plasma põe na janela
    Q_PROPERTY(bool ativa READ ativa WRITE definirAtiva NOTIFY ativaMudou)
    Q_PROPERTY(bool vestida READ vestida NOTIFY vestidaMudou)
    // a janela em que o Plasma mostrou o seletor não é a que se conhece: melhor deixar tudo nativo
    Q_PROPERTY(bool incompativel READ incompativel NOTIFY incompativelMudou)
    Q_PROPERTY(QRectF cartao READ cartao WRITE definirCartao NOTIFY cartaoMudou) // na janela
    Q_PROPERTY(qreal raio MEMBER m_raio NOTIFY cartaoMudou)
    Q_PROPERTY(bool vidro READ vidro WRITE definirVidro NOTIFY cartaoMudou)
    Q_PROPERTY(int sobraBaixo MEMBER m_sobraBaixo CONSTANT) // da sombra, abaixo do cartão
    Q_PROPERTY(int sobraLado MEMBER m_sobraLado CONSTANT)
    Q_PROPERTY(int lado READ lado WRITE definirLado NOTIFY cartaoMudou) // a sobra de verdade, menor num grupo largo

public:
    explicit Moldura(QObject *parent = nullptr);
    ~Moldura() override;

    QQuickItem *alvo() const { return m_alvo; }
    void definirAlvo(QQuickItem *item);
    bool ativa() const { return m_ativa; }
    void definirAtiva(bool sim);
    bool vestida() const { return m_janela; }
    bool incompativel() const { return m_incompativel; }
    QRectF cartao() const { return m_cartao; }
    void definirCartao(const QRectF &r);
    int lado() const { return m_lado; }
    void definirLado(int px);
    bool vidro() const { return m_vidro; }
    void definirVidro(bool sim);

    // completo | moldura | nativo, só da prova: ~/.config/serraos-prova-miniaturasrc [Prova] Modo
    Q_INVOKABLE static QString modo();
    // só do ensaio: finge que uma peça interna não existe ("Faltando": o nome dela, "midia" ou "janela")
    Q_INVOKABLE static QString faltando();
    // teclas na janela da Dock, só com ela em foco (nenhum atalho global): a função recebe a tecla e devolve se usou
    Q_INVOKABLE void aoTeclar(QQuickItem *item, const QJSValue &funcao);
    bool eventFilter(QObject *o, QEvent *e) override;

Q_SIGNALS:
    void alvoMudou();
    void ativaMudou();
    void vestidaMudou();
    void incompativelMudou();
    void cartaoMudou();

private Q_SLOTS:
    void conferir();
    void semBordas();
    void limites();
    void areaDaDock();
    void aplicar();

private:
    void vestir(QQuickWindow *janela);
    void despir();

    QPointer<QQuickItem> m_alvo;
    QPointer<QQuickWindow> m_janela;
    QPointer<QQuickItem> m_fundo;
    QPointer<QWindow> m_janelaDaDock;
    QJSValue m_aoTeclar;
    QVariant m_limitesDeAntes;
    QRectF m_cartao;
    qreal m_raio = 20;
    bool m_ativa = false, m_vidro = false, m_incompativel = false;
    int m_sobraBaixo = 52, m_sobraLado = 40, m_lado = 40;
};
