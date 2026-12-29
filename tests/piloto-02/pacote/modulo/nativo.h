// SerraOS — indicadores: o serviço e a janela que o próprio Plasma usa para volume, brilho e demais avisos rápidos, neste mesmo
// processo. Só encontra os dois e acerta o contorno do desfoque; posição, duração, foco, cliques e a preferência de ocultar
// continuam a cargo do Plasma. O que faltar deixa o indicador nativo como está.
#pragma once
#include <QObject>
#include <QPointer>
#include <QQmlEngine>
#include <QQuickItem>
#include <QQuickWindow>

class Nativo : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
public:
    using QObject::QObject;
    Q_INVOKABLE QObject *servico() const;                                       // avisa cada mensagem antes de mostrar a janela
    Q_INVOKABLE QObject *janela() const;                                        // nasce na primeira mensagem
    Q_INVOKABLE bool vestir(QObject *janela, qreal raio, bool vidro);           // tira o fundo nativo; pode ser repetido
    Q_INVOKABLE void despir();
private Q_SLOTS:
    void contornar();
private:
    QPointer<QQuickWindow> m_janela;
    QPointer<QQuickItem> m_fundo;
    qreal m_raio = 0;
    bool m_vidro = false;
};
