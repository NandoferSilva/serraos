// SerraOS — Central de Controle (0.7): a janela da Central de Controle. Superfície própria (layer-shell, na
// camada dos painéis: fica abaixo de um aplicativo em tela cheia ativo), presa ao canto superior
// direito do monitor do botão. Só existe enquanto está aberta. A sobra em volta do cartão é da
// sombra e não recebe cliques (máscara de entrada). Fecha ao perder o foco ou com um clique em
// outra janela do Plasma (topo, Dock, área de trabalho), sem consumir esse clique: com o botão do
// mouse apertado, espera soltar (fechar no meio do gesto fazia o Plasma perder o clique da Dock).
// Persistente (aviso de saída, r4): perder o foco ou clicar fora não fecha. Discreta: aparece sem
// receber o foco nem o teclado; focar() dá os dois depois, quando o usuário pede.
#pragma once

#include <QElapsedTimer>
#include <QPointer>
#include <QQmlEngine>
#include <QQuickItem>
#include <QQuickWindow>
#include <QRectF>
#include <QTimer>

class JanelaControle : public QQuickWindow
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(bool aberta READ aberta NOTIFY abertaMudou)
    Q_PROPERTY(bool persistente MEMBER m_persistente NOTIFY persistenteMudou)
    Q_PROPERTY(QRectF cartao READ cartao WRITE definirCartao NOTIFY cartaoMudou) // na janela, em px lógicos
    Q_PROPERTY(int topo MEMBER m_topo NOTIFY medidasMudaram)       // do alto da tela ao cartão
    Q_PROPERTY(int lateral MEMBER m_lateral NOTIFY medidasMudaram) // do cartão à direita da tela

public:
    explicit JanelaControle(QWindow *parent = nullptr);

    bool aberta() const { return m_aberta; }
    QRectF cartao() const { return m_cartao; }
    void definirCartao(const QRectF &r);

    Q_INVOKABLE void abrir(QQuickItem *botao, bool discreta = false);
    Q_INVOKABLE void focar();
    Q_INVOKABLE void fechar(const QString &motivo);
    // o clique no próprio botão pode ter acabado de tirar o foco do painel: não reabrir
    Q_INVOKABLE bool acabouDeFechar() const;

    bool eventFilter(QObject *o, QEvent *e) override;

Q_SIGNALS:
    void abertaMudou();
    void persistenteMudou();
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
    bool m_persistente = false;
    bool m_aberta = false, m_ativaNestaAbertura = false;
    QRectF m_cartao;
    int m_topo = 44, m_lateral = 15;
    QPointer<QQuickItem> m_botao;
    QElapsedTimer m_fechadaHa;
};
