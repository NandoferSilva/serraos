// SerraOS — Central de Aparência: aplica as escolhas no Plasma, na hora.
//
// Tema: o Plasma já troca claro/escuro sozinho pelo pôr do sol (AutomaticLookAndFeel);
//       no claro ou escuro fixo, desligamos isso e aplicamos o tema global do SerraOS.
// Papel de parede: o mesmo script que o plasma-apply-wallpaperimage usa, mais a tela de bloqueio.
// Texto: muda o tamanho das fontes do KDE e avisa os apps abertos.
#include "aparencia.h"

#include <QFile>
#include <QJsonArray>
#include <QJsonDocument>
#include <QJsonObject>

#include <KConfigGroup>
#include <QDBusConnection>
#include <QDBusMessage>
#include <QDBusMetaType>
#include <QDir>
#include <QFile>
#include <QFileInfo>
#include <QFont>
#include <QJsonDocument>
#include <QJsonObject>
#include <QProcess>

using namespace Qt::Literals::StringLiterals;

namespace
{
const QString kClaro = u"org.serraos.claro"_s;
const QString kEscuro = u"org.serraos.escuro"_s;
const QString kPastaPapeis = u"/usr/share/wallpapers"_s;
const QString kFontePadrao = u"Inter,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"_s;
using MapaMudancas = QHash<QString, QByteArrayList>;
}

Aparencia::Aparencia(QObject *parent)
    : QObject(parent)
    , m_kdeglobals(KSharedConfig::openConfig(u"kdeglobals"_s))
{
    qDBusRegisterMetaType<QByteArrayList>();
    qDBusRegisterMetaType<MapaMudancas>();

    // Se o tema ou o texto mudarem por fora (troca automática no pôr do sol,
    // Configurações do Sistema), a tela acompanha
    m_vigia = KConfigWatcher::create(m_kdeglobals);
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this](const KConfigGroup &grupo, const QByteArrayList &) {
        if (grupo.name() == "KDE"_L1) {
            Q_EMIT temaMudou();
        } else if (grupo.name() == "General"_L1) {
            Q_EMIT tamanhoMudou();
            Q_EMIT temaMudou(); // o esquema de cores também mora aqui
        }
    });

    // Transparência do Pure Glass: a escolha pode mudar por fora (linha de comando, outro
    // programa); o aviso do KConfig mantém a tela em dia, sem consultas periódicas
    m_pureGlass = KSharedConfig::openConfig(u"serraos-pure-glassrc"_s, KConfig::SimpleConfig);
    m_vigiaPureGlass = KConfigWatcher::create(m_pureGlass);
    connect(m_vigiaPureGlass.data(), &KConfigWatcher::configChanged, this, [this](const KConfigGroup &grupo) {
        if (grupo.name() == "Materiais"_L1) {
            m_pureGlass->reparseConfiguration();
            Q_EMIT transparenciaMudou();
        }
    });

    carregarPapeis();
    lerPapelAtual();
    carregarMateriais();
}

// ---------- transparência (Pure Glass) ----------

void Aparencia::carregarMateriais()
{
    QFile arquivo(u"/usr/share/serraos/pure-glass/materiais.json"_s);
    if (!arquivo.open(QIODevice::ReadOnly)) {
        return; // Pure Glass não instalado: a seção não aparece
    }
    const QJsonObject tabela = QJsonDocument::fromJson(arquivo.readAll()).object();
    m_nivelPadrao = tabela.value(u"padrao"_s).toString(u"medium"_s);
    m_niveis = tabela.value(u"niveis"_s).toArray().toVariantList();
    m_materialCentral = tabela.value(u"materiais"_s).toObject().value(u"central-aplicativos"_s).toObject().toVariantMap();
}

QString Aparencia::transparencia() const
{
    return KConfigGroup(m_pureGlass, u"Materiais"_s).readEntry("Transparencia", m_nivelPadrao);
}

bool Aparencia::definirTransparencia(const QString &nivel)
{
    bool conhecido = false;
    for (const QVariant &n : std::as_const(m_niveis)) {
        conhecido |= n.toMap().value(u"id"_s).toString() == nivel;
    }
    if (!conhecido) {
        return false;
    }
    // salva só o nível escolhido, por usuário, e avisa quem estiver ouvindo (a Central)
    KConfigGroup grupo(m_pureGlass, u"Materiais"_s);
    grupo.writeEntry("Transparencia", nivel, KConfig::Notify);
    const bool gravou = m_pureGlass->sync();
    qInfo("Central de Aparência: transparência %s (%s)", qPrintable(nivel), gravou ? "gravada" : "FALHOU ao gravar");
    Q_EMIT transparenciaMudou();
    return true;
}

