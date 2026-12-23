// SerraOS — Pure Glass 0.6 · r7: preferência de vidro do usuário (a mesma da Central de Aplicativos,
// ~/.config/serraos-pure-glassrc [Materiais] Transparencia) para a Dock. Aviso pelo KConfig.
// Desfoque disponível: o KWin 6.8 anuncia pelo protocolo Wayland ext-background-effect-v1
// (evento "capabilities", reenviado a cada carga ou descarga do efeito). É o mesmo aviso que a
// libplasma usa. Nada de consulta periódica.
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>

#include <QObject>
#include <QQmlEngine>

#include <memory>

class GerenteDeEfeitos;

class Vidro : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
    Q_PROPERTY(QString nivel READ nivel NOTIFY mudou)       // off | low | medium | high
    Q_PROPERTY(bool desfoque READ desfoque NOTIFY mudou)    // efeito de desfoque do KWin carregado

public:
    explicit Vidro(QObject *parent = nullptr);
    QString nivel() const { return m_nivel; }
    bool desfoque() const { return m_desfoque; }
    Q_INVOKABLE void conferirDesfoque() {}
    ~Vidro() override;

Q_SIGNALS:
    void mudou();

private:
    void ler();
    KSharedConfigPtr m_pref;
    KConfigWatcher::Ptr m_vigia;
    QString m_nivel = QStringLiteral("medium");
    void definirDesfoque(bool d, const char *origem);
    std::unique_ptr<GerenteDeEfeitos> m_efeitos;
    bool m_desfoque = false; // sólido até o KWin confirmar o desfoque
};
