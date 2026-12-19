// SerraOS — Central de Aplicativos (protótipo Pure Glass 0.4)
//
// Fica carregada em segundo plano (sem desenhar nada) e abre pelo D-Bus:
//   org.serraos.Central /Central  Alternar | Mostrar | Fechar | Aberta | Sair
// A tecla Super (KWin, ModifierOnlyShortcuts) e o botão da Serra chamam Alternar.
// Opções: --mostrar (abre logo ao iniciar).
#include "apps.h"
#include "central.h"

#include <QApplication>
#include <QDBusConnection>
#include <QDBusConnectionInterface>
#include <QQmlApplicationEngine>
#include <QQuickStyle>
#include <QQuickWindow>

using namespace Qt::Literals::StringLiterals;

int main(int argc, char *argv[])
{
    QApplication app(argc, argv);
    QApplication::setApplicationName(u"serraos-central"_s);
    QApplication::setApplicationDisplayName(u"Central de Aplicativos"_s);
    QApplication::setOrganizationDomain(u"serraos.org"_s);
    QApplication::setApplicationVersion(u"0.4.0"_s);
    QGuiApplication::setDesktopFileName(u"org.serraos.central"_s);
    QApplication::setQuitOnLastWindowClosed(false);

    QDBusConnection bus = QDBusConnection::sessionBus();
    if (bus.interface()->isServiceRegistered(u"org.serraos.Central"_s)) {
        return 0; // já está rodando
    }

    if (qEnvironmentVariableIsEmpty("QT_QUICK_CONTROLS_STYLE")) {
        QQuickStyle::setStyle(u"org.kde.desktop"_s);
    }

    Apps apps;
    Central central(&apps);

    QQmlApplicationEngine engine;
    qmlRegisterSingletonInstance("SerraOS.Dados", 1, 0, "Apps", &apps);
    qmlRegisterSingletonInstance("SerraOS.Dados", 1, 0, "Central", &central);
    engine.loadFromModule("SerraOS.Central", "Main");
    if (engine.rootObjects().isEmpty()) {
        return 1;
    }
    QObject *raiz = engine.rootObjects().constFirst();
    auto *escudo = qvariant_cast<QQuickWindow *>(raiz->property("escudo"));
    auto *janela = qvariant_cast<QQuickWindow *>(raiz->property("janela"));
    if (!escudo || !janela) {
        return 1;
    }
    central.configurar(escudo, janela);

    // O nome no D-Bus só é registrado com tudo pronto: uma chamada que chegou durante a
    // inicialização (ativação pelo D-Bus) espera na fila e é atendida em seguida.
    bus.registerObject(u"/Central"_s, &central, QDBusConnection::ExportScriptableSlots);
    if (!bus.registerService(u"org.serraos.Central"_s)) {
        return 0;
    }
    if (app.arguments().contains(u"--mostrar"_s)) {
        central.Mostrar();
    }
    return app.exec();
}
