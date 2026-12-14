// SerraOS — Conector VPN
#include "conector.h"

#include <QAction>
#include <QDesktopServices>
#include <QDir>
#include <QFile>
#include <QFileInfo>
#include <QMenu>
#include <QProcess>
#include <QStandardPaths>
#include <QSystemTrayIcon>
#include <QUrl>

using namespace Qt::Literals::StringLiterals;

namespace {
const QString ARQ_ESTADO = u"/run/serraos-vpn/estado"_s;
const QString ARQ_CONF = u"/etc/serraos/vpn.conf"_s;
const QString AJUDA = u"/usr/lib/serraos/vpn-ajuda"_s;
const QString SERVICO = u"serraos-vpn.service"_s;
const QString CHROME = u"/usr/bin/google-chrome-stable"_s;
constexpr int MAX_TENTATIVAS = 3;

QString arquivoAutostart()
{
    return QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation)
        + u"/autostart/org.serraos.vpn.desktop"_s;
}
}

Conector::Conector(QObject *parent)
    : QObject(parent)
    , m_opcoes(u"serraos"_s, u"conector-vpn"_s)
{
    lerServidor();
    // o túnel é um serviço do sistema: o app só acompanha o arquivo de estado
    m_relogio.setInterval(1000);
    connect(&m_relogio, &QTimer::timeout, this, &Conector::verificar);
    m_relogio.start();
    verificar();
}

// ---------- servidor ----------

void Conector::lerServidor()
{
    QString host, realm;
    int porta = 10443;
    QFile f(ARQ_CONF);
    if (f.open(QIODevice::ReadOnly | QIODevice::Text)) {
        while (!f.atEnd()) {
            const QString linha = QString::fromUtf8(f.readLine()).trimmed();
            if (linha.startsWith(u'#'))
                continue;
            const qsizetype igual = linha.indexOf(u'=');
            if (igual < 0)
                continue;
            const QString chave = linha.left(igual).trimmed();
            const QString valor = linha.mid(igual + 1).trimmed();
            if (chave == "host"_L1)
                host = valor;
            else if (chave == "port"_L1)
                porta = valor.toInt();
            else if (chave == "realm"_L1)
                realm = valor;
        }
    }
    if (host != m_host || porta != m_porta || realm != m_realm) {
        m_host = host;
        m_porta = porta > 0 ? porta : 10443;
        m_realm = realm;
        Q_EMIT servidorMudou();
        atualizarBandeja();
    }
}

void Conector::salvarServidor(const QString &hostDigitado, int porta, const QString &realm)
{
    // aceita também o endereço colado como link (https://vpn.empresa.com.br:10443/...)
    QString host = hostDigitado.trimmed();
    if (host.contains(u"://"_s)) {
        const QUrl url(host);
        host = url.host();
        if (url.port() > 0)
            porta = url.port();
    } else if (host.count(u':') == 1) {
        const QStringList partes = host.split(u':');
        host = partes.at(0);
        if (partes.at(1).toInt() > 0)
            porta = partes.at(1).toInt();
    }
    host = host.section(u'/', 0, 0);

    auto *p = new QProcess(this);
    connect(p, &QProcess::finished, this, [this, p](int codigo, QProcess::ExitStatus status) {
        p->deleteLater();
        lerServidor();
        if (status == QProcess::NormalExit && codigo == 0) {
            Q_EMIT servidorGravado(true, QString());
        } else if (codigo == 126 || codigo == 127) {
            Q_EMIT servidorGravado(false, u"A senha não foi confirmada. Nada foi mudado."_s);
        } else {
            QString msg = QString::fromUtf8(p->readAllStandardError()).trimmed();
            msg.remove(u"vpn-ajuda: "_s);
            if (msg.contains(u"endereço"_s))
                msg = u"Endereço inválido. Use só o nome do servidor, por exemplo vpn.empresa.com.br."_s;
            else if (msg.contains(u"porta"_s))
                msg = u"Porta inválida (de 1 a 65535)."_s;
            else if (msg.contains(u"realm"_s))
                msg = u"Realm inválido (só letras, números, ponto, hífen e sublinhado)."_s;
            Q_EMIT servidorGravado(false, msg.isEmpty() ? u"Não foi possível gravar o servidor."_s : msg);
        }
    });
    p->start(u"pkexec"_s, {AJUDA, u"servidor"_s, host, QString::number(porta), realm.trimmed()});
}

