// SerraOS — Pure Glass: a cidade escolhida no Tempo do topo vale para o sistema (0.7.18, pedido de Fernando). Leva a escolha
// para quem também guarda uma cidade: a previsão do tempo do Plasma (na bandeja, na área de trabalho ou num painel) e o
// nascer e pôr do sol, que comandam a troca claro/escuro e a luz noturna. E tira da barra a previsão da bandeja, que
// repetiria o que o topo já mostra: ela fica na lista da seta.
// O que você escolheu à parte continua seu: uma previsão com outra cidade, a localização automática ou horários fixos.
#pragma once

#include <QObject>
#include <QPointer>
#include <QQmlEngine>
#include <QSet>
#include <QTimer>

#include <Plasma/Applet>

class CidadeDoSistema : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(Plasma::Applet *plasmoide MEMBER m_plasmoide NOTIFY plasmoideMudou)

public:
    explicit CidadeDoSistema(QObject *parent = nullptr);

    // escolhida: a pessoa acabou de trocar a cidade no topo, e "anterior" é a que estava lá
    Q_INVOKABLE void levar(const QString &provedor, const QString &lugar, const QString &nome, const QString &anterior = {}, bool escolhida = false);
    // uma vez por usuário, e só se ele ainda não tiver escolhido onde a previsão aparece; false: a bandeja ainda não existe
    Q_INVOKABLE bool tirarDaBarra();

Q_SIGNALS:
    void plasmoideMudou();
    void chegouOutro(); // entrou um miniaplicativo ou um painel novo no Plasma

private:
    QList<Plasma::Applet *> todos(const QString &plugin);
    void sol(const QString &lugar, const QString &anterior, bool escolhida);
    QPointer<Plasma::Applet> m_plasmoide;
    QSet<QObject *> m_vigiados;
    QTimer m_espera;
};
