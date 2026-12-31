// SerraOS — controles: a escolha de quem prefere os controles do Plasma nos painéis da bandeja (serraos-pure-glass controles voltar). Só é lida, e vale na hora
#pragma once
#include <KConfigWatcher>
#include <KSharedConfig>
#include <QObject>
#include <QQmlEngine>

class Preferencia : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
    Q_PROPERTY(bool doPlasma READ doPlasma NOTIFY doPlasmaMudou)
public:
    explicit Preferencia(QObject *pai = nullptr);
    bool doPlasma() const { return m_doPlasma; }
Q_SIGNALS:
    void doPlasmaMudou();
private:
    KSharedConfig::Ptr m_pref;
    KConfigWatcher::Ptr m_vigia;
    bool m_doPlasma = false;
};
