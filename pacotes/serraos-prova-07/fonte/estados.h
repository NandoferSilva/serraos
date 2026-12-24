// SerraOS — prova 0.7 · etapa 1: leitura dos estados que a Central de Controle mostra.
// SÓ LEITURA: este arquivo não tem nenhuma chamada que mude rede, Bluetooth, notificações, brilho,
// volume, sessão ou energia. Lê ao iniciar e depois acompanha por sinais; nada de consulta periódica.
//   rede: NetworkManagerQt · Bluetooth: BluezQt · volume: PulseAudioQt (bibliotecas públicas)
//   brilho: org.kde.ScreenBrightness · Não perturbe: org.freedesktop.Notifications (D-Bus)
// [Prova] Cenario em serraos-prova-07rc troca a leitura por dados de teste (só para as capturas).
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>

#include <QDBusPendingCallWatcher>
#include <QMap>
#include <QObject>
#include <QPointer>
#include <QQmlEngine>
#include <QVariantList>

namespace BluezQt
{
class Manager;
}
namespace PulseAudioQt
{
class Sink;
}

class Estados : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
    Q_PROPERTY(QString cenario READ cenario NOTIFY mudou)              // "" = leitura real
    // carregando | ethernet | wifi | outra | sem | indisponivel
    Q_PROPERTY(QString rede READ rede NOTIFY mudou)
    Q_PROPERTY(QString redeNome READ redeNome NOTIFY mudou)            // nome do Wi-Fi
    Q_PROPERTY(bool ethernetLigada READ ethernetLigada NOTIFY mudou)
    // carregando | ausente | desligado | ligado
    Q_PROPERTY(QString bluetooth READ bluetooth NOTIFY mudou)
    Q_PROPERTY(int bluetoothConectados READ bluetoothConectados NOTIFY mudou)
    Q_PROPERTY(QVariantList bluetoothAparelhos READ bluetoothAparelhos NOTIFY mudou) // [{nome, conectado, bateria}]
    Q_PROPERTY(bool notificacoes READ notificacoes NOTIFY mudou)       // serviço presente e lido
    Q_PROPERTY(bool naoPerturbe READ naoPerturbe NOTIFY mudou)         // estado efetivo
    Q_PROPERTY(bool naoPerturbeReal READ naoPerturbeReal NOTIFY mudou) // sem os dados de teste (símbolo do topo)
    Q_PROPERTY(bool temBrilho READ temBrilho NOTIFY mudou)
    Q_PROPERTY(int brilho READ brilho NOTIFY mudou)
    Q_PROPERTY(bool temVolume READ temVolume NOTIFY mudou)
    Q_PROPERTY(int volume READ volume NOTIFY mudou)                    // pode passar de 100
    Q_PROPERTY(bool mudo READ mudo NOTIFY mudou)
    Q_PROPERTY(QString impedimento READ impedimento NOTIFY mudou)      // só no cenário de teste

public:
    explicit Estados(QObject *parent = nullptr);
    ~Estados() override;

    QString cenario() const { return m_cenario; }
    QString rede() const { return d().rede; }
    QString redeNome() const { return d().redeNome; }
    bool ethernetLigada() const { return d().ethernet; }
    QString bluetooth() const { return d().bt; }
    int bluetoothConectados() const { return d().btConectados; }
    QVariantList bluetoothAparelhos() const { return d().btAparelhos; }
    bool notificacoes() const { return d().notif; }
    bool naoPerturbe() const { return d().notif && d().quieto; }
    bool naoPerturbeReal() const { return m_real.notif && m_real.quieto; }
    bool temBrilho() const { return d().brilho >= 0; }
    int brilho() const { return d().brilho; }
    bool temVolume() const { return d().volume >= 0; }
    int volume() const { return d().volume; }
    bool mudo() const { return d().mudo; }
    QString impedimento() const { return d().impedimento; }

    // qual monitor o painel usa (o brilho mostrado é o dele; sem correspondência, o primeiro)
    Q_INVOKABLE void usarTela(const QString &modelo);
    Q_INVOKABLE QString resumo() const;

Q_SIGNALS:
    void mudou();

private Q_SLOTS:
    void brilhoMudou(const QString &tela, int valor, const QString &cliente, const QString &contexto);
    void faixaMudou(const QString &tela, int maximo, int valor);
    void telaEntrou(const QString &tela);
    void telaSaiu(const QString &tela);
    void notificacoesMudaram(const QString &interface, const QVariantMap &novos, const QStringList &invalidos);

private:
    struct Dados {
        QString rede = QStringLiteral("carregando"), redeNome;
        bool ethernet = false;
        QString bt = QStringLiteral("carregando");
        int btConectados = 0;
        QVariantList btAparelhos;
        bool notif = false, quieto = false;
        int brilho = -1, volume = -1;
        bool mudo = false;
        QString impedimento;
        bool operator==(const Dados &) const = default;
    };
    struct Tela {
        QString nome;
        int valor = -1, maximo = 0;
    };
    const Dados &d() const { return m_cenario.isEmpty() ? m_real : m_teste; }
    void publicar(const Dados &novos, const char *origem);

    void iniciarRede();
    void lerRede();
    void iniciarBluetooth();
    void lerBluetooth();
    void iniciarNotificacoes();
    void lerNotificacoes();
    void iniciarBrilho();
    void lerTelas();
    void lerTela(const QString &tela);
    void publicarBrilho();
    void iniciarVolume();
    void trocarSaida(PulseAudioQt::Sink *saida);
    void lerVolume();
    void lerCenario();

    Dados m_real, m_teste;
    QString m_cenario;
    KSharedConfigPtr m_pref;
    KConfigWatcher::Ptr m_vigia;
    BluezQt::Manager *m_bt = nullptr;
    bool m_btPronto = false;
    QMap<QString, Tela> m_telas;
    QString m_modelo;
    QPointer<PulseAudioQt::Sink> m_saida;
};