// ---------- tema ----------

QString Aparencia::tema() const
{
    const KConfigGroup kde(m_kdeglobals, u"KDE"_s);
    if (kde.readEntry("AutomaticLookAndFeel", false)) {
        return u"auto"_s;
    }
    return kde.readEntry("LookAndFeelPackage", kClaro) == kEscuro ? u"escuro"_s : u"claro"_s;
}

bool Aparencia::escuroAgora() const
{
    const KConfigGroup kde(m_kdeglobals, u"KDE"_s);
    return kde.readEntry("LookAndFeelPackage", kClaro) == kEscuro;
}

void Aparencia::definirTema(const QString &novo)
{
    KConfigGroup kde(m_kdeglobals, u"KDE"_s);
    const bool automatico = (novo == "auto"_L1);
    kde.writeEntry("AutomaticLookAndFeel", automatico, KConfig::Notify);
    kde.writeEntry("DefaultLightLookAndFeel", kClaro, KConfig::Notify);
    kde.writeEntry("DefaultDarkLookAndFeel", kEscuro, KConfig::Notify);
    m_kdeglobals->sync();
    // garante o aviso mesmo se o valor gravado for igual ao padrão do sistema:
    // no automático, o próprio Plasma aplica na hora o tema certo para o horário
    avisarMudanca(u"kdeglobals"_s, u"KDE"_s, {"AutomaticLookAndFeel", "DefaultLightLookAndFeel", "DefaultDarkLookAndFeel"});

    if (!automatico) {
        QProcess::startDetached(u"plasma-apply-lookandfeel"_s, {u"-a"_s, novo == "escuro"_L1 ? kEscuro : kClaro});
    }
    Q_EMIT temaMudou();
}

// ---------- papel de parede ----------

void Aparencia::carregarPapeis()
{
    const QDir pasta(kPastaPapeis);
    const QStringList dirs = pasta.entryList({u"SerraOS-*"_s}, QDir::Dirs | QDir::NoDotAndDotDot, QDir::Name);
    for (const QString &d : dirs) {
        const QString base = pasta.filePath(d) + u'/';
        QString nome = d.mid(8);
        QFile meta(base + u"metadata.json"_s);
        if (meta.open(QIODevice::ReadOnly)) {
            const QJsonObject plugin = QJsonDocument::fromJson(meta.readAll()).object().value("KPlugin"_L1).toObject();
            nome = plugin.value("Name"_L1).toString(nome);
        }
        auto imagem = [&base](const QString &sub) -> QString {
            for (const QString &arq : {u"2560x1440.jpg"_s, u"2688x1512.jpg"_s}) {
                if (QFileInfo::exists(base + sub + arq)) {
                    return base + sub + arq;
                }
            }
            return {};
        };
        const QString dia = imagem(u"contents/images/"_s);
        if (dia.isEmpty()) {
            continue;
        }
        const QString noite = imagem(u"contents/images_dark/"_s);
        m_papeis.append(QVariantMap{
            {u"id"_s, d.mid(8)},
            {u"nome"_s, nome},
            {u"caminho"_s, base},
            {u"dia"_s, QUrl::fromLocalFile(dia)},
            {u"noite"_s, QUrl::fromLocalFile(noite.isEmpty() ? dia : noite)},
        });
    }
}

QString Aparencia::normalizar(QString caminho)
{
    if (caminho.startsWith("file://"_L1)) {
        caminho = QUrl(caminho).toLocalFile();
    }
    if (!caminho.isEmpty() && QFileInfo(caminho).isDir() && !caminho.endsWith(u'/')) {
        caminho += u'/';
    }
    return caminho;
}

QString Aparencia::resolverPapel(const QString &idOuCaminho) const
{
    for (const QVariant &p : m_papeis) {
        const QVariantMap m = p.toMap();
        if (m.value(u"id"_s).toString() == idOuCaminho) {
            return m.value(u"caminho"_s).toString();
        }
    }
    return normalizar(QFileInfo(idOuCaminho).absoluteFilePath());
}

