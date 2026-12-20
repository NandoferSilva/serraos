// SerraOS — Central de Aplicativos: abre e fecha as duas superfícies (escudo e central)
// e responde no D-Bus (org.serraos.Central), chamado pelo símbolo da Serra no painel
// (clique, ou a tecla Super, que o Plasma entrega ao lançador do painel).
#pragma once

#include <QElapsedTimer>
#include <QList>
#include <atomic>
#include <QObject>
#include <QPointer>
#include <QRectF>

class QQuickWindow;
class Apps;

class Central : public QObject
{
    Q_OBJECT
    Q_CLASSINFO("D-Bus Interface", "org.serraos.Central")
    Q_PROPERTY(bool aberta READ aberta NOTIFY abertaMudou)
    Q_PROPERTY(bool desfoque READ desfoque NOTIFY desfoqueMudou)

public:
    explicit Central(Apps *apps, QObject *pai = nullptr);
    void configurar(QQuickWindow *escudo, QQuickWindow *janela);

    bool aberta() const { return m_aberta; }
    bool desfoque() const { return m_desfoque; }

    // Região do cartão (em coordenadas da janela) que recebe o vidro fosco do KWin
    Q_INVOKABLE void definirCartao(qreal x, qreal y, qreal largura, qreal altura, qreal raio);

public Q_SLOTS:
    Q_SCRIPTABLE void Alternar();
    Q_SCRIPTABLE void Mostrar();
    Q_SCRIPTABLE void Fechar();
    Q_SCRIPTABLE bool Aberta() const { return m_aberta; }
    Q_SCRIPTABLE void Sair();
    // Milissegundos entre o pedido de abertura e o primeiro quadro na tela (última abertura)
    Q_SCRIPTABLE int TempoAbertura() const { return m_tempoAbertura; }
    // Instantes (relógio monotônico do sistema, em ms) do primeiro quadro de cada abertura,
    // separados por espaço: o "serraos-pure-glass medir" compara com o instante do Super.
    Q_SCRIPTABLE QString Quadros() const;

Q_SIGNALS:
    void abertaMudou();
    void desfoqueMudou();
    void abrindo(); // o QML limpa a busca e põe o foco nela

private:
    void aplicarDesfoque();
    void reiniciarSeAtualizada();

    Apps *m_apps;
    QPointer<QQuickWindow> m_escudo, m_janela;
    QRectF m_cartao;
    qreal m_raio = 0;
    bool m_aberta = false;
    bool m_desfoque = false;
    QElapsedTimer m_relogio;
    int m_tempoAbertura = -1;
    std::atomic<bool> m_medindo = false;
    QList<qint64> m_quadros;
    bool m_ativaNestaAbertura = false; // a janela já recebeu o teclado nesta abertura
    bool m_atualizada = false;         // o pacote foi atualizado: reiniciar quando fechar
};
