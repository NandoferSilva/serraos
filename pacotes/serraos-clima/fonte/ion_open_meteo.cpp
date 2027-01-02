/*
    SPDX-FileCopyrightText: 2025 tusooa <tusooa@kazv.moe>
    SPDX-License-Identifier: LGPL-2.0-or-later

    SerraOS: fonte Open-Meteo do KDE (kdeplasma-addons, que só chega no Plasma 6.9),
    trazida para o Plasma 6.8. Mudanças: a previsão por hora vai à parte (o 6.8 não tem
    lugar para ela; ver "serraosHoras"), resposta de erro e campo vazio não viram 0, textos em português, direção do vento corrigida (lista com 16 pontos e campo
    wind_direction_10m), pedido em pt para os nomes de lugares.
*/

#include "ion_open_meteo.h"

#include <QLoggingCategory>
Q_LOGGING_CATEGORY(IONENGINE_OPEN_METEO, "serraos.clima.openmeteo", QtInfoMsg)

#include <KIO/StoredTransferJob>
#include <KPluginFactory>
#include <KUnitConversion/Value>

#include <QDate>
#include <QDateTime>
#include <QJsonArray>
#include <QJsonDocument>
#include <QJsonObject>
#include <QLocale>
#include <QTimeZone>
#include <QUrl>
#include <QUrlQuery>

#include <optional>

using namespace Qt::StringLiterals;

static const QString SEARCH_ENDPOINT = u"https://geocoding-api.open-meteo.com/v1/search"_s;
static const QString WEATHER_ENDPOINT = u"https://api.open-meteo.com/v1/forecast"_s;
static const QString CREDIT_URL = u"https://open-meteo.com"_s;
static const QUrlQuery WEATHER_QUERY{
    {u"daily"_s, u"weather_code,temperature_2m_max,temperature_2m_min,wind_direction_10m_dominant,precipitation_probability_mean"_s},
    {u"current"_s,
     u"temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,relative_humidity_2m,apparent_temperature,is_day,wind_speed_10m,wind_direction_10m,wind_gusts_10m,surface_pressure,relative_humidity_2m"_s},
    // as próximas horas, na mesma consulta: 8 bastam para "Agora" e mais quatro até 2 h depois dela
    {u"hourly"_s, u"temperature_2m,weather_code,is_day"_s},
    {u"forecast_hours"_s, u"8"_s},
    {u"timezone"_s, u"auto"_s},
    {u"timeformat"_s, u"unixtime"_s}};
static const QStringList ADMIN_AREA_KEYS{
    u"name"_s,
    u"admin4"_s,
    u"admin3"_s,
    u"admin2"_s,
    u"admin1"_s,
    u"country"_s,
};
static const QString PLACE_NAME_JOINER = u", "_s;
// taken from ion_noaa
static const QStringList WIND_DIRECTION_STRS{
    u"N"_s,
    u"NNE"_s,
    u"NE"_s,
    u"ENE"_s,
    u"E"_s,
    u"ESE"_s,
    u"SE"_s,
    u"SSE"_s,
    u"S"_s,
    u"SSW"_s,
    u"SW"_s,
    u"WSW"_s,
    u"W"_s,
    u"WNW"_s,
    u"NW"_s,
    u"NNW"_s,
};

// https://open-meteo.com/en/docs/geocoding-api
static QUrl searchPlacesUrl(const QString &placeQuery)
{
    QUrl url(SEARCH_ENDPOINT);
    QUrlQuery urlQuery{
        {u"name"_s, placeQuery},
        {u"language"_s, u"pt"_s},
    };
    url.setQuery(urlQuery);
    return url;
}

// https://open-meteo.com/en/docs
static QUrl getWeatherUrl(const QString &latitude, const QString &longitude)
{
    QUrl url(WEATHER_ENDPOINT);
    QUrlQuery urlQuery = WEATHER_QUERY;
    urlQuery.addQueryItem(u"latitude"_s, latitude);
    urlQuery.addQueryItem(u"longitude"_s, longitude);
    url.setQuery(urlQuery);
    return url;
}

