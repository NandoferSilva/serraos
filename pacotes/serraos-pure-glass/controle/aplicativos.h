// SerraOS — Central de Controle (0.7): quais aplicativos ainda têm janela aberta, para o aviso de saída pendente.
// Usa a lista de janelas do próprio Plasma (LibTaskManager, a mesma da Dock), só enquanto "ativo".
//  - aplicativo: o nome real, só quando TODAS as janelas abertas são de um único aplicativo. O KWin sabe
//    quais janelas faltam fechar, mas só as diz dentro de um texto traduzido, que não lemos; com um só
//    aplicativo aberto, a que falta é dele. Com mais de um, fica vazio.
//  - quantos: aplicativos com janela aberta
//  - telaCheia: a janela ativa está em tela cheia
#pragma once

#include <QObject>
#include <QQmlEngine>
#include <QTimer>

#include <memory>

namespace TaskManager
{
class WindowTasksModel;
}

class AplicativosAbertos : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(bool ativo READ ativo WRITE definirAtivo NOTIFY mudou)
    Q_PROPERTY(QString aplicativo READ aplicativo NOTIFY mudou)
    Q_PROPERTY(int quantos READ quantos NOTIFY mudou)
    Q_PROPERTY(bool telaCheia READ telaCheia NOTIFY mudou)

public:
    explicit AplicativosAbertos(QObject *parent = nullptr);
    ~AplicativosAbertos() override;

    bool ativo() const { return m_modelo != nullptr; }
    void definirAtivo(bool sim);
    QString aplicativo() const { return m_aplicativo; }
    int quantos() const { return m_quantos; }
    bool telaCheia() const { return m_telaCheia; }

Q_SIGNALS:
    void mudou();

private:
    void ler();
    std::unique_ptr<TaskManager::WindowTasksModel> m_modelo;
    QTimer m_juntar; // várias mudanças do mesmo instante viram uma leitura
    QString m_aplicativo;
    int m_quantos = 0;
    bool m_telaCheia = false;
};
