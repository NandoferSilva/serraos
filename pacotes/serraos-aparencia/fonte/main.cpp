// SerraOS — Central de Aparência
//
//   serraos-aparencia                      abre a janela
//   serraos-aparencia --tema claro|escuro|auto
//   serraos-aparencia --papel ipe|mantiqueira|...|/caminho/da/imagem.jpg
//   serraos-aparencia --texto 9..12
// Com opções, aplica e sai (útil em scripts e nos testes da fábrica).
#include "aparencia.h"

#include <QApplication>
#include <QCommandLineParser>
#include <QIcon>
#include <QQmlApplicationEngine>
#include <QQmlContext>
#include <QQuickStyle>
#include <QTextStream>

using namespace Qt::Literals::StringLiterals;

int main(int argc, char *argv[])
{
    QApplication app(argc, argv);
    QApplication::setApplicationName(u"serraos-aparencia"_s);
    QApplication::setApplicationDisplayName(u"Central de Aparência"_s);
    QApplication::setOrganizationDomain(u"serraos.org"_s);
    QApplication::setApplicationVersion(u"0.1.0"_s);
    QGuiApplication::setDesktopFileName(u"org.serraos.aparencia"_s);
    QApplication::setWindowIcon(QIcon::fromTheme(u"org.serraos.aparencia"_s));

    QCommandLineParser args;
    args.setApplicationDescription(u"Central de Aparência do SerraOS"_s);
    args.addHelpOption();
    args.addVersionOption();
    const QCommandLineOption optTema(u"tema"_s, u"claro, escuro ou auto"_s, u"modo"_s);
    const QCommandLineOption optPapel(u"papel"_s, u"paisagem do SerraOS (ex.: ipe) ou caminho de imagem"_s, u"papel"_s);
    const QCommandLineOption optTexto(u"texto"_s, u"tamanho do texto em pontos (9 a 12)"_s, u"pontos"_s);
    args.addOptions({optTema, optPapel, optTexto});
    args.process(app);

    Aparencia aparencia;

    if (args.isSet(optTema) || args.isSet(optPapel) || args.isSet(optTexto)) {
        QTextStream saida(stdout);
        int erro = 0;
        if (args.isSet(optTema)) {
            const QString t = args.value(optTema);
            if (t == "claro"_L1 || t == "escuro"_L1 || t == "auto"_L1) {
                aparencia.definirTema(t);
                saida << "tema: " << t << Qt::endl;
            } else {
                saida << "tema inválido: " << t << Qt::endl;
                erro = 1;
            }
        }
        if (args.isSet(optPapel)) {
            const QString p = aparencia.resolverPapel(args.value(optPapel));
            const bool ok = aparencia.definirPapel(p);
            saida << "papel: " << p << (ok ? "" : " (não aplicado)") << Qt::endl;
            erro |= ok ? 0 : 1;
        }
        if (args.isSet(optTexto)) {
            aparencia.definirTamanhoTexto(args.value(optTexto).toInt());
            saida << "texto: " << aparencia.tamanhoTexto() << " pt" << Qt::endl;
        }
        return erro;
    }

    if (qEnvironmentVariableIsEmpty("QT_QUICK_CONTROLS_STYLE")) {
        QQuickStyle::setStyle(u"org.kde.desktop"_s);
    }
    QQmlApplicationEngine engine;
    engine.rootContext()->setContextProperty(u"aparencia"_s, &aparencia);
    QObject::connect(&engine, &QQmlApplicationEngine::objectCreationFailed, &app, [] {
        QCoreApplication::exit(1);
    }, Qt::QueuedConnection);
    engine.loadFromModule("SerraOS.Aparencia", "Main");
    return app.exec();
}
