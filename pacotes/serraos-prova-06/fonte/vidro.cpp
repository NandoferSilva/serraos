#include "vidro.h"

#include <KConfigGroup>

#include <QDebug>
#include <algorithm>
#include <QGuiApplication>
#include <QWaylandClientExtensionTemplate>

#include "qwayland-ext-background-effect-v1.h"

using namespace Qt::StringLiterals;

class GerenteDeEfeitos : public QWaylandClientExtensionTemplate<GerenteDeEfeitos>, public QtWayland::ext_background_effect_manager_v1
{
    Q_OBJECT
public:
    GerenteDeEfeitos()
        : QWaylandClientExtensionTemplate<GerenteDeEfeitos>(1)
    {
        initialize();
        connect(this, &GerenteDeEfeitos::activeChanged, this, [this] {
            if (!isActive()) {
                desfoque = false;
                Q_EMIT mudou();
            }
        });
    }
    ~GerenteDeEfeitos() override
    {
        if (isActive()) {
            destroy();
        }
    }
    void ext_background_effect_manager_v1_capabilities(uint32_t flags) override
    {
        desfoque = flags & capability_blur;
        Q_EMIT mudou();
    }
    bool desfoque = false;
Q_SIGNALS:
    void mudou();
};

Vidro::Vidro(QObject *parent)
    : QObject(parent)
{
    m_pref = KSharedConfig::openConfig(u"serraos-pure-glassrc"_s, KConfig::SimpleConfig);
    m_topo = KSharedConfig::openConfig(u"serraos-topo-livrerc"_s, KConfig::SimpleConfig);
    m_vigia = KConfigWatcher::create(m_pref);
    m_vigiaTopo = KConfigWatcher::create(m_topo);
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this] {
        m_pref->reparseConfiguration();
        ler();
    });
    connect(m_vigiaTopo.data(), &KConfigWatcher::configChanged, this, [this] {
        m_topo->reparseConfiguration();
        ler();
    });
    if (QGuiApplication::platformName().startsWith(u"wayland"_s)) {
        m_efeitos = std::make_unique<GerenteDeEfeitos>();
        connect(m_efeitos.get(), &GerenteDeEfeitos::mudou, this, [this] {
            definirDesfoque(m_efeitos->desfoque, "aviso do KWin (ext-background-effect-v1)");
        });
    }
    ler();
}

Vidro::~Vidro() = default;

void Vidro::definirDesfoque(bool d, const char *origem)
{
    if (d != m_desfoque) {
        m_desfoque = d;
        qWarning().noquote() << "serraos-prova-06: desfoque" << (d ? "disponível" : "indisponível") << "·" << origem;
        Q_EMIT mudou();
    }
}

void Vidro::ler()
{
    QString n = KConfigGroup(m_pref, u"Materiais"_s).readEntry("Transparencia", u"medium"_s);
    if (n != u"off"_s && n != u"low"_s && n != u"medium"_s && n != u"high"_s) {
        n = u"medium"_s;
    }
    m_nivel = n;
    m_proprio = KConfigGroup(m_topo, u"Dock"_s).readEntry("VidroProprio", true);
    m_tamanhoLancador = std::clamp(KConfigGroup(m_topo, u"Dock"_s).readEntry("TamanhoLancador", 44), 24, 56);
    m_acabamento = KConfigGroup(m_topo, u"Dock"_s).readEntry("Acabamento", 3);
    if (m_acabamento != 1 && m_acabamento != 2) {
        m_acabamento = 3;
    }
    m_capsulaComBorda = KConfigGroup(m_topo, u"Dock"_s).readEntry("Capsula", u"limpa"_s) == u"borda"_s;
    m_reflexoNoClima = KConfigGroup(m_topo, u"Topo"_s).readEntry("ReflexoGrafite", u"clima"_s) != u"nenhum"_s;
    m_simbolosSerra = KConfigGroup(m_topo, u"Topo"_s).readEntry("Simbolos", u"serra"_s) != u"nativos"_s;
    Q_EMIT mudou();
}

#include "vidro.moc"
