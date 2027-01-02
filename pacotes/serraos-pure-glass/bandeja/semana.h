// SerraOS — bandeja do topo (0.7.19): os dias que a previsão do Plasma já trouxe, com a data no fuso da cidade. No QML a data viraria a do
// fuso do computador, e um dia poderia sair com o nome do anterior. Só lê o modelo do miniaplicativo: o que faltar nele continua faltando aqui.
#pragma once
#include <QAbstractItemModel>
#include <QDateTime>
#include <QObject>
#include <QQmlEngine>

class Semana : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
public:
    using QObject::QObject;
    // [{data: "2027-01-03", hoje, icone, condicao, chance, maxima, minima, noite: {icone, condicao, chance}}]; "noite" só quando a fonte separa os períodos
    Q_INVOKABLE QVariantList ler(QObject *objeto) const
    {
        const auto *m = qobject_cast<QAbstractItemModel *>(objeto);
        QVariantList dias;
        if (!m) return dias;
        QHash<QByteArray, int> papel;
        const auto nomes = m->roleNames();
        for (auto i = nomes.begin(); i != nomes.end(); ++i) papel.insert(i.value(), i.key());
        for (int c = 0; c < m->columnCount(); ++c) {
            const auto valor = [&](int linha, const char *nome) { const auto p = papel.constFind(nome); return p == papel.constEnd() || linha >= m->rowCount() ? QVariant() : m->data(m->index(linha, c), *p); };
            QDateTime t = valor(0, "timestamp").toDateTime();
            if (!t.isValid()) continue;
            // a meia-noite de um dia em que o relógio muda pode chegar como 23h da véspera
            if (t.time().hour() == 23 && t.time().minute() == 0) t = t.addSecs(3600);
            const QDate hoje = QDateTime::currentDateTimeUtc().toTimeZone(t.timeZone()).date();
            if (t.date() < hoje) continue;         // leitura de antes da meia-noite: aquele dia já passou
            QVariantMap d{{QStringLiteral("data"), t.date().toString(Qt::ISODate)}, {QStringLiteral("hoje"), t.date() == hoje}};
            const auto por = [](QVariantMap &onde, const QString &nome, const QVariant &v, const QVariant &outro = {}) { if (v.isValid() && !v.isNull()) onde.insert(nome, v); else if (outro.isValid() && !outro.isNull()) onde.insert(nome, outro); };
            QVariantMap noite;
            for (int l = 0; l < 2; ++l) {
                QVariantMap &o = l ? noite : d;
                por(o, QStringLiteral("icone"), valor(l, "conditionIcon"));
                por(o, QStringLiteral("condicao"), valor(l, "condition"));
                por(o, QStringLiteral("chance"), valor(l, "conditionProbability"));
            }
            por(d, QStringLiteral("maxima"), valor(0, "highTemp"), valor(1, "highTemp"));
            por(d, QStringLiteral("minima"), valor(0, "lowTemp"), valor(1, "lowTemp"));
            if (!noite.isEmpty()) d.insert(QStringLiteral("noite"), noite);
            dias.append(d);
        }
        return dias;
    }
};