void Aparencia::lerPapelAtual()
{
    // pergunta ao Plasma qual é o papel de parede da primeira tela
    QDBusMessage msg = QDBusMessage::createMethodCall(u"org.kde.plasmashell"_s, u"/PlasmaShell"_s, u"org.kde.PlasmaShell"_s, u"evaluateScript"_s);
    msg.setArguments({u"var d = desktops()[0];"
                      u"d.currentConfigGroup = ['Wallpaper', 'org.kde.image', 'General'];"
                      u"print(d.readConfig('Image'));"_s});
    const QDBusMessage resp = QDBusConnection::sessionBus().call(msg, QDBus::Block, 3000);
    if (resp.type() == QDBusMessage::ReplyMessage && !resp.arguments().isEmpty()) {
        m_papelAtual = normalizar(resp.arguments().constFirst().toString().trimmed());
    }
}

bool Aparencia::definirPapel(const QString &entrada)
{
    const QString caminho = normalizar(entrada);
    if (caminho.isEmpty() || caminho.contains(u'\'') || !QFileInfo::exists(caminho)) {
        return false;
    }
    const QString url = QUrl::fromLocalFile(caminho).toString();

    // área de trabalho (todas as telas)
    QDBusMessage msg = QDBusMessage::createMethodCall(u"org.kde.plasmashell"_s, u"/PlasmaShell"_s, u"org.kde.PlasmaShell"_s, u"evaluateScript"_s);
    msg.setArguments({u"for (var key in desktops()) {"
                      u"var d = desktops()[key];"
                      u"d.wallpaperPlugin = 'org.kde.image';"
                      u"d.currentConfigGroup = ['Wallpaper', 'org.kde.image', 'General'];"
                      u"d.writeConfig('Image', '"_s
                      + url + u"');}"_s});
    const QDBusMessage resp = QDBusConnection::sessionBus().call(msg, QDBus::Block, 5000);

    // tela de bloqueio: a mesma paisagem
    auto bloqueio = KSharedConfig::openConfig(u"kscreenlockerrc"_s);
    KConfigGroup g = bloqueio->group(u"Greeter"_s).group(u"Wallpaper"_s).group(u"org.kde.image"_s).group(u"General"_s);
    g.writeEntry("Image", url, KConfig::Notify);
    bloqueio->sync();

    m_papelAtual = caminho;
    Q_EMIT papelMudou();
    return resp.type() == QDBusMessage::ReplyMessage;
}

// ---------- tamanho do texto ----------

int Aparencia::tamanhoTexto() const
{
    const KConfigGroup geral(m_kdeglobals, u"General"_s);
    QFont f;
    f.fromString(geral.readEntry("font", kFontePadrao));
    return f.pointSize() > 0 ? f.pointSize() : 10;
}

void Aparencia::definirTamanhoTexto(int pontos)
{
    pontos = qBound(9, pontos, 12);
    if (pontos == tamanhoTexto()) {
        return;
    }
    auto ajustar = [&](KConfigGroup &g, const char *chave, int tamanho) {
        QFont f;
        f.fromString(g.readEntry(chave, kFontePadrao));
        f.setPointSize(tamanho);
        g.writeEntry(chave, f.toString(), KConfig::Notify);
    };
    KConfigGroup geral(m_kdeglobals, u"General"_s);
    ajustar(geral, "font", pontos);
    ajustar(geral, "menuFont", pontos);
    ajustar(geral, "toolBarFont", pontos);
    ajustar(geral, "smallestReadableFont", pontos - 2);
    KConfigGroup wm(m_kdeglobals, u"WM"_s);
    ajustar(wm, "activeFont", pontos);
    m_kdeglobals->sync();

    // avisa os apps abertos (o mesmo que as Configurações do Sistema fazem)
    QDBusConnection::sessionBus().send(QDBusMessage::createSignal(u"/KDEPlatformTheme"_s, u"org.kde.KDEPlatformTheme"_s, u"refreshFonts"_s));
    QDBusMessage global = QDBusMessage::createSignal(u"/KGlobalSettings"_s, u"org.kde.KGlobalSettings"_s, u"notifyChange"_s);
    global.setArguments({1 /* FontChanged */, 0});
    QDBusConnection::sessionBus().send(global);
    Q_EMIT tamanhoMudou();
}

// ---------- aviso de configuração (o mesmo sinal do KConfig::Notify) ----------

void Aparencia::avisarMudanca(const QString &arquivo, const QString &grupo, const QByteArrayList &chaves)
{
    QDBusMessage sinal = QDBusMessage::createSignal(u"/"_s + arquivo, u"org.kde.kconfig.notify"_s, u"ConfigChanged"_s);
    sinal.setArguments({QVariant::fromValue(MapaMudancas{{grupo, chaves}})});
    QDBusConnection::sessionBus().send(sinal);
}
