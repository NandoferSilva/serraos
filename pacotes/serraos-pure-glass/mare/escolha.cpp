#include "escolha.h"
#include <KConfigGroup>

EscolhaDoProgresso::EscolhaDoProgresso(QObject *pai)
    : QObject(pai)
    , m_pref(KSharedConfig::openConfig(QStringLiteral("serraos-pure-glassrc"), KConfig::SimpleConfig))
    , m_vigia(KConfigWatcher::create(m_pref))
{
    const auto ler = [this] { return m_pref->group(QStringLiteral("Progresso")).readEntry("DoPlasma", false); };
    m_doPlasma = ler();
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this, ler] {
        if (const bool v = ler(); v != m_doPlasma) { m_doPlasma = v; Q_EMIT doPlasmaMudou(); }
    });
}
