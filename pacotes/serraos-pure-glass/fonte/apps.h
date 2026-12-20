// SerraOS — lista de aplicativos da Central (KService: só APIs públicas do KDE)
#pragma once

#include <QList>
#include <QObject>
#include <QString>

class Apps : public QObject
{
    Q_OBJECT
    Q_PROPERTY(QString busca READ busca WRITE definirBusca NOTIFY mudou)
    Q_PROPERTY(int filtro READ filtro WRITE definirFiltro NOTIFY mudou)
    Q_PROPERTY(int quantidade READ quantidade NOTIFY mudou)
    Q_PROPERTY(int revisao READ revisao NOTIFY mudou)
    Q_PROPERTY(QStringList filtros READ filtros CONSTANT)

public:
    explicit Apps(QObject *pai = nullptr);

    QString busca() const { return m_busca; }
    void definirBusca(const QString &texto);
    int filtro() const { return m_filtro; }
    void definirFiltro(int filtro);
    int quantidade() const { return m_visiveis.size(); }
    int revisao() const { return m_revisao; }
    QStringList filtros() const;

    Q_INVOKABLE QString nome(int i) const;
    Q_INVOKABLE QString icone(int i) const;
    Q_INVOKABLE QString identificador(int i) const;
    // Pede a abertura do app (uma vez). O resultado chega pelo sinal "aberto".
    Q_INVOKABLE bool abrir(int i);

    // Relê a lista se o KDE avisou que apps foram instalados ou removidos
    void conferirMudancas();
    void recarregar();

Q_SIGNALS:
    void mudou();
    void aberto(bool ok);

private:
    struct App {
        QString id, nome, icone, chave; // chave: texto sem acentos para a busca
        int grupo; // 1..5 (Trabalho, Internet, Multimídia, Jogos, Utilitários); 0 = sem categoria mapeada
    };
    void filtrar();

    QList<App> m_todos;
    QList<int> m_visiveis;
    QString m_busca;
    int m_filtro = 0;
    int m_revisao = 0;
};
