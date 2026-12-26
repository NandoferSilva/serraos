// SerraOS — prova do calendário (0.1): a janela do calendário. É a mesma da Central de Controle (superfície
// própria, layer-shell, na camada dos painéis; fecha ao perder o foco ou com um clique em outra janela do
// Plasma, sem consumir esse clique), com duas diferenças: o cartão fica centralizado num ponto (a hora) em
// vez de preso à direita, e não há modo persistente. Na consolidação as duas viram uma só.
#pragma once

#include <QElapsedTimer>
#include <QPointer>
#include <QQmlEngine>
#include <QQuickItem>
#include <QQuickWindow>
#include <QRectF>
#include <QTimer>

class JanelaCalendario : public QQuickWindow
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(bool aberta READ aberta NOTIFY abertaMudou)
    Q_PROPERTY(QRectF cartao READ cartao WRITE definirCartao NOTIFY cartaoMudou) // na janela, em px lógicos
    Q_PROPERTY(int topo MEMBER m_topo NOTIFY medidasMudaram)       // do alto da tela ao cartão
    Q_PROPERTY(qreal centro MEMBER m_centro NOTIFY medidasMudaram) // meio do cartão, a partir da esquerda da tela
    Q_PROPERTY(int folga MEMBER m_folga NOTIFY medidasMudaram)     // distância mínima das laterais da tela

public:
    explicit JanelaCalendario(QWindow *parent = nullptr);

    bool aberta() const { return m_aberta; }
    QRectF cartao() const { return m_cartao; }
    void definirCartao(const QRectF &r);

    Q_INVOKABLE void abrir(QQuickItem *botao);
    Q_INVOKABLE void fechar(const QString &motivo);
    // o clique no próprio botão pode ter acabado de tirar o foco do painel: não reabrir
    Q_INVOKABLE bool acabouDeFechar() const;

    bool eventFilter(QObject *o, QEvent *e) override;

Q_SIGNALS:
    void abertaMudou();
    void cartaoMudou();
    void medidasMudaram();
    void abriu();
    void fechou(const QString &motivo);

private:
    void posicionar();
    void fecharAoSoltar(const QString &motivo);
    bool m_apertado = false;
    QString m_pendente;
    QTimer m_limite; // se o Plasma não receber o soltar (ex.: um menu tomou o mouse)
    bool m_aberta = false, m_ativaNestaAbertura = false;
    QRectF m_cartao;
    int m_topo = 44, m_folga = 11;
    qreal m_centro = 0;
    QPointer<QQuickItem> m_botao;
    QElapsedTimer m_fechadaHa;
};