// ---------- ligar e desligar ----------

void Conector::systemctl(const QString &verbo)
{
    auto *p = new QProcess(this);
    connect(p, &QProcess::finished, this, [this, p, verbo](int codigo, QProcess::ExitStatus status) {
        p->deleteLater();
        if (status == QProcess::NormalExit && codigo == 0)
            return;
        const QString erro = QString::fromUtf8(p->readAllStandardError()).trimmed();
        m_pedido = false;
        m_parando = false;
        mudarEstado(u"erro"_s, (verbo == "stop"_L1 ? u"Não consegui desligar a VPN. "_s : u"Não consegui ligar a VPN. "_s) + erro);
    });
    p->start(u"systemctl"_s, {u"--no-block"_s, verbo, SERVICO});
}

void Conector::conectar()
{
    if (!configurado()) {
        Q_EMIT mostrarJanela();
        return;
    }
    if (m_estado == "login"_L1) {  // já esperando o login: só reabre a página
        abrirLogin();
        return;
    }
    if (m_estado == "conectado"_L1 || m_estado == "iniciando"_L1)
        return;
    m_pedido = true;
    m_parando = false;
    m_loginAberto = false;
    m_urlLogin.clear();
    mudarEstado(u"iniciando"_s, QString());
    systemctl(u"start"_s);
}

void Conector::desconectar()
{
    if (m_estado == "desconectado"_L1)
        return;
    m_parando = true;
    m_pedido = false;
    m_tentativas = 0;
    if (m_estado == "erro"_L1 || m_estado == "certificado"_L1) {
        mudarEstado(u"desconectado"_s, QString());
        m_parando = false;
        return;
    }
    mudarEstado(u"parando"_s, QString());
    systemctl(u"stop"_s);
}

void Conector::abrirLogin()
{
    QString url = m_urlLogin;
    if (url.isEmpty() && configurado()) {
        url = u"https://%1:%2/remote/saml/start?redirect=1"_s.arg(m_host).arg(m_porta);
        if (!m_realm.isEmpty())
            url += u"&realm="_s + m_realm;
    }
    if (url.isEmpty())
        return;
    m_loginAberto = true;
    if (loginNoChrome() && QProcess::startDetached(CHROME, {url}))
        return;
    QDesktopServices::openUrl(QUrl(url));
}

void Conector::confiarCertificado()
{
    const QString sha = m_certificado;
    auto *p = new QProcess(this);
    connect(p, &QProcess::finished, this, [this, p](int codigo, QProcess::ExitStatus status) {
        p->deleteLater();
        if (status == QProcess::NormalExit && codigo == 0) {
            mudarEstado(u"desconectado"_s, QString());
            conectar();
        } else {
            mudarEstado(u"erro"_s, u"O certificado não foi gravado (senha não confirmada)."_s);
        }
    });
    p->start(u"pkexec"_s, {AJUDA, u"confiar"_s, sha});
}

void Conector::recusarCertificado()
{
    m_certificado.clear();
    mudarEstado(u"desconectado"_s, QString());
}

// ---------- acompanhar o túnel ----------

QString Conector::lerEstadoBruto()
{
    QFile f(ARQ_ESTADO);
    if (!f.open(QIODevice::ReadOnly | QIODevice::Text))
        return u"desconectado\n"_s;
    return QString::fromUtf8(f.readAll());
}

void Conector::verificar()
{
    const QFileInfo info(ARQ_ESTADO);
    if (!info.exists())
        return;  // nunca ligado desde que o PC iniciou
    const QDateTime quando = info.lastModified();
    if (quando == m_ultimaLeitura)
        return;
    const bool primeiraLeitura = !m_ultimaLeitura.isValid();
    m_ultimaLeitura = quando;

    const QStringList linhas = lerEstadoBruto().split(u'\n');
    const QString estado = linhas.value(0).trimmed();
    const QString detalhe = linhas.value(1).trimmed();
    if (estado.isEmpty())
        return;

    // app aberto com o túnel já de pé: o "desde" é a hora em que ele subiu
    if (primeiraLeitura && estado == "conectado"_L1) {
        m_ip = detalhe;
        m_desde = quando;
        m_estado = estado;
        m_detalhe.clear();
        Q_EMIT estadoMudou();
        atualizarBandeja();
        return;
    }
    // resultado antigo (de antes de o app abrir): não é motivo para avisar nada
    if (primeiraLeitura && estado != "login"_L1 && estado != "iniciando"_L1)
        return;
    mudarEstado(estado, detalhe);
}