static std::optional<QJsonObject> validateJob(KJob *job)
{
    auto jobCast = qobject_cast<KIO::StoredTransferJob *>(job);
    if (!jobCast) {
        return std::nullopt;
    }
    if (jobCast->error()) {
        return std::nullopt;
    }
    auto jd = QJsonDocument::fromJson(jobCast->data());
    if (!jd.isObject()) {
        return std::nullopt;
    }
    return jd.object();
}

// This is only displayed in the place search list. It is needed because
// multiple places across the world can share the same name, and we need
// to differentiate between them.
static QString formatPlaceName(const QJsonObject &place)
{
    QStringList names;

    for (const auto &k : ADMIN_AREA_KEYS) {
        auto adminAreaName = place[k].toString();
        if (!adminAreaName.isEmpty()) {
            names.append(adminAreaName);
        }
    }

    return names.join(PLACE_NAME_JOINER);
}

/// Returns the name to be displayed as the title of the applet.
/// Currently, this just returns the name of the smallest area.
/// Since this is what we get directly from the Open-Meteo API,
/// it is supposed to only include natural language.
static QString titleNameFromFormattedPlaceName(const QString &formatted)
{
    return formatted.split(PLACE_NAME_JOINER).first();
}

// https://en.wikipedia.org/wiki/Wind_direction
// open-meteo returns the direction in degrees, but
// weather applet expects a string direction
static QString windDirectionToStr(double dir)
{
    auto index = qRound(dir / 22.5) % 16;
    return WIND_DIRECTION_STRS[index];
}

QDateTime parseTimestamp(const qint64 &unixTimestamp, const QTimeZone &timezone)
{
    // 1. Instantiate QDateTime directly from the Unix epoch seconds in UTC
    QDateTime utcDateTime = QDateTime::fromMSecsSinceEpoch(unixTimestamp * 1000, QTimeZone::UTC);

    // 2. Convert the UTC time to the DST-aware target local timezone
    return utcDateTime.toTimeZone(timezone);
}

template<class T>
static void resolvePromise(QPromise<std::decay_t<T>> &promise, T &&result)
{
    promise.addResult(std::forward<T>(result));
    promise.finish();
}

template<class T>
static void cancelPromise(QPromise<std::decay_t<T>> &promise)
{
    promise.cancel();
}

struct OpenMeteoIon::Private {
    QHash<int, QString> weatherCodeToStrMapCommon;
    QHash<int, QString> weatherCodeToStrMapDay;
    QHash<int, QString> weatherCodeToStrMapNight;
    QHash<int, ConditionIcons> weatherCodeToIconMapCommon{
        {3, Overcast},
        {30, Overcast},
        {4, Haze},
        {40, Haze},
        {45, Haze},
        {48, Haze},
        {49, Haze},
        {5, Mist},
        {50, Mist},
        {51, Mist},
        {53, Mist},
        {55, Mist},
        {56, FreezingDrizzle},
        {57, FreezingDrizzle},
        {6, Rain},
        {60, LightRain},
        {61, LightRain},
        {63, Rain},
        {65, Rain},
        {66, FreezingRain},
        {67, FreezingRain},
        {68, RainSnow},
        {69, RainSnow},
        {7, Snow},
        {70, LightSnow},
        {71, LightSnow},
        {73, Snow},
        {75, Flurries},
        {8, Showers},
        {81, Showers},
        {82, Showers},
        {83, RainSnow},
        {84, RainSnow},
        {85, Snow},
        {86, Snow},
        {9, Thunderstorm},
        {90, Thunderstorm},
        {96, Thunderstorm},
        {999, NotAvailable},
    };
    QHash<int, ConditionIcons> weatherCodeToIconMapDay{
        {0, ClearDay},
        {1, FewCloudsDay},
        {10, FewCloudsDay},
        {2, PartlyCloudyDay},
        {20, PartlyCloudyDay},
        {80, ChanceShowersDay},
        {95, ChanceThunderstormDay},
    };
    QHash<int, ConditionIcons> weatherCodeToIconMapNight{
        {0, ClearNight},
        {1, FewCloudsNight},
        {10, FewCloudsNight},
        {2, PartlyCloudyNight},
        {20, PartlyCloudyNight},
        {80, ChanceShowersNight},
        {95, ChanceThunderstormNight},
    };

