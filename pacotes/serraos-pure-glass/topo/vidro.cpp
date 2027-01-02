#include "vidro.h"

#include <KConfigGroup>

#include <QDebug>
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
    m_vigia = KConfigWatcher::create(m_pref);
    connect(m_vigia.data(), &KConfigWatcher::configChanged, this, [this] {
        m_pref->reparseConfiguration();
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
        qWarning().noquote() << "serraos-topo: desfoque" << (d ? "disponível" : "indisponível") << "·" << origem;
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
    Q_EMIT mudou();
    const bool t = KConfigGroup(m_pref, u"Controles"_s).readEntry("TempoDeAntes", false);
    if (t != m_tempoDeAntes) {
        m_tempoDeAntes = t;
        Q_EMIT tempoMudou();
    }
}

#include "vidro.moc"
