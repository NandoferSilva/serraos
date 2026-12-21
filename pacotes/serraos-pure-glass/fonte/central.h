// SerraOS — Central de Aplicativos: abre e fecha as duas superfícies (escudo e central)
// e responde no D-Bus (org.serraos.Central), chamado pelo símbolo da Serra no painel
// (clique, ou a tecla Super, que o Plasma entrega ao lançador do painel).
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>
#include <QColor>
#include <QElapsedTimer>
#include <QJsonObject>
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
    // Material da Central (tabela em /usr/share/serraos/pure-glass/materiais.json) e o nível
    // de transparência escolhido pelo usuário (~/.config/serraos-pure-glassrc, [Materiais])
    Q_PROPERTY(QString transparencia READ transparencia NOTIFY materialMudou)
    Q_PROPERTY(QColor vidroClaro READ vidroClaro NOTIFY materialMudou)
    Q_PROPERTY(QColor vidroEscuro READ vidroEscuro NOTIFY materialMudou)
    Q_PROPERTY(QColor solidoClaro READ solidoClaro NOTIFY materialMudou)
    Q_PROPERTY(QColor solidoEscuro READ solidoEscuro NOTIFY materialMudou)
    Q_PROPERTY(qreal alfaClaro READ alfaClaro NOTIFY materialMudou)
    Q_PROPERTY(qreal alfaEscuro READ alfaEscuro NOTIFY materialMudou)
    Q_PROPERTY(qreal apoioClaro READ apoioClaro NOTIFY materialMudou)
    Q_PROPERTY(qreal apoioEscuro READ apoioEscuro NOTIFY materialMudou)

public:
    explicit Central(Apps *apps, QObject *pai = nullptr);
    void configurar(QQuickWindow *escudo, QQuickWindow *janela);

    bool aberta() const { return m_aberta; }
    bool desfoque() const { return m_desfoque; }
    QString transparencia() const { return m_transparencia; }
    QColor vidroClaro() const { return m_vidro[0]; }
    QColor vidroEscuro() const { return m_vidro[1]; }
    QColor solidoClaro() const { return m_solido[0]; }
    QColor solidoEscuro() const { return m_solido[1]; }
    qreal alfaClaro() const { return m_alfa[0]; }
    qreal alfaEscuro() const { return m_alfa[1]; }
    qreal apoioClaro() const { return m_apoio[0]; }
    qreal apoioEscuro() const { return m_apoio[1]; }

    // Região do cartão (em coordenadas da janela) que recebe o vidro fosco do KWin
    Q_INVOKABLE void definirCartao(qreal x, qreal y, qreal largura, qreal altura, qreal raio);

public Q_SLOTS:
    Q_SCRIPTABLE void Alternar();
    Q_SCRIPTABLE void Mostrar();
    Q_SCRIPTABLE void Fechar();
    Q_SCRIPTABLE bool Aberta() const { return m_aberta; }
    Q_SCRIPTABLE void Sair();
    Q_SCRIPTABLE QString Transparencia() const { return m_transparencia; }
    // Milissegundos entre o pedido de abertura e o primeiro quadro na tela (última abertura)
    Q_SCRIPTABLE int TempoAbertura() const { return m_tempoAbertura; }
    // Instantes (relógio monotônico do sistema, em ms) do primeiro quadro de cada abertura,
    // separados por espaço: o "serraos-pure-glass medir" compara com o instante do Super.
    Q_SCRIPTABLE QString Quadros() const;

Q_SIGNALS:
    void abertaMudou();
    void desfoqueMudou();
    void materialMudou();
    void abrindo(); // o QML limpa a busca e põe o foco nela

private:
    void aplicarDesfoque();
    void reiniciarSeAtualizada();
    void lerMaterial();
    bool desfoqueDisponivel() const;
    bool vidroLigado() const { return m_desfoque && m_transparencia != QLatin1String("off"); }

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
    QJsonObject m_tabela;              // materiais.json
    KSharedConfigPtr m_preferencia;
    KConfigWatcher::Ptr m_vigia;
    QString m_transparencia;
    QColor m_vidro[2], m_solido[2];    // [0] claro, [1] escuro
    qreal m_alfa[2] = {1, 1};
    qreal m_apoio[2] = {0, 0};
};