void Conector::mudarEstado(const QString &estado, const QString &detalhe)
{
    const QString anterior = m_estado;
    const bool caiu = anterior == "conectado"_L1 && !m_parando
        && (estado == "desconectado"_L1 || estado == "erro"_L1);

    m_estado = estado;
    m_detalhe.clear();

    if (estado == "login"_L1) {
        m_urlLogin = detalhe;
        if (m_pedido && !m_loginAberto)
            abrirLogin();
    } else if (estado == "conectado"_L1) {
        m_ip = detalhe;
        m_desde = QDateTime::currentDateTime();
        m_tentativas = 0;
        m_pedido = false;
        avisar(u"VPN conectada"_s,
               m_ip.isEmpty() ? u"Você está na rede da empresa."_s
                              : u"Você está na rede da empresa (IP %1)."_s.arg(m_ip));
    } else if (estado == "certificado"_L1) {
        m_certificado = detalhe;
        m_pedido = false;
        Q_EMIT mostrarJanela();
    } else if (estado == "erro"_L1) {
        m_detalhe = traduzirErro(detalhe);
        if (m_parando) {  // erro ao desligar não interessa: desligou
            m_estado = u"desconectado"_s;
            m_detalhe.clear();
        } else if (m_pedido && !caiu) {
            avisar(u"A VPN não conectou"_s, m_detalhe);
        }
        m_pedido = false;
    } else if (estado == "desconectado"_L1) {
        m_pedido = false;
    }

    if (m_estado != "conectado"_L1) {
        m_desde = QDateTime();
        if (m_estado != "parando"_L1)
            m_ip.clear();
    }
    if (m_estado == "desconectado"_L1)
        m_parando = false;

    if (caiu) {
        const bool tentar = reconectarSozinho() && m_tentativas < MAX_TENTATIVAS;
        avisar(u"A VPN caiu"_s,
               tentar ? u"Reconectando… se o navegador pedir, faça o login de novo."_s
                      : u"Clique aqui para conectar de novo."_s);
        if (tentar) {
            ++m_tentativas;
            QTimer::singleShot(3000, this, [this] {
                if (m_estado == "desconectado"_L1 || m_estado == "erro"_L1)
                    conectar();
            });
        }
    }

    Q_EMIT estadoMudou();
    atualizarBandeja();
}

QString Conector::traduzirErro(const QString &bruto)
{
    const QString b = bruto.toLower();
    if (b == "sem-servidor"_L1)
        return u"O servidor da VPN ainda não foi configurado."_s;
    if (b.contains(u"getaddrinfo"_s))
        return u"Não encontrei o servidor. Confira o endereço e a conexão com a internet."_s;
    if (b.contains(u"connect:"_s) && b.contains(u"refused"_s))
        return u"O servidor recusou a conexão. Confira o endereço e a porta."_s;
    if (b.contains(u"connect:"_s) || b.contains(u"timed out"_s) || b.contains(u"no route"_s))
        return u"O servidor não respondeu. Confira o endereço, a porta e a internet."_s;
    if (b.contains(u"bind socket"_s))
        return u"A porta 8020 deste PC, usada para receber o login, está ocupada por outro programa."_s;
    if (b.contains(u"saml"_s))
        return u"O login no navegador não foi concluído. Tente de novo."_s;
    if (b.contains(u"authenticat"_s) || b.contains(u"permission denied"_s))
        return u"O servidor não aceitou o login. Tente de novo; se continuar, fale com a TI."_s;
    if (b.contains(u"pppd"_s))
        return u"O túnel foi interrompido pelo servidor ("_s + bruto + u")."_s;
    return bruto;
}

// ---------- opções ----------

bool Conector::reconectarSozinho() const
{
    return m_opcoes.value(u"reconectarSozinho"_s, true).toBool();
}

void Conector::setReconectarSozinho(bool v)
{
    m_opcoes.setValue(u"reconectarSozinho"_s, v);
    Q_EMIT opcoesMudaram();
}

