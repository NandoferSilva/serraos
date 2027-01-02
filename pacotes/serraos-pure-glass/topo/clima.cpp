#include "clima.h"

#include <forecast.h>
#include <futuredays.h>
#include <ion.h>
#include <lastobservation.h>
#include <locations.h>
#include <metadata.h>
#include <station.h>

#include <KPluginFactory>
#include <KPluginMetaData>

#include <QDebug>
#include <QFutureWatcher>
#include <QNetworkInformation>
#include <QPromise>

using namespace Qt::StringLiterals;

namespace
{
// dados com mais de 2 h sem atualização deixam de ser "atuais"
constexpr qint64 validadeSegundos = 2 * 3600;
}

Clima::Clima(QObject *parent)
    : QObject(parent)
{
    m_linha.setObjectName(u"serraos-clima"_s);
    m_relogio.setTimerType(Qt::VeryCoarseTimer);
    connect(&m_relogio, &QTimer::timeout, this, &Clima::atualizar);
    m_limite.setSingleShot(true);
    m_limite.setInterval(60 * 1000);
    connect(&m_limite, &QTimer::timeout, this, &Clima::falhou);

}

// r8: o aviso de rede só é carregado quando há um local para buscar (sem local, nada de rede)
void Clima::vigiarRede()
{
    if (m_vigiandoRede) {
        return;
    }
    m_vigiandoRede = true;
    if (QNetworkInformation::loadDefaultBackend()) {
        connect(QNetworkInformation::instance(), &QNetworkInformation::reachabilityChanged, this, [this](QNetworkInformation::Reachability r) {
            if (r == QNetworkInformation::Reachability::Online) {
                if (m_falhou || !m_atualizado.isValid() || m_atualizado.secsTo(QDateTime::currentDateTime()) > 5 * 60) {
                    atualizar();
                }
            }
            conferirValidade();
            Q_EMIT mudou(); // com ou sem rede: o painel aberto diz qual
        });
    }
}

Clima::~Clima()
{
    m_linha.quit();
    m_linha.wait(3000);
}

void Clima::definirProvedor(const QString &p)
{
    if (p == m_provedor || p.isEmpty()) {
        return;
    }
    m_provedor = p;
    esquecer();
    Q_EMIT configuracaoMudou();
    atualizar();
}

void Clima::definirLugar(const QString &l)
{
    if (l == m_lugar) {
        return;
    }
    m_lugar = l;
    esquecer();
    Q_EMIT configuracaoMudou();
    atualizar();
}

// outra cidade ou outra fonte: o que havia não serve mais
void Clima::esquecer()
{
    m_temperatura = m_maxima = m_minima = {};
    m_icone.clear();
    m_condicao.clear();
    m_atualizado = {};
    m_horas.clear();
    m_local.clear();
    m_falhou = false;
    // um pedido ainda no ar é do que havia antes: a resposta dele não serve mais, e não segura o novo
    ++m_vez;
    m_ocupado = false;
    m_limite.stop();
}

bool Clima::semRede() const
{
    const auto *rede = m_vigiandoRede ? QNetworkInformation::instance() : nullptr;
    return rede && rede->reachability() == QNetworkInformation::Reachability::Disconnected;
}

QVariantList Clima::proximas() const
{
    constexpr int quantas = 4;
    if (m_estado != Pronto || atrasado()) {
        return {};
    }
    const qint64 agora = QDateTime::currentSecsSinceEpoch();
    QVariantList lista;
    qint64 anterior = agora;
    for (const QVariant &v : m_horas) {
        const qint64 quando = v.toMap().value(u"quando"_s).toLongLong();
        if (quando <= agora) {
            continue; // a hora em curso é o "Agora"
        }
        if (quando - anterior > 3600) {
            return {}; // falta uma no meio
        }
        anterior = quando;
        lista.append(v);
        if (lista.size() == quantas) {
            return lista;
        }
    }
    return {};
}

void Clima::definirIntervalo(int minutos)
{
    minutos = std::max(5, minutos);
    if (minutos == m_intervalo) {
        return;
    }
    m_intervalo = minutos;
    Q_EMIT configuracaoMudou();
    if (m_relogio.isActive()) {
        m_relogio.start(m_intervalo * 60 * 1000);
    }
}

bool Clima::carregarFonte()
{
    if (m_fonte && m_fonteCarregada == m_provedor) {
        return true;
    }
    const auto plugins = KPluginMetaData::findPlugins(u"plasma/weather_ions"_s, {}, KPluginMetaData::AllowEmptyMetaData);
    for (const KPluginMetaData &md : plugins) {
        if (md.pluginId() != m_provedor) {
            continue;
        }
        auto resultado = KPluginFactory::instantiatePlugin<Ion>(md);
        if (!resultado) {
            qWarning() << "SerraOS clima: não consegui carregar a fonte" << m_provedor << resultado.errorText;
            return false;
        }
        m_fonte.reset(resultado.plugin, [](Ion *i) {
            i->deleteLater();
        });
        m_fonte->moveToThread(&m_linha);
        if (!m_linha.isRunning()) {
            m_linha.start();
        }
        m_fonteCarregada = m_provedor;
        return true;
    }
    qWarning() << "SerraOS clima: fonte não encontrada" << m_provedor;
    return false;
}

