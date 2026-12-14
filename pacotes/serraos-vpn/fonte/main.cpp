// SerraOS — Conector VPN
//
//   serraos-vpn                abre a janela (ou traz para a frente a que já está aberta)
//   serraos-vpn --bandeja      começa só na bandeja, perto do relógio (usado ao entrar no sistema)
//   serraos-vpn --conectar     conecta (abre o login da empresa no navegador)
//   serraos-vpn --desconectar  desconecta
//   serraos-vpn --estado       mostra o estado do túnel e sai
#include "conector.h"

#include <KDBusService>
#include <QApplication>
#include <QCommandLineParser>
#include <QIcon>
#include <QQmlApplicationEngine>
#include <QQmlContext>
#include <QQuickStyle>
#include <QQuickWindow>
#include <QTextStream>

using namespace Qt::Literals::StringLiterals;

namespace {
struct Pedido {
    bool bandeja = false;
    bool conectar = false;
    bool desconectar = false;
    bool estado = false;
};

Pedido lerArgumentos(const QStringList &argumentos, QCommandLineParser *saida = nullptr)
{
    QCommandLineParser args;
    args.setApplicationDescription(u"Conector VPN do SerraOS"_s);
    args.addHelpOption();
    args.addVersionOption();
    const QCommandLineOption bandeja(u"bandeja"_s, u"começar só na bandeja"_s);
    const QCommandLineOption conectar(u"conectar"_s, u"conectar à VPN"_s);
    const QCommandLineOption desconectar(u"desconectar"_s, u"desconectar da VPN"_s);
    const QCommandLineOption estado(u"estado"_s, u"mostrar o estado e sair"_s);
    args.addOptions({bandeja, conectar, desconectar, estado});
    if (saida)
        args.process(argumentos);
    else
        args.parse(argumentos);
    return {args.isSet(bandeja), args.isSet(conectar), args.isSet(desconectar), args.isSet(estado)};
}
}

int main(int argc, char *argv[])
{
    QApplication app(argc, argv);
    QApplication::setApplicationName(u"serraos-vpn"_s);
    QApplication::setApplicationDisplayName(u"Conector VPN"_s);
    QApplication::setOrganizationDomain(u"serraos.org"_s);
    QApplication::setApplicationVersion(u"0.1.1"_s);
    QGuiApplication::setDesktopFileName(u"org.serraos.vpn"_s);
    QApplication::setWindowIcon(QIcon::fromTheme(u"org.serraos.vpn"_s));
    QApplication::setQuitOnLastWindowClosed(false);

    QCommandLineParser processado;
    const Pedido pedido = lerArgumentos(app.arguments(), &processado);
    if (pedido.estado) {
        QTextStream(stdout) << Conector::lerEstadoBruto();
        return 0;
    }

    // um só Conector aberto: chamadas seguintes vão para ele e saem
    KDBusService servico(KDBusService::Unique);

    Conector conector;
    conector.criarBandeja();

    if (qEnvironmentVariableIsEmpty("QT_QUICK_CONTROLS_STYLE"))
        QQuickStyle::setStyle(u"org.kde.desktop"_s);
    QQmlApplicationEngine engine;
    engine.rootContext()->setContextProperty(u"conector"_s, &conector);
    QObject::connect(&engine, &QQmlApplicationEngine::objectCreationFailed, &app, [] {
        QCoreApplication::exit(1);
    }, Qt::QueuedConnection);
    engine.loadFromModule("SerraOS.Vpn", "Main");
    if (engine.rootObjects().isEmpty())
        return 1;
    auto *janela = qobject_cast<QQuickWindow *>(engine.rootObjects().constFirst());

    auto mostrar = [janela] {
        janela->show();
        janela->raise();
        janela->requestActivate();
    };
    QObject::connect(&conector, &Conector::mostrarJanela, janela, mostrar);
    QObject::connect(&conector, &Conector::alternarJanela, janela, [janela, mostrar] {
        if (janela->isVisible() && janela->isActive())
            janela->hide();
        else
            mostrar();
    });
    QObject::connect(&conector, &Conector::sair, &app, &QCoreApplication::quit);
    // fechar a janela só esconde (se houver bandeja); sair é pelo menu da bandeja
    janela->setProperty("fecharEscondendo", conector.temBandeja());

    auto atender = [&conector, mostrar](const Pedido &p, bool primeira) {
        if (p.conectar)
            conector.conectar();
        else if (p.desconectar)
            conector.desconectar();
        if (!p.bandeja && !p.conectar && !p.desconectar)
            mostrar();
        else if (primeira && !conector.temBandeja())
            mostrar();
    };
    QObject::connect(&servico, &KDBusService::activateRequested, &app,
                     [atender](const QStringList &argumentos, const QString &) {
                         atender(lerArgumentos(argumentos), false);
                     });
    atender(pedido, true);
    return app.exec();
}
