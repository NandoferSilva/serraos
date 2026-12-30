// SerraOS — avisos: o vidro de uma janela de aviso do Plasma. Cada aviso tem a sua; some com ela. Só troca quem pinta o fundo e
// acerta o contorno do desfoque: posição, duração, foco e empilhamento continuam a cargo do Plasma.
#pragma once
#include <QPointer>
#include <QQmlEngine>
#include <QQuickItem>
#include <QQuickWindow>

class Vidraca : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(QObject *janela READ janela WRITE setJanela NOTIFY mudou)
    Q_PROPERTY(qreal raio MEMBER m_raio NOTIFY mudou)
    Q_PROPERTY(bool vidro MEMBER m_vidro NOTIFY mudou)
    Q_PROPERTY(bool pronta READ pronta NOTIFY mudou)
public:
    explicit Vidraca(QObject *pai = nullptr);
    ~Vidraca() override;
    QObject *janela() const { return m_janela; }
    void setJanela(QObject *janela);
    bool pronta() const { return m_fundo; }
    Q_INVOKABLE void largar();
Q_SIGNALS:
    void mudou();
private Q_SLOTS:
    void contornar();
private:
    QPointer<QQuickWindow> m_janela;
    QPointer<QQuickItem> m_fundo;
    qreal m_raio = 18;
    bool m_vidro = false;
};