void Clima::atualizar()
{
    if (m_lugar.isEmpty()) {
        m_estado = Configurar;
        Q_EMIT mudou();
        return;
    }
    if (m_ocupado) {
        return;
    }
    vigiarRede();
    if (!carregarFonte()) {
        falhou();
        return;
    }
    m_ocupado = true;
    if (!m_atualizado.isValid()) {
        m_estado = Carregando;
        Q_EMIT mudou();
    }
    auto promessa = std::make_shared<QPromise<std::shared_ptr<Forecast>>>();
    auto vigia = new QFutureWatcher<std::shared_ptr<Forecast>>(this);
    connect(vigia, &QFutureWatcherBase::finished, this, [this, vigia, vez = ++m_vez] {
        vigia->deleteLater();
        if (vez != m_vez) {
            return;
        }
        m_limite.stop();
        m_ocupado = false;
        if (vigia->future().resultCount() > 0 && vigia->result() && !vigia->result()->isError()) {
            recebido(vigia->result());
        } else {
            falhou();
        }
    });
    vigia->setFuture(promessa->future());
    m_limite.start();
    Ion *fonte = m_fonte.get();
    const QString lugar = m_lugar;
    QMetaObject::invokeMethod(fonte, [fonte, promessa, lugar] {
        fonte->fetchForecast(promessa, lugar);
    }, Qt::QueuedConnection);
    m_relogio.start(m_intervalo * 60 * 1000);
}

void Clima::recebido(const std::shared_ptr<Forecast> &previsao)
{
    const auto obs = previsao->lastObservation().value<LastObservation>();
    const auto converter = [this](const QVariant &c) -> QVariant {
        if (!c.isValid() || c.isNull()) {
            return {};
        }
        const double v = c.toDouble();
        return m_fahrenheit ? v * 9.0 / 5.0 + 32.0 : v;
    };
    m_temperatura = converter(obs.temperature());
    m_horas.clear();
    m_icone = obs.conditionIcon().toString();
    m_condicao = obs.currentConditions().toString();
    m_maxima = m_minima = {};
    if (FutureDays *dias = previsao->futureDays(); dias && dias->rowCount() > 0) {
        const QModelIndex hoje = dias->index(0, 0);
        m_maxima = converter(dias->data(hoje, FutureDays::HighTemp));
        m_minima = converter(dias->data(hoje, FutureDays::LowTemp));
        if (m_icone.isEmpty()) {
            m_icone = dias->data(hoje, FutureDays::ConditionIcon).toString();
        }
        // só a fonte do SerraOS as traz; com outra, o painel mostra o momento atual
        const QVariantList horas = dias->property("serraosHoras").toList();
        for (const QVariant &v : horas) {
            QVariantMap h = v.toMap();
            h[u"temperatura"_s] = converter(h[u"temperatura"_s]);
            m_horas.append(h);
        }
    }
    const auto estacao = previsao->station().value<Station>();
    m_local = estacao.place().toString();
    m_credito = previsao->metaData().value<MetaData>().credit();
    m_atualizado = QDateTime::currentDateTime();
    m_falhou = false;
    m_estado = m_temperatura.isValid() ? Pronto : Indisponivel;
    if (m_estado == Pronto && !m_jaAvisou) {
        m_jaAvisou = true;
        qWarning().noquote() << "serraos-topo: clima pronto (" << m_local << ")";
    }
    Q_EMIT mudou();
}

void Clima::falhou()
{
    m_ocupado = false;
    m_falhou = true;
    conferirValidade();
    Q_EMIT mudou();
    // tenta de novo mais cedo enquanto não há dados
    if (!m_atualizado.isValid()) {
        m_relogio.start(2 * 60 * 1000);
    }
}

void Clima::conferirValidade()
{
    const bool velho = !m_atualizado.isValid() || m_atualizado.secsTo(QDateTime::currentDateTime()) > validadeSegundos;
    const Estado novo = m_lugar.isEmpty() ? Configurar : (velho ? Indisponivel : Pronto);
    if (novo != m_estado) {
        m_estado = novo;
        Q_EMIT mudou();
    }
}

void Clima::buscar(const QString &texto)
{
    if (texto.trimmed().size() < 2 || !carregarFonte()) {
        ++m_busca;
        Q_EMIT locais({}, texto.trimmed().size() >= 2);
        return;
    }
    auto promessa = std::make_shared<QPromise<std::shared_ptr<Locations>>>();
    auto vigia = new QFutureWatcher<std::shared_ptr<Locations>>(this);
    connect(vigia, &QFutureWatcherBase::finished, this, [this, vigia, vez = ++m_busca] {
        vigia->deleteLater();
        if (vez != m_busca) {
            return; // já há uma busca mais nova
        }
        QVariantList lista;
        const bool respondeu = vigia->future().resultCount() > 0 && vigia->result() && !vigia->result()->isError();
        if (respondeu) {
            const auto &l = vigia->result();
            for (int i = 0; i < l->rowCount(); ++i) {
                const QModelIndex ix = l->index(i, 0);
                lista.append(QVariantMap{{u"lugar"_s, l->data(ix, Locations::PlaceInfo)}, {u"nome"_s, l->data(ix, Locations::DisplayName)}});
            }
        }
        Q_EMIT locais(lista, !respondeu);
    });
    vigia->setFuture(promessa->future());
    Ion *fonte = m_fonte.get();
    QMetaObject::invokeMethod(fonte, [fonte, promessa, t = texto.trimmed()] {
        fonte->findPlaces(promessa, t);
    }, Qt::QueuedConnection);
}
