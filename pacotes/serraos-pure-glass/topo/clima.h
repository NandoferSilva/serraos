// SerraOS — Pure Glass 0.6 · r6: clima do topo. Usa a mesma fonte de dados do miniaplicativo de clima
// do KDE (as "ions" do Plasma 6.8, no SerraOS a serraos_openmeteo) e o mesmo local já gravado.
// Uma consulta a cada 15 minutos, e outra quando a rede volta. Sem rede e sem dados recentes,
// o estado vira "indisponível".
// 0.7.18: as próximas horas, quando a fonte as traz na mesma consulta; a última leitura continua disponível para o
// painel dizer de quando é; e a resposta pedida para uma cidade nunca é usada para outra.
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
    Q_PROPERTY(bool semRede READ semRede NOTIFY mudou)
    Q_PROPERTY(bool atrasado READ atrasado NOTIFY mudou)      // a última tentativa falhou, ou não há rede: o que se vê é de antes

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
    bool semRede() const;
    bool atrasado() const { return m_falhou || semRede(); }

    // as próximas quatro horas cheias, a contar de agora: [{hora, temperatura, icone, condicao}]. Vazia se faltar
    // alguma ou se os dados não forem os de agora
    Q_INVOKABLE QVariantList proximas() const;
    Q_INVOKABLE void conferirValidade();

    Q_INVOKABLE void atualizar();
    // procura locais pela fonte configurada; responde em "locais"
    Q_INVOKABLE void buscar(const QString &texto);

Q_SIGNALS:
    void mudou();
    void configuracaoMudou();
    void locais(const QVariantList &lista, bool falhou);

private:
    void vigiarRede();
    bool m_vigiandoRede = false;
    bool m_jaAvisou = false;
    bool carregarFonte();
    void esquecer();
    void recebido(const std::shared_ptr<Forecast> &previsao);
    void falhou();

    QString m_provedor = QStringLiteral("serraos_openmeteo"), m_lugar;
    int m_intervalo = 15;
    bool m_fahrenheit = false;
    Estado m_estado = Configurar;
    QVariant m_temperatura, m_maxima, m_minima;
    QString m_icone, m_condicao, m_local, m_credito;
    QDateTime m_atualizado;
    bool m_ocupado = false, m_falhou = false;
    int m_vez = 0, m_busca = 0; // só a resposta do último pedido vale
    QVariantList m_horas;

    std::shared_ptr<Ion> m_fonte;
    QString m_fonteCarregada;
    QThread m_linha;
    QTimer m_relogio, m_limite;
};
