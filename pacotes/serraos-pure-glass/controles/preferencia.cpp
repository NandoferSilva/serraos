#include "preferencia.h"
#include <KConfigGroup>

Preferencia::Preferencia(QObject *pai)
    : QObject(pai)
    , m_pref(KSharedConfig::openConfig(QStringLiteral("serraos-pure-glassrc"), KConfig::SimpleConfig))
    , m_vigia(KConfigWatcher::create(m_pref))
{
    const auto ler = [this] {
        const auto g = m_pref->group(QStringLiteral("Controles"));
        const bool a = g.readEntry("DoPlasma", false), b = g.readEntry("LinhaDoPlasma", false), c = g.readEntry("DicasDoPlasma", false), d = g.readEntry("ListasDoPlasma", false), e = g.readEntry("AparelhosDoPlasma", false), f = g.readEntry("PrevisaoDoPlasma", false);
        const bool mudou = a != m_doPlasma || b != m_linha || c != m_dicas || d != m_listas || e != m_aparelhos || f != m_previsao;
        m_doPlasma = a; m_linha = b; m_dicas = c; m_listas = d; m_aparelhos = e; m_previsao = f;
        return mudou;
    };
    ler();
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this, ler] { if (ler()) Q_EMIT doPlasmaMudou(); });
}
