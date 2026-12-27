#include "realce.h"

#include <QDBusConnection>
#include <QDBusMessage>
#include <QFile>
#include <QLoggingCategory>
#include <QStandardPaths>

Q_DECLARE_LOGGING_CATEGORY(MINIATURAS)

using namespace Qt::StringLiterals;

namespace
{
QString marca()
{
    const QString pasta = QStandardPaths::writableLocation(QStandardPaths::RuntimeLocation);
    return pasta.isEmpty() ? QString() : pasta + u"/serraos-espiada"_s;
}

void pedir(const QStringList &janelas)
{
    QDBusMessage m = QDBusMessage::createMethodCall(u"org.kde.KWin.HighlightWindow"_s, u"/org/kde/KWin/HighlightWindow"_s,
                                                    u"org.kde.KWin.HighlightWindow"_s, u"highlightWindows"_s);
    m.setAutoStartService(false);
    m << janelas;
    QDBusConnection::sessionBus().send(m);
}
}

Realce::Realce(QObject *parent)
    : QObject(parent)
{
    if (!marca().isEmpty() && QFile::exists(marca())) {
        pedir({});
        QFile::remove(marca());
        qCInfo(MINIATURAS) << "serraos-miniaturas: espiada interrompida; as janelas voltaram";
    }
}

Realce::~Realce()
{
    largar();
}

void Realce::mostrar(const QString &janela)
{
    if (janela.isEmpty()) {
        largar();
        return;
    }
    if (janela == m_janela) {
        return;
    }
    if (m_janela.isEmpty()) {
        // a marca vem antes do pedido; sem ela não haveria como voltar de uma queda, e a espiada não acontece
        QFile f(marca());
        if (marca().isEmpty() || !f.open(QIODevice::WriteOnly)) {
            return;
        }
    }
    m_janela = janela;
    pedir({janela});
    Q_EMIT janelaMudou();
}

void Realce::largar()
{
    if (m_janela.isEmpty()) {
        return;
    }
    m_janela.clear();
    pedir({});
    QFile::remove(marca());
    Q_EMIT janelaMudou();
}

#include "moc_realce.cpp"
