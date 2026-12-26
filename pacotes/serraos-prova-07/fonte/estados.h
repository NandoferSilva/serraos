// SerraOS — prova 0.7 · etapa 3: estados que a Central de Controle mostra, e os pedidos de volume,
// brilho e Bluetooth. Lê ao iniciar e depois acompanha por sinais; nada de consulta periódica.
// Escreve só nas funções "pedir…" e em alternarPeloPlasma, chamadas por um gesto do usuário e recusadas
// com dados de teste. A rede é só leitura. No Bluetooth: ligar ou desligar o rádio e conectar ou
// desconectar um aparelho já pareado; nunca parear, remover ou mudar a confiança.
//   rede: NetworkManagerQt · Bluetooth: BluezQt · volume: PulseAudioQt (bibliotecas públicas)
//   brilho: org.kde.ScreenBrightness · Não perturbe: org.freedesktop.Notifications (D-Bus)
//   impedimentos de energia: org.freedesktop.login1 · saída em andamento: org.kde.Shutdown e
//   org.kde.ksmserver · tela bloqueada: org.freedesktop.ScreenSaver
// [Prova] Cenario em serraos-prova-07rc troca a leitura por dados de teste (só para as capturas).
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>

#include <QDBusPendingCallWatcher>
#include <QMap>
#include <QObject>
#include <QPointer>
#include <QQmlEngine>
#include <QTimer>
#include <QVariantList>

namespace BluezQt
{
class Manager;
class PendingCall;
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
    Q_PROPERTY(QVariantList bluetoothAparelhos READ bluetoothAparelhos NOTIFY mudou) // [{ubi, nome, conectado, bateria, pedido, falha}]
    Q_PROPERTY(QString bluetoothPedido READ bluetoothPedido NOTIFY mudou) // "" | ligando | desligando | falha
    Q_PROPERTY(bool notificacoes READ notificacoes NOTIFY mudou)       // serviço presente e lido
    Q_PROPERTY(bool naoPerturbe READ naoPerturbe NOTIFY mudou)         // estado efetivo
    Q_PROPERTY(bool naoPerturbeReal READ naoPerturbeReal NOTIFY mudou) // sem os dados de teste (símbolo do topo)
    Q_PROPERTY(bool temBrilho READ temBrilho NOTIFY mudou)
    Q_PROPERTY(int brilho READ brilho NOTIFY mudou)
    Q_PROPERTY(bool temVolume READ temVolume NOTIFY mudou)
    Q_PROPERTY(int volume READ volume NOTIFY mudou)                    // pode passar de 100
    Q_PROPERTY(bool mudo READ mudo NOTIFY mudou)
    Q_PROPERTY(QString impedimento READ impedimento NOTIFY mudou)      // só no cenário de teste
    // quem está impedindo, segundo o logind (vazio = ninguém)
    Q_PROPERTY(QString impedeDesligar READ impedeDesligar NOTIFY energiaMudou)
    Q_PROPERTY(QString impedeSuspender READ impedeSuspender NOTIFY energiaMudou)
    Q_PROPERTY(bool bloqueada READ bloqueada NOTIFY bloqueadaMudou)    // tela bloqueada
    Q_PROPERTY(bool saindo READ saindo NOTIFY saindoMudou)            // um pedido de saída ainda corre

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
    QString bluetoothPedido() const { return d().btPedido; }
    bool notificacoes() const { return d().notif; }
    bool naoPerturbe() const { return d().notif && d().quieto; }
    bool naoPerturbeReal() const { return m_real.notif && m_real.quieto; }
    bool temBrilho() const { return d().brilho >= 0; }
    int brilho() const { return d().brilho; }
    bool temVolume() const { return d().volume >= 0; }
    int volume() const { return d().volume; }
    bool mudo() const { return d().mudo; }
    QString impedimento() const { return d().impedimento; }

    QString impedeDesligar() const { return m_impedeDesligar; }
    QString impedeSuspender() const { return m_impedeSuspender; }
    bool saindo() const { return m_saindo; }
    bool bloqueada() const { return m_bloqueada; }

