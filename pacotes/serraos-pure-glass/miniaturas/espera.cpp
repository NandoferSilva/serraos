#include "espera.h"

#include <KConfig>
#include <KConfigGroup>
#include <KSharedConfig>

#include <QLoggingCategory>
#include <QMetaObject>

Q_DECLARE_LOGGING_CATEGORY(MINIATURAS)

using namespace Qt::StringLiterals;

Espera::Espera(QObject *parent)
    : QObject(parent)
    , m_plasmarc(KConfigWatcher::create(KSharedConfig::openConfig(u"plasmarc"_s)))
{
    // quando a preferência do KDE muda, cada tarefa volta ao tempo dela: a nossa vez é depois
    connect(m_plasmarc.get(), &KConfigWatcher::configChanged, this, [this](const KConfigGroup &grupo) {
        if (grupo.name() == u"PlasmaToolTips"_s) {
            QMetaObject::invokeMethod(this, &Espera::aplicar, Qt::QueuedConnection);
        }
    });
}

QList<QQuickItem *> Espera::tarefas() const
{
    QList<QQuickItem *> l;
    for (const auto &t : m_tarefas) {
        if (t) {
            l << t;
        }
    }
    return l;
}

void Espera::definirTarefas(const QList<QQuickItem *> &itens)
{
    m_tarefas.clear();
    for (QQuickItem *i : itens) {
        m_tarefas << i;
    }
    aplicar();
    Q_EMIT tarefasMudaram();
}

void Espera::definirMs(int ms)
{
    if (ms != m_ms) {
        m_ms = ms;
        aplicar();
        Q_EMIT msMudou();
    }
}

void Espera::aplicar()
{
    const int doKde = m_plasmarc->config()->group(u"PlasmaToolTips"_s).readEntry("Delay", 700);
    if (m_ms <= 0 || doKde <= m_ms) {
        return;
    }
    KConfig memoria(QString(), KConfig::SimpleConfig);
    KConfigGroup grupo = memoria.group(u"PlasmaToolTips"_s);
    grupo.writeEntry("Delay", m_ms);
    int certas = 0;
    for (const auto &t : std::as_const(m_tarefas)) {
        if (t && t->metaObject()->indexOfMethod("settingsChanged(KConfigGroup,QByteArrayList)") >= 0
            && QMetaObject::invokeMethod(t, "settingsChanged", Qt::DirectConnection, Q_ARG(KConfigGroup, grupo), Q_ARG(QByteArrayList, QByteArrayList()))) {
            ++certas;
        }
    }
    qCInfo(MINIATURAS) << "serraos-miniaturas: espera de" << m_ms << "ms em" << certas << "de" << m_tarefas.size() << "aplicativos";
}

#include "moc_espera.cpp"
