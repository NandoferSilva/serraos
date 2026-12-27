// SerraOS — miniaturas da Dock: a espiada. Com o ponteiro na imagem de uma janela, o KWin mostra só ela, no lugar dela
// (o efeito nativo "Realçar janela"). Nenhuma janela é ativada, elevada, minimizada ou restaurada por aqui.
//
// O EFEITO NÃO SABE QUANDO QUEM O PEDIU ACABA: se o Plasma sai no meio, as outras janelas ficam escondidas. Por isso
// a espiada em curso deixa uma marca na pasta da sessão (some ao sair dela). Ao terminar de forma normal, o pedido é
// desfeito aqui mesmo; se o Plasma caiu, quem o substitui encontra a marca e o desfaz ao nascer, uma vez. Sem marca,
// nada é pedido: o realce de outro componente (o Alt+Tab usa o mesmo efeito) não é interrompido.
#pragma once

#include <QObject>
#include <QQmlEngine>

class Realce : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(QString janela READ janela NOTIFY janelaMudou) // a que se está vendo, ou vazio

public:
    explicit Realce(QObject *parent = nullptr);
    ~Realce() override;

    QString janela() const { return m_janela; }
    Q_INVOKABLE void mostrar(const QString &janela);
    Q_INVOKABLE void largar();

Q_SIGNALS:
    void janelaMudou();

private:
    QString m_janela;
};
