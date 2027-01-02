#include "cidade.h"

#include <KConfigGroup>
#include <KConfigPropertyMap>
#include <KSharedConfig>

#include <Plasma/Containment>
#include <Plasma/Corona>

#include <QDebug>

#include <functional>
#include <optional>

using namespace Qt::StringLiterals;

namespace
{
const QString PREVISAO = u"org.kde.plasma.weather"_s, BANDEJA = u"org.kde.plasma.systemtray"_s;

struct Ponto {
    double latitude, longitude;
};
// "São Paulo, São Paulo, Brasil||-23.5475||-46.63611"
std::optional<Ponto> ponto(const QString &lugar)
{
    const QStringList p = lugar.split(u"||"_s);
    bool a = false, b = false;
    if (p.size() != 3) {
        return {};
    }
    const Ponto r{p[1].toDouble(&a), p[2].toDouble(&b)};
    return a && b ? std::optional(r) : std::nullopt;
}
// a mesma cidade: o texto muda de uma busca para outra (casas decimais, nomes), o lugar não. 0,05° são uns 5 km
bool perto(const std::optional<Ponto> &a, const std::optional<Ponto> &b)
{
    return a && b && qAbs(a->latitude - b->latitude) < 0.05 && qAbs(a->longitude - b->longitude) < 0.05;
}
bool mesma(const QString &a, const QString &b)
{
    return !a.isEmpty() && (a == b || perto(ponto(a), ponto(b)));
}
}

CidadeDoSistema::CidadeDoSistema(QObject *parent)
    : QObject(parent)
{
    // os miniaplicativos entram um a um quando o Plasma abre: responde uma vez só
    m_espera.setSingleShot(true);
    m_espera.setInterval(400);
    connect(&m_espera, &QTimer::timeout, this, &CidadeDoSistema::chegouOutro);
}

QList<Plasma::Applet *> CidadeDoSistema::todos(const QString &plugin)
{
    QList<Plasma::Applet *> achados;
    Plasma::Containment *meu = m_plasmoide ? m_plasmoide->containment() : nullptr;
    Plasma::Corona *corona = meu ? meu->corona() : nullptr;
    if (!corona) {
        return achados;
    }
    const auto agendar = qOverload<>(&QTimer::start);
    if (!m_vigiados.contains(corona)) {
        m_vigiados.insert(corona);
        connect(corona, &Plasma::Corona::containmentAdded, &m_espera, agendar);
    }
    QSet<Plasma::Applet *> vistos;
    const std::function<void(Plasma::Applet *)> ver = [&](Plasma::Applet *a) {
        if (!a || vistos.contains(a)) {
            return;
        }
        vistos.insert(a);
        if (a->pluginName() == plugin) {
            achados.append(a);
        }
        // a bandeja é um miniaplicativo que contém outros
        if (auto *c = qobject_cast<Plasma::Containment *>(a)) {
            if (!m_vigiados.contains(c)) {
                m_vigiados.insert(c);
                connect(c, &Plasma::Containment::appletAdded, &m_espera, agendar);
                connect(c, &QObject::destroyed, this, [this](QObject *o) { m_vigiados.remove(o); });
            }
            const auto dentro = c->applets();
            for (Plasma::Applet *b : dentro) {
                ver(b);
            }
        }
    };
    const auto raizes = corona->containments();
    for (Plasma::Containment *c : raizes) {
        ver(c);
    }
    return achados;
}

void CidadeDoSistema::levar(const QString &provedor, const QString &lugar, const QString &nome, const QString &anterior, bool escolhida)
{
    if (lugar.isEmpty() || provedor.isEmpty()) {
        return;
    }
    const auto previsoes = todos(PREVISAO);
    for (Plasma::Applet *p : previsoes) {
        KConfigPropertyMap *c = p->configuration();
        if (!c || !c->contains(u"placeInfo"_s)) {
            continue;
        }
        const QString atual = c->value(u"placeInfo"_s).toString();
        const bool naBandeja = p->containment() && p->containment()->pluginName() == BANDEJA;
        // a da bandeja é a do sistema e acompanha sempre; outra, com uma cidade diferente, é escolha de quem a pôs ali
        if (mesma(atual, lugar) || !(atual.isEmpty() || mesma(atual, anterior) || (escolhida && naBandeja))) {
            continue;
        }
        // como o próprio miniaplicativo grava: o Plasma é avisado e salva. O lugar por último, que é o que faz buscar
        c->setProperty("source", QString());
        c->setProperty("provider", provedor);
        c->setProperty("placeDisplayName", nome);
        c->setProperty("placeInfo", lugar);
        qInfo().noquote() << "serraos-topo: a previsão do Plasma usa a cidade do topo" << (naBandeja ? "(bandeja)" : "");
    }
    sol(lugar, anterior, escolhida);
}

void CidadeDoSistema::sol(const QString &lugar, const QString &anterior, bool escolhida)
{
    const auto novo = ponto(lugar);
    if (!novo) {
        return;
    }
    const auto config = KSharedConfig::openConfig(u"knighttimerc"_s, KConfig::NoGlobals);
    config->reparseConfiguration();
    KConfigGroup g = config->group(u"Location"_s);
    // horários fixos ou localização automática: a escolha é outra, e fica
    if (config->group(u"General"_s).readEntry("Source", u"Location"_s) != u"Location"_s || g.readEntry("Automatic", true)) {
        return;
    }
    const auto ler = [&g] { return Ponto{g.readEntry("Latitude", 0.0), g.readEntry("Longitude", 0.0)}; };
    const Ponto atual = ler();
    config->setReadDefaults(true);
    const Ponto deFabrica = ler();
    config->setReadDefaults(false);
    if (perto(atual, novo) || !(escolhida || perto(atual, deFabrica) || perto(atual, ponto(anterior)))) {
        return;
    }
    g.writeEntry("Latitude", novo->latitude, KConfig::Notify);
    g.writeEntry("Longitude", novo->longitude, KConfig::Notify);
    config->sync();
    qInfo("serraos-topo: o nascer e o pôr do sol usam a cidade do topo");
}

bool CidadeDoSistema::tirarDaBarra()
{
    const auto bandejas = todos(BANDEJA);
    for (Plasma::Applet *b : bandejas) {
        KConfigPropertyMap *c = b->configuration();
        if (!c || !c->contains(u"hiddenItems"_s) || !c->contains(u"shownItems"_s)) {
            continue;
        }
        QStringList escondidos = c->value(u"hiddenItems"_s).toStringList();
        if (!escondidos.contains(PREVISAO) && !c->value(u"shownItems"_s).toStringList().contains(PREVISAO)) {
            escondidos.append(PREVISAO);
            c->setProperty("hiddenItems", escondidos);
            qInfo("serraos-topo: a previsão do Plasma saiu da barra; continua na lista da seta");
        }
    }
    return !bandejas.isEmpty();
}

#include "moc_cidade.cpp"
