// SerraOS — Painel do OneDrive
//   serraos-onedrive-painel            abre o painel
//   serraos-onedrive-painel --bandeja  começa só na bandeja (ao entrar no sistema)
#include "painel.h"

#include <KDBusService>
#include <QApplication>
#include <QCommandLineParser>
#include <QIcon>
#include <QQmlApplicationEngine>
#include <QQmlContext>
#include <QQuickStyle>
#include <QQuickWindow>

using namespace Qt::Literals::StringLiterals;

int main(int argc, char *argv[])
{
    QApplication app(argc, argv);
    QApplication::setApplicationName(u"serraos-onedrive-painel"_s);
    QApplication::setApplicationDisplayName(u"OneDrive"_s);
    QApplication::setOrganizationDomain(u"serraos.org"_s);
    QApplication::setApplicationVersion(u"0.1.1"_s);
    QGuiApplication::setDesktopFileName(u"org.serraos.onedrive"_s);
    QApplication::setWindowIcon(QIcon::fromTheme(u"serraos-onedrive"_s));
    QApplication::setQuitOnLastWindowClosed(false);

    QCommandLineParser args;
    args.addHelpOption();
    const QCommandLineOption bandeja(u"bandeja"_s, u"começar só na bandeja"_s);
    args.addOption(bandeja);
    args.process(app);

    KDBusService servico(KDBusService::Unique);
    Painel painel;
    painel.criarBandeja();

    if (qEnvironmentVariableIsEmpty("QT_QUICK_CONTROLS_STYLE"))
        QQuickStyle::setStyle(u"org.kde.desktop"_s);
    QQmlApplicationEngine engine;
    engine.rootContext()->setContextProperty(u"painel"_s, &painel);
    engine.loadFromModule("SerraOS.OneDrive", "Main");
    if (engine.rootObjects().isEmpty())
        return 1;
    auto *janela = qobject_cast<QQuickWindow *>(engine.rootObjects().constFirst());
    janela->setProperty("fecharEscondendo", painel.temBandeja());
    auto mostrar = [janela] { janela->show(); janela->raise(); janela->requestActivate(); };
    QObject::connect(&painel, &Painel::mostrarJanela, janela, mostrar);
    QObject::connect(&painel, &Painel::alternarJanela, janela, [janela, mostrar] {
        if (janela->isVisible() && janela->isActive()) janela->hide(); else mostrar();
    });
    QObject::connect(&painel, &Painel::sair, &app, &QCoreApplication::quit);
    QObject::connect(&servico, &KDBusService::activateRequested, janela, mostrar);
    if (!args.isSet(bandeja) || !painel.temBandeja())
        mostrar();
    return app.exec();
}