    // ---- pedidos (só por gesto do usuário)
    Q_INVOKABLE void pedirVolume(int porcento);   // saída padrão; não mexe no mudo
    Q_INVOKABLE void pedirMudo(bool mudo);        // não mexe no volume
    Q_INVOKABLE void pedirBrilho(int porcento);   // a tela mostrada
    Q_INVOKABLE void pedirBluetooth(bool ligar);  // o rádio, como o miniaplicativo do Plasma
    Q_INVOKABLE void pedirAparelho(const QString &ubi, bool conectar);
    Q_INVOKABLE void esquecerFalhasBluetooth();   // ao abrir a página de novo
    // o alternador do próprio Plasma; o único que desfaz o automático por tela cheia ou espelhada
    Q_INVOKABLE void alternarPeloPlasma();
    Q_INVOKABLE void lerImpedimentos();
    // pergunta ao ksmserver se a sessão ainda está saindo; responde em sessaoRespondeu: "sim", "nao" ou ""
    Q_INVOKABLE void perguntarSessao(int pedido);

    // qual monitor o painel usa (o brilho mostrado é o dele; sem correspondência, o primeiro)
    Q_INVOKABLE void usarTela(const QString &modelo);
    Q_INVOKABLE QString resumo() const;

Q_SIGNALS:
    void mudou();
    void energiaMudou();
    void saindoMudou();
    void bloqueadaMudou();
    void medirPedido();                // [Prova] escrever no diário onde está cada controle
    void sessaoRespondeu(int pedido, const QString &resposta);

private Q_SLOTS:
    void brilhoMudou(const QString &tela, int valor, const QString &cliente, const QString &contexto);
    void faixaMudou(const QString &tela, int maximo, int valor);
    void telaEntrou(const QString &tela);
    void telaSaiu(const QString &tela);
    void bloqueioMudou(bool sim);
    void logindMudou(const QString &interface, const QVariantMap &novos, const QStringList &invalidos);
    void notificacoesMudaram(const QString &interface, const QVariantMap &novos, const QStringList &invalidos);

private:
    struct Dados {
        QString rede = QStringLiteral("carregando"), redeNome;
        bool ethernet = false;
        QString bt = QStringLiteral("carregando");
        int btConectados = 0;
        QVariantList btAparelhos;
        QString btPedido;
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
    void bloqueioBluetoothMudou(bool bloqueado);
    void encerrarPedidoBluetooth(const QString &erro);
    void aparelhoRespondeu(const QString &ubi, quint64 numero, const QString &erro);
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
    void iniciarEnergia();
    void anotar(const QString &ordem); // uma linha no diário por gesto, com o último valor

    Dados m_real, m_teste;
    QString m_cenario;
    KSharedConfigPtr m_pref;
    KConfigWatcher::Ptr m_vigia;
    BluezQt::Manager *m_bt = nullptr;
    bool m_btPronto = false;
    struct PedidoAparelho {
        QString tipo;                  // conectando | desconectando | falha-conectar | falha-desconectar
        quint64 numero = 0;            // respostas de um pedido anterior não valem
        qint64 inicio = 0;
    };
    QMap<QString, PedidoAparelho> m_btAparelhos; // por aparelho (ubi)
    quint64 m_btNumero = 0;
    QString m_btPedido;                // do rádio
    qint64 m_btInicio = 0;
    QTimer m_btEspera;                 // só o limite para dizer que não veio confirmação
    QMap<QString, Tela> m_telas;
    QString m_modelo, m_medida;
    QString m_tela;                    // a do brilho mostrado
    quint64 m_pedidoBrilho = 0;        // o último pedido nosso; respostas de anteriores não contam
    QString m_impedeDesligar, m_impedeSuspender;
    bool m_saindo = false, m_bloqueada = false;
    QTimer m_anotacao;
    QString m_ordem;
    int m_escritas = 0;
    QPointer<PulseAudioQt::Sink> m_saida;
};
