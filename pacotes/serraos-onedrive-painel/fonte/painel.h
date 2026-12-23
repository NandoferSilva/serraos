// SerraOS — Painel do OneDrive: as contas, a bandeja e os avisos
#pragma once
#include <KConfigWatcher>
#include <KSharedConfig>
#include <QObject>
#include <QTimer>
#include "conta.h"

class QSystemTrayIcon;
class QMenu;
class QAction;

class Painel : public QObject
{
    Q_OBJECT
    Q_PROPERTY(QList<QObject *> contas READ contas CONSTANT)
    Q_PROPERTY(QString resumo READ resumo NOTIFY mudou)
public:
    explicit Painel(QObject *parent = nullptr);
    QList<QObject *> contas() const;
    QString resumo() const;
    void criarBandeja();
    bool temBandeja() const { return m_bandeja != nullptr; }
    Q_INVOKABLE void pausarTudo();
    Q_INVOKABLE void retomarTudo();
Q_SIGNALS:
    void mudou();
    void mostrarJanela();
    void alternarJanela();
    void sair();
private:
    QString estadoGeral() const;
    void atualizarBandeja();
    QList<Conta *> m_contas;
    QTimer m_relogio, m_relogioTamanho;
    QSystemTrayIcon *m_bandeja = nullptr;
    QMenu *m_menu = nullptr;
    KSharedConfigPtr m_topo;
    KConfigWatcher::Ptr m_vigiaTopo;
    bool m_nuvemSerra = false;
};