    Private()
        : weatherCodeToStrMapCommon{
              {1, u"poucas nuvens"_s},
              {10, u"poucas nuvens"_s},
              {2, u"parcialmente nublado"_s},
              {20, u"parcialmente nublado"_s},
              {3, u"nublado"_s},
              {30, u"nublado"_s},
              {4, u"névoa seca"_s},
              {40, u"névoa seca"_s},
              {45, u"nevoeiro"_s},
              {48, u"neblina com geada"_s},
              {49, u"neblina com geada"_s},
              {5, u"garoa"_s},
              {50, u"garoa"_s},
              {51, u"garoa fraca"_s},
              {53, u"garoa"_s},
              {55, u"garoa forte"_s},
              {56, u"garoa congelante"_s},
              {57, u"garoa congelante forte"_s},
              {6, u"chuva"_s},
              {60, u"chuva fraca"_s},
              {61, u"chuva fraca"_s},
              {63, u"chuva moderada"_s},
              {65, u"chuva forte"_s},
              {66, u"chuva congelante fraca"_s},
              {67, u"chuva congelante"_s},
              {68, u"chuva e neve fracas"_s},
              {69, u"chuva e neve fortes"_s},
              {7, u"neve"_s},
              {70, u"neve fraca"_s},
              {71, u"neve fraca"_s},
              {73, u"neve moderada"_s},
              {75, u"neve forte"_s},
              {8, u"pancadas de chuva"_s},
              {80, u"pancadas de chuva fracas"_s},
              {81, u"pancadas de chuva"_s},
              {82, u"pancadas de chuva fortes"_s},
              {83, u"pancadas de chuva e neve fracas"_s},
              {84, u"pancadas de chuva e neve fortes"_s},
              {85, u"pancadas de neve fracas"_s},
              {86, u"pancadas de neve"_s},
              {9, u"trovoada"_s},
              {90, u"trovoada"_s},
              {95, u"trovoada fraca"_s},
              {96, u"trovoada forte"_s},
              {999, u"sem dados"_s},
          }
          , weatherCodeToStrMapDay{
        {0, u"ensolarado"_s},
    }
          , weatherCodeToStrMapNight{
        {0, u"céu limpo"_s},
    }
    {
        weatherCodeToStrMapDay.insert(weatherCodeToStrMapCommon);
        weatherCodeToStrMapNight.insert(weatherCodeToStrMapCommon);
        weatherCodeToIconMapDay.insert(weatherCodeToIconMapCommon);
        weatherCodeToIconMapNight.insert(weatherCodeToIconMapCommon);
    }

    QString weatherCodeToStr(int code, bool isDay) const
    {
        if (isDay) {
            return weatherCodeToStrMapDay.contains(code) ? weatherCodeToStrMapDay[code] : u"sem dados"_s;
        } else {
            return weatherCodeToStrMapNight.contains(code) ? weatherCodeToStrMapNight[code] : u"sem dados"_s;
        }
    }

    ConditionIcons weatherCodeToIconCode(int code, bool isDay) const
    {
        if (isDay) {
            return weatherCodeToIconMapDay.contains(code) ? weatherCodeToIconMapDay[code] : NotAvailable;
        } else {
            return weatherCodeToIconMapNight.contains(code) ? weatherCodeToIconMapNight[code] : NotAvailable;
        }
    }
};

OpenMeteoIon::OpenMeteoIon(QObject *parent)
    : Ion(parent)
    , d(std::make_unique<Private>())
{
    qCDebug(IONENGINE_OPEN_METEO) << "loaded OpenMeteo";
}

OpenMeteoIon::~OpenMeteoIon() = default;

