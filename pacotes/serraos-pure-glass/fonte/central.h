// SerraOS — Central de Aplicativos: abre e fecha as duas superfícies (escudo e central)
// e responde no D-Bus (org.serraos.Central), chamado pelo símbolo da Serra no painel
// (clique, ou a tecla Super, que o Plasma entrega ao lançador do painel).
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>
#include <QColor>
#include <QElapsedTimer>
#include <QJsonObject>
#include <QVariantMap>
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
    // a tabela do material (objeto "central-aplicativos" do JSON); o QML escolhe por tema e nível
    Q_PROPERTY(QVariantMap material READ material NOTIFY materialMudou)
    // ApoioLeitura=false no arquivo desliga os apoios (só para comparar nos testes)
    Q_PROPERTY(bool apoioLigado READ apoioLigado NOTIFY materialMudou)
    // SERRAOS_CENTRAL_SEM_TEXTO=1: textos invisíveis, para medir o fundo atrás deles nos testes
    Q_PROPERTY(bool semTexto READ semTexto NOTIFY materialMudou)

public:
    explicit Central(Apps *apps, QObject *pai = nullptr);
    void configurar(QQuickWindow *escudo, QQuickWindow *janela);

    bool aberta() const { return m_aberta; }
    bool desfoque() const { return m_desfoque; }
    QString transparencia() const { return m_transparencia; }
    QVariantMap material() const { return m_material; }
    bool apoioLigado() const { return m_apoioLigado; }
    bool semTexto() const { return m_semTexto; }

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
    QVariantMap m_material;
    bool m_apoioLigado = true;
    bool m_semTexto = false;
};
