#pragma once
#include <QHash>
#include <QObject>
#include <QQmlEngine>
#include <QQuickItem>
#include <QQuickWindow>
class Olheiro : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
public:
    using QObject::QObject;
    Q_INVOKABLE QList<QObject *> janelas() const;
    Q_INVOKABLE QString classes(QObject *o) const;
    Q_INVOKABLE QQuickItem *fundoNativo(QObject *janela) const;
    // esconde o fundo nativo e mantém o desfoque arredondado do tamanho da janela, menos a folga
    Q_INVOKABLE bool vestir(QObject *janela, qreal raio, bool vidro);
    Q_INVOKABLE void despir(QObject *janela);
    Q_INVOKABLE void restringir(QObject *janela, const QRect &onde) { janela->setProperty("restrictedPopupGeometry", onde); }
private Q_SLOTS:
    void refazer();
private:
    void aplicar(QQuickWindow *j);
    struct Roupa { qreal raio; bool vidro; };
    QHash<QQuickWindow *, Roupa> m_roupas;
};