bool Conector::abrirComSistema() const
{
    return QFile::exists(arquivoAutostart());
}

void Conector::setAbrirComSistema(bool v)
{
    const QString arq = arquivoAutostart();
    if (v) {
        QDir().mkpath(QFileInfo(arq).absolutePath());
        QFile f(arq);
        if (f.open(QIODevice::WriteOnly | QIODevice::Truncate | QIODevice::Text)) {
            f.write("[Desktop Entry]\n"
                    "Type=Application\n"
                    "Name=Conector VPN\n"
                    "Exec=serraos-vpn --bandeja\n"
                    "Icon=org.serraos.vpn\n"
                    "X-KDE-autostart-phase=2\n");
        }
    } else {
        QFile::remove(arq);
    }
    Q_EMIT opcoesMudaram();
}

bool Conector::chromeInstalado() const
{
    return QFileInfo(CHROME).isExecutable();
}

bool Conector::loginNoChrome() const
{
    return chromeInstalado() && m_opcoes.value(u"loginNoChrome"_s, true).toBool();
}

void Conector::setLoginNoChrome(bool v)
{
    m_opcoes.setValue(u"loginNoChrome"_s, v);
    Q_EMIT opcoesMudaram();
}

// ---------- bandeja e avisos ----------

void Conector::criarBandeja()
{
    if (m_bandeja || !QSystemTrayIcon::isSystemTrayAvailable())
        return;
    m_bandeja = new QSystemTrayIcon(this);
    m_menu = new QMenu();
    m_acaoConectar = m_menu->addAction(QString(), this, [this] {
        if (m_estado == "desconectado"_L1 || m_estado == "erro"_L1)
            conectar();
        else
            desconectar();
    });
    m_menu->addAction(QIcon::fromTheme(u"window"_s), u"Abrir o Conector VPN"_s, this, &Conector::mostrarJanela);
    m_menu->addSeparator();
    m_menu->addAction(QIcon::fromTheme(u"application-exit"_s), u"Fechar (a VPN continua como está)"_s, this, &Conector::sair);
    m_bandeja->setContextMenu(m_menu);
    connect(m_bandeja, &QSystemTrayIcon::activated, this, [this](QSystemTrayIcon::ActivationReason r) {
        if (r == QSystemTrayIcon::Trigger)
            Q_EMIT alternarJanela();
    });
    connect(m_bandeja, &QSystemTrayIcon::messageClicked, this, [this] {
        if (m_estado == "desconectado"_L1 || m_estado == "erro"_L1)
            conectar();
        else
            Q_EMIT mostrarJanela();
    });
    atualizarBandeja();
    m_bandeja->show();
}

bool Conector::temBandeja() const
{
    return m_bandeja != nullptr;
}

void Conector::atualizarBandeja()
{
    if (!m_bandeja)
        return;
    QString icone, texto, acao;
    if (m_estado == "conectado"_L1) {
        icone = u"conectado"_s;
        texto = u"VPN conectada"_s;
        acao = u"Desconectar"_s;
    } else if (m_estado == "iniciando"_L1 || m_estado == "login"_L1 || m_estado == "parando"_L1) {
        icone = u"aguardando"_s;
        texto = m_estado == "login"_L1 ? u"Aguardando o login no navegador"_s
              : m_estado == "parando"_L1 ? u"Desconectando…"_s : u"Conectando…"_s;
        acao = u"Cancelar"_s;
    } else if (m_estado == "erro"_L1 || m_estado == "certificado"_L1) {
        icone = u"erro"_s;
        texto = u"A VPN não conectou"_s;
        acao = u"Conectar"_s;
    } else {
        icone = u"desconectado"_s;
        texto = u"VPN desconectada"_s;
        acao = u"Conectar"_s;
    }
    m_bandeja->setIcon(QIcon(u":/icones/bandeja-%1.svg"_s.arg(icone)));
    m_bandeja->setToolTip(u"Conector VPN — "_s + texto);
    m_acaoConectar->setText(acao);
    m_acaoConectar->setEnabled(configurado() || acao != "Conectar"_L1);
}

void Conector::avisar(const QString &titulo, const QString &texto)
{
    if (m_bandeja)
        m_bandeja->showMessage(titulo, texto, QIcon::fromTheme(u"org.serraos.vpn"_s), 6000);
}
