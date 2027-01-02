// SerraOS — controles: a última coisa usada numa janela foi o teclado ou o ponteiro? O anel de foco só aparece com o teclado (pedido de Fernando,
// 02/01/2027): o Plasma leva o foco junto com o ponteiro, e ele ficava à vista quando o ponteiro saía do painel.
#pragma once
#include <QPointer>
#include <QPointF>
#include <QQmlEngine>
#include <QQuickItem>
#include <QQuickWindow>

class Entrada : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(QQuickItem *item READ item WRITE definirItem NOTIFY itemMudou)
    Q_PROPERTY(bool teclado READ teclado NOTIFY tecladoMudou)
    // com o foco num item da lista e o anel escondido, o primeiro Tab mostra onde ele está, sem sair dali
    Q_PROPERTY(bool mostrarNoTab MEMBER m_mostrar NOTIFY mostrarMudou)
public:
    explicit Entrada(QObject *pai = nullptr);
    QQuickItem *item() const { return m_item; }
    void definirItem(QQuickItem *i);
    bool teclado() const { return m_teclado; }
    bool eventFilter(QObject *o, QEvent *e) override;
Q_SIGNALS:
    void itemMudou();
    void tecladoMudou();
    void mostrarMudou();
private:
    void vigiar(QQuickWindow *j);
    void definir(bool t);
    QPointer<QQuickItem> m_item;
    QPointer<QQuickWindow> m_janela;
    QPointF m_onde;
    bool m_teclado = false, m_mostrar = false;
};