void OpenMeteoIon::findPlaces(std::shared_ptr<QPromise<std::shared_ptr<Locations>>> promise, const QString &query)
{
    promise->start();
    auto job = KIO::storedGet(searchPlacesUrl(query), KIO::Reload, KIO::HideProgressInfo);
    connect(
        job,
        &KJob::result,
        this,
        [job, promise, query]() {
            auto res = validateJob(job);
            const auto locations = std::make_shared<Locations>();
            if (!res.has_value() || res.value()[u"error"_s].toBool()) {
                locations->setError(); // não chegou resposta: é diferente de não achar a cidade
                resolvePromise(*promise, locations);
                return;
            }
            qCDebug(IONENGINE_OPEN_METEO) << "validated" << res.value();
            const QJsonArray places = std::move(res).value()[u"results"_s].toArray();

            for (const auto &place : places) {
                const QJsonObject o = place.toObject();
                const double latitude = o[u"latitude"_s].toDouble();
                const double longitude = o[u"longitude"_s].toDouble();
                const QString name = formatPlaceName(o);
                Location location;
                location.setDisplayName(name);
                location.setStation(name);
                location.setCoordinates(QPointF(latitude, longitude));
                location.setPlaceInfo(u"%1||%2||%3"_s.arg(name).arg(latitude).arg(longitude));
                locations->addLocation(location);
            }
            resolvePromise(*promise, locations);
        },
        Qt::SingleShotConnection);
}

