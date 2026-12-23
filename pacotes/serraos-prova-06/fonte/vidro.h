// SerraOS — prova 0.6 r7: preferência de vidro do usuário (a mesma da Central de Aplicativos,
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
    Q_PROPERTY(bool proprio READ proprio NOTIFY mudou)      // [Dock] VidroProprio em serraos-topo-livrerc
    Q_PROPERTY(int acabamento READ acabamento NOTIFY mudou) // [Dock] Acabamento: 1 = r9, 2 = r10, 3 = r13 (padrão)
    Q_PROPERTY(bool simbolosSerra READ simbolosSerra NOTIFY mudou) // [Topo] Simbolos: serra (padrão) | nativos
    Q_PROPERTY(bool capsulaComBorda READ capsulaComBorda NOTIFY mudou) // [Dock] Capsula: limpa (padrão) | borda (estudo da r13)
    Q_PROPERTY(bool reflexoNoClima READ reflexoNoClima NOTIFY mudou) // [Topo] ReflexoGrafite: clima (padrão) | nenhum
    Q_PROPERTY(int tamanhoLancador READ tamanhoLancador NOTIFY mudou) // [Dock] TamanhoLancador (px, padrão 44)

public:
    explicit Vidro(QObject *parent = nullptr);
    QString nivel() const { return m_nivel; }
    bool desfoque() const { return m_desfoque; }
    bool proprio() const { return m_proprio; }
    int tamanhoLancador() const { return m_tamanhoLancador; }
    int acabamento() const { return m_acabamento; }
    bool simbolosSerra() const { return m_simbolosSerra; }
    bool capsulaComBorda() const { return m_capsulaComBorda; }
    bool reflexoNoClima() const { return m_reflexoNoClima; }
    Q_INVOKABLE void conferirDesfoque() {}
    ~Vidro() override;

Q_SIGNALS:
    void mudou();

private:
    void ler();
    KSharedConfigPtr m_pref, m_topo;
    KConfigWatcher::Ptr m_vigia, m_vigiaTopo;
    QString m_nivel = QStringLiteral("medium");
    void definirDesfoque(bool d, const char *origem);
    std::unique_ptr<GerenteDeEfeitos> m_efeitos;
    bool m_desfoque = false; // sólido até o KWin confirmar o desfoque
    bool m_proprio = true;
    int m_tamanhoLancador = 44;
    int m_acabamento = 3;
    bool m_capsulaComBorda = false;
    bool m_reflexoNoClima = true;
    bool m_simbolosSerra = true;
};
