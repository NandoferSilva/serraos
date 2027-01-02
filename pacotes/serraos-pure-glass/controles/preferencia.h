// SerraOS — controles: as escolhas de quem prefere o do Plasma nos painéis da bandeja (serraos-pure-glass controles, listas, linha e dicas voltar). Só são lidas, e valem na hora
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
    Q_PROPERTY(bool linhaDoPlasma READ linhaDoPlasma NOTIFY doPlasmaMudou)      // a escala da linha do som
    Q_PROPERTY(bool aparelhosDoPlasma READ aparelhosDoPlasma NOTIFY doPlasmaMudou)    // Discos e dispositivos, Gerenciamento de energia e Configurações da tela
    Q_PROPERTY(bool listasDoPlasma READ listasDoPlasma NOTIFY doPlasmaMudou)    // Área de transferência e a grade Notificações e status
    Q_PROPERTY(bool previsaoDoPlasma READ previsaoDoPlasma NOTIFY doPlasmaMudou)    // Previsão do tempo, na bandeja
    Q_PROPERTY(bool dicasDoPlasma READ dicasDoPlasma NOTIFY doPlasmaMudou)      // as dicas dos ícones com um painel aberto
public:
    explicit Preferencia(QObject *pai = nullptr);
    bool doPlasma() const { return m_doPlasma; }
    bool linhaDoPlasma() const { return m_linha; }
    bool aparelhosDoPlasma() const { return m_aparelhos; }
    bool listasDoPlasma() const { return m_listas; }
    bool previsaoDoPlasma() const { return m_previsao; }
    bool dicasDoPlasma() const { return m_dicas; }
Q_SIGNALS:
    void doPlasmaMudou();
private:
    KSharedConfig::Ptr m_pref;
    KConfigWatcher::Ptr m_vigia;
    bool m_doPlasma = false, m_linha = false, m_dicas = false, m_listas = false, m_aparelhos = false, m_previsao = false;
};