void OpenMeteoIon::fetchForecast(std::shared_ptr<QPromise<std::shared_ptr<Forecast>>> promise, const QString &placeInfo)
{
    promise->start();
    const auto coords = placeInfo.split(u"||"_s);
    if (coords.size() != 3) {
        promise->finish();
        return;
    }
    auto url = getWeatherUrl(coords[1], coords[2]);
    if (url.isEmpty()) {
        promise->finish();
        return;
    }
    auto job = KIO::storedGet(url, KIO::Reload, KIO::HideProgressInfo);
    qCDebug(IONENGINE_OPEN_METEO) << "get weather for" << url;
    connect(
        job,
        &KJob::result,
        this,
        [job, promise, coords, this]() {
            const auto locale = QLocale::system();
            auto res = validateJob(job);
            // sem temperatura (erro do serviço, página de um portal de Wi-Fi) não há leitura
            if (!res.has_value() || !res.value()[u"current"_s][u"temperature_2m"_s].isDouble()) {
                promise->finish();
                return;
            }

            const auto data = std::make_shared<Forecast>();
            qCDebug(IONENGINE_OPEN_METEO) << "validated" << res.value();
            const QJsonObject j = std::move(res).value();
            const QJsonObject current = j[u"current"_s].toObject();
            const auto timezone = QTimeZone(j[u"timezone"_s].toString().toLocal8Bit());
            auto time = parseTimestamp(current[u"time"_s].toInteger(), timezone);
            const int currentIsDay = !!current[u"is_day"_s].toInt();
            Station station;
            station.setPlace(titleNameFromFormattedPlaceName(coords[0]));
            station.setCoordinates(coords[1].toDouble(), coords[2].toDouble());
            data->setStation(station);
            MetaData metaData;
            metaData.setTemperatureUnit(KUnitConversion::Celsius);
            metaData.setWindSpeedUnit(KUnitConversion::KilometerPerHour);
            metaData.setPressureUnit(KUnitConversion::Hectopascal);
            metaData.setHumidityUnit(KUnitConversion::Percent);
            metaData.setCredit(u"Dados do Open-Meteo"_s);
            metaData.setCreditURL(CREDIT_URL);
            data->setMetadata(metaData);
            LastObservation lastObservation;
            lastObservation.setTemperature(current[u"temperature_2m"_s].toDouble());
            lastObservation.setObservationTimestamp(time);
            // SerraOS: um campo que a resposta não trouxe fica sem valor, e não com zero
            const auto seHouver = [](const QJsonValue &v, const auto &usar) {
                if (v.isDouble()) {
                    usar(v.toDouble());
                }
            };
            seHouver(current[u"weather_code"_s], [&](double v) {
                lastObservation.setCurrentConditions(d->weatherCodeToStr(int(v), currentIsDay));
                lastObservation.setConditionIcon(getWeatherIcon(d->weatherCodeToIconCode(int(v), currentIsDay)));
            });
            seHouver(current[u"apparent_temperature"_s], [&](double v) { lastObservation.setWindchill(v); });
            seHouver(current[u"wind_speed_10m"_s], [&](double v) { lastObservation.setWindSpeed(v); });
            seHouver(current[u"wind_gusts_10m"_s], [&](double v) { lastObservation.setWindGust(v); });
            seHouver(current[u"wind_direction_10m"_s], [&](double v) { lastObservation.setWindDirection(windDirectionToStr(v)); });
            seHouver(current[u"surface_pressure"_s], [&](double v) { lastObservation.setPressure(v); });
            seHouver(current[u"relative_humidity_2m"_s], [&](double v) { lastObservation.setHumidity(v); });
            data->setLastObservation(lastObservation);


            // SerraOS: o que o painel do Tempo mostra por hora. Vai numa propriedade dos próximos dias, que o
            // miniaplicativo do KDE ignora. Uma hora sem valor encerra a lista: nada de zero no lugar dela
            const auto horas = [this](const QJsonObject &h, const QTimeZone &fuso) {
                QVariantList lista;
                const QJsonArray quando = h[u"time"_s].toArray(), graus = h[u"temperature_2m"_s].toArray();
                const QJsonArray codigo = h[u"weather_code"_s].toArray(), dia = h[u"is_day"_s].toArray();
                for (qsizetype i = 0; i < quando.size(); ++i) {
                    if (!graus.at(i).isDouble() || !codigo.at(i).isDouble() || !dia.at(i).isDouble()) {
                        break;
                    }
                    const QDateTime t = parseTimestamp(quando[i].toInteger(), fuso);
                    const bool deDia = dia[i].toInt() != 0;
                    lista.append(QVariantMap{{u"quando"_s, t.toSecsSinceEpoch()},
                                             {u"hora"_s, t.toString(t.time().minute() ? u"HH:mm"_s : u"HH'h'"_s)},
                                             {u"temperatura"_s, graus[i].toDouble()},
                                             {u"icone"_s, getWeatherIcon(d->weatherCodeToIconCode(codigo[i].toInt(), deDia))},
                                             {u"condicao"_s, d->weatherCodeToStr(codigo[i].toInt(), deDia)}});
                }
                return lista;
            };
            const auto futureDays = std::make_shared<FutureDays>();

            const QJsonObject dailyForecast = j[u"daily"_s].toObject();
            const qsizetype numDays = dailyForecast[u"time"_s].toArray().size();
            for (qsizetype day = 0; day < numDays; ++day) {
                auto forecastDate = parseTimestamp(dailyForecast[u"time"_s].toArray()[day].toInteger(), timezone);
                FutureDayForecast futureDayForecast(forecastDate);
                FutureForecast futureForecast;
                const bool isDay = true;
                seHouver(dailyForecast[u"weather_code"_s].toArray().at(day), [&](double v) {
                    futureForecast.setConditionIcon(getWeatherIcon(d->weatherCodeToIconCode(int(v), isDay)));
                    futureForecast.setCondition(d->weatherCodeToStr(int(v), isDay));
                });
                seHouver(dailyForecast[u"temperature_2m_max"_s].toArray().at(day), [&](double v) { futureForecast.setHighTemp(v); });
                seHouver(dailyForecast[u"temperature_2m_min"_s].toArray().at(day), [&](double v) { futureForecast.setLowTemp(v); });
                seHouver(dailyForecast[u"precipitation_probability_mean"_s].toArray().at(day), [&](double v) { futureForecast.setConditionProbability(v); });
                futureDayForecast.setDaytime(futureForecast);
                futureDays->addDay(futureDayForecast);
            }
            futureDays->setProperty("serraosHoras", horas(j[u"hourly"_s].toObject(), timezone));
            data->setFutureDays(futureDays);

            resolvePromise(*promise, data);
        },
        Qt::SingleShotConnection);
}

K_PLUGIN_CLASS_WITH_JSON(OpenMeteoIon, "metadata.json")

#include "ion_open_meteo.moc"
