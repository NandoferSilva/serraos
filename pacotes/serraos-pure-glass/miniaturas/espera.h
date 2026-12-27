// SerraOS — miniaturas da Dock: quanto o mouse precisa ficar parado num aplicativo até o seletor aparecer. O tempo é o
// do próprio Plasma (ToolTipArea), que por padrão espera 700 ms em todas as dicas; aqui ele muda só nos aplicativos da
// Dock. Quem desligou as dicas no KDE, ou já escolheu um tempo menor, continua com a escolha dele.
//
// DEPENDE DE UM DETALHE INTERNO DO PLASMA 6.8 (libplasma): a ToolTipArea relê o tempo em "settingsChanged". Se esse nome
// faltar numa versão nova, nada acontece e vale o tempo do Plasma.
#pragma once

#include <KConfigWatcher>
#include <QObject>
#include <QPointer>
#include <QQmlEngine>
#include <QQuickItem>

class Espera : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(QList<QQuickItem *> tarefas READ tarefas WRITE definirTarefas NOTIFY tarefasMudaram)
    Q_PROPERTY(int ms READ ms WRITE definirMs NOTIFY msMudou)

public:
    explicit Espera(QObject *parent = nullptr);

    QList<QQuickItem *> tarefas() const;
    void definirTarefas(const QList<QQuickItem *> &itens);
    int ms() const { return m_ms; }
    void definirMs(int ms);

Q_SIGNALS:
    void tarefasMudaram();
    void msMudou();

private:
    void aplicar();

    QList<QPointer<QQuickItem>> m_tarefas;
    KConfigWatcher::Ptr m_plasmarc;
    int m_ms = 0;
};
