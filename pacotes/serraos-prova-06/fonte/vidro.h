// SerraOS — prova 0.6 r6: preferência de vidro do usuário (a mesma da Central de Aplicativos,
// ~/.config/serraos-pure-glassrc [Materiais] Transparencia) para a Dock. Aviso pelo KConfig.
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>

#include <QObject>
#include <QQmlEngine>

class Vidro : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
    Q_PROPERTY(QString nivel READ nivel NOTIFY mudou)       // off | low | medium | high
    Q_PROPERTY(bool desfoque READ desfoque NOTIFY mudou)    // efeito de desfoque do KWin carregado
    Q_PROPERTY(bool proprio READ proprio NOTIFY mudou)      // [Dock] VidroProprio em serraos-topo-livrerc

public:
    explicit Vidro(QObject *parent = nullptr);
    QString nivel() const { return m_nivel; }
    bool desfoque() const { return m_desfoque; }
    bool proprio() const { return m_proprio; }
    Q_INVOKABLE void conferirDesfoque();

Q_SIGNALS:
    void mudou();

private:
    void ler();
    KSharedConfigPtr m_pref, m_topo;
    KConfigWatcher::Ptr m_vigia, m_vigiaTopo;
    QString m_nivel = QStringLiteral("medium");
    bool m_desfoque = true;
    bool m_proprio = true;
};
