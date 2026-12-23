// SerraOS — Pure Glass 0.6 · r6: "Mostrar área de trabalho" do KWin (o mesmo do miniaplicativo do KDE):
// esconde as janelas e, no segundo clique, devolve só as que ele escondeu.
#pragma once

#include <QObject>
#include <QQmlEngine>

class AreaDeTrabalho : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(bool mostrando READ mostrando WRITE definirMostrando NOTIFY mudou)

public:
    explicit AreaDeTrabalho(QObject *parent = nullptr);
    bool mostrando() const { return m_mostrando; }
    void definirMostrando(bool sim);
    Q_INVOKABLE void alternar();

Q_SIGNALS:
    void mudou();

private Q_SLOTS:
    void kwinAvisou(bool mostrando);

private:
    bool m_mostrando = false;
};
