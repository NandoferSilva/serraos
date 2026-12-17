// SerraOS — Conector VPN: liga o serraos-vpn.service, acompanha o estado do túnel
// e cuida do login SAML no navegador, da reconexão e da bandeja.
#pragma once

#include <QDateTime>
#include <QObject>
#include <QSettings>
#include <QTimer>

class QSystemTrayIcon;
class QMenu;
class QAction;

class Conector : public QObject
{
    Q_OBJECT
    // desconectado | iniciando | login | conectado | certificado | erro | parando
    Q_PROPERTY(QString estado READ estado NOTIFY estadoMudou)
    Q_PROPERTY(QString detalhe READ detalhe NOTIFY estadoMudou)       // mensagem para a pessoa
    Q_PROPERTY(QString ip READ ip NOTIFY estadoMudou)
    Q_PROPERTY(QString certificado READ certificado NOTIFY estadoMudou) // impressão digital a conferir
    Q_PROPERTY(QDateTime conectadoDesde READ conectadoDesde NOTIFY estadoMudou)

    Q_PROPERTY(bool configurado READ configurado NOTIFY servidorMudou)
    Q_PROPERTY(QString host READ host NOTIFY servidorMudou)
    Q_PROPERTY(int porta READ porta NOTIFY servidorMudou)
    Q_PROPERTY(QString realm READ realm NOTIFY servidorMudou)

    Q_PROPERTY(bool reconectarSozinho READ reconectarSozinho WRITE setReconectarSozinho NOTIFY opcoesMudaram)
    Q_PROPERTY(bool abrirComSistema READ abrirComSistema WRITE setAbrirComSistema NOTIFY opcoesMudaram)
    Q_PROPERTY(bool loginNoChrome READ loginNoChrome WRITE setLoginNoChrome NOTIFY opcoesMudaram)
    Q_PROPERTY(bool chromeInstalado READ chromeInstalado CONSTANT)

public:
    explicit Conector(QObject *parent = nullptr);

    QString estado() const { return m_estado; }
    QString detalhe() const { return m_detalhe; }
    QString ip() const { return m_ip; }
    QString certificado() const { return m_certificado; }
    QDateTime conectadoDesde() const { return m_desde; }

    bool configurado() const { return !m_host.isEmpty(); }
    QString host() const { return m_host; }
    int porta() const { return m_porta; }
    QString realm() const { return m_realm; }

    bool reconectarSozinho() const;
    void setReconectarSozinho(bool v);
    bool abrirComSistema() const;
    void setAbrirComSistema(bool v);
    bool loginNoChrome() const;
    void setLoginNoChrome(bool v);
    bool chromeInstalado() const;

    void criarBandeja();
    bool temBandeja() const;

    Q_INVOKABLE void conectar();
    Q_INVOKABLE void desconectar();
    Q_INVOKABLE void abrirLogin();
    // grava o servidor (pkexec: pede a senha de administrador); responde em servidorGravado
    Q_INVOKABLE void salvarServidor(const QString &host, int porta, const QString &realm);
    Q_INVOKABLE void confiarCertificado();
    Q_INVOKABLE void recusarCertificado();

    // linha de comando (--estado)
    static QString lerEstadoBruto();

Q_SIGNALS:
    void estadoMudou();
    void servidorMudou();
    void opcoesMudaram();
    void servidorGravado(bool ok, const QString &mensagem);
    void mostrarJanela();
    void alternarJanela();
    void sair();

private:
    void lerServidor();
    void verificar();
    void mudarEstado(const QString &estado, const QString &detalhe);
    void atualizarBandeja();
    void avisar(const QString &titulo, const QString &texto);
    void systemctl(const QString &verbo);
    static QString traduzirErro(const QString &bruto);

    QString m_estado = QStringLiteral("desconectado");
    QString m_detalhe;
    QString m_ip;
    QString m_certificado;
    QString m_urlLogin;
    QDateTime m_desde;

    QString m_host;
    int m_porta = 10443;
    QString m_realm;

    QSettings m_opcoes;
    QTimer m_relogio;
    QDateTime m_ultimaLeitura;   // horário do arquivo de estado já processado
    bool m_pedido = false;       // a pessoa (ou a reconexão) pediu para conectar
    bool m_parando = false;      // a pessoa pediu para desconectar
    bool m_loginAberto = false;  // página de login já aberta nesta tentativa
    int m_tentativas = 0;        // reconexões seguidas sem sucesso

    QSystemTrayIcon *m_bandeja = nullptr;
    QMenu *m_menu = nullptr;
    QAction *m_acaoConectar = nullptr;
};
