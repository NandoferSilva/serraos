// SerraOS — Pure Glass 0.6 · r6: clima do topo. Usa a mesma fonte de dados do miniaplicativo de clima
// do KDE (as "ions" do Plasma 6.8, no SerraOS a serraos_openmeteo) e o mesmo local já gravado.
// Uma consulta a cada 15 minutos, e outra quando a rede volta. Sem rede e sem dados recentes,
// o estado vira "indisponível".
#pragma once

#include <QDateTime>
#include <QObject>
#include <QQmlEngine>
#include <QThread>
#include <QTimer>
#include <QVariant>

#include <memory>

class Ion;
class Forecast;

class Clima : public QObject
{
    Q_OBJECT
    QML_ELEMENT

    Q_PROPERTY(QString provedor READ provedor WRITE definirProvedor NOTIFY configuracaoMudou)
    Q_PROPERTY(QString lugar READ lugar WRITE definirLugar NOTIFY configuracaoMudou) // placeInfo
    Q_PROPERTY(int intervalo READ intervalo WRITE definirIntervalo NOTIFY configuracaoMudou) // minutos
    Q_PROPERTY(bool fahrenheit MEMBER m_fahrenheit NOTIFY configuracaoMudou)

    Q_PROPERTY(Estado estado READ estado NOTIFY mudou)
    Q_PROPERTY(QVariant temperatura READ temperatura NOTIFY mudou)
    Q_PROPERTY(QString icone READ icone NOTIFY mudou)
    Q_PROPERTY(QString condicao READ condicao NOTIFY mudou)
    Q_PROPERTY(QVariant maxima READ maxima NOTIFY mudou)
    Q_PROPERTY(QVariant minima READ minima NOTIFY mudou)
    Q_PROPERTY(QString local READ local NOTIFY mudou)
    Q_PROPERTY(QString credito READ credito NOTIFY mudou)
    Q_PROPERTY(QDateTime atualizado READ atualizado NOTIFY mudou)

public:
    enum Estado {
        Configurar = 0,
        Carregando,
        Pronto,
        Indisponivel,
    };
    Q_ENUM(Estado)

    explicit Clima(QObject *parent = nullptr);
    ~Clima() override;

    QString provedor() const { return m_provedor; }
    QString lugar() const { return m_lugar; }
    int intervalo() const { return m_intervalo; }
    void definirProvedor(const QString &p);
    void definirLugar(const QString &l);
    void definirIntervalo(int minutos);

    Estado estado() const { return m_estado; }
    QVariant temperatura() const { return m_temperatura; }
    QString icone() const { return m_icone; }
    QString condicao() const { return m_condicao; }
    QVariant maxima() const { return m_maxima; }
    QVariant minima() const { return m_minima; }
    QString local() const { return m_local; }
    QString credito() const { return m_credito; }
    QDateTime atualizado() const { return m_atualizado; }

    Q_INVOKABLE void atualizar();
    // procura locais pela fonte configurada; responde em "locais"
    Q_INVOKABLE void buscar(const QString &texto);

Q_SIGNALS:
    void mudou();
    void configuracaoMudou();
    void locais(const QVariantList &lista);

private:
    void vigiarRede();
    bool m_vigiandoRede = false;
    bool m_jaAvisou = false;
    bool carregarFonte();
    void recebido(const std::shared_ptr<Forecast> &previsao);
    void falhou();
    void conferirValidade();

    QString m_provedor = QStringLiteral("serraos_openmeteo"), m_lugar;
    int m_intervalo = 15;
    bool m_fahrenheit = false;
    Estado m_estado = Configurar;
    QVariant m_temperatura, m_maxima, m_minima;
    QString m_icone, m_condicao, m_local, m_credito;
    QDateTime m_atualizado;
    bool m_ocupado = false;

    std::shared_ptr<Ion> m_fonte;
    QString m_fonteCarregada;
    QThread m_linha;
    QTimer m_relogio, m_limite;
};
