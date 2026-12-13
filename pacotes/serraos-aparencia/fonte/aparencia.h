// SerraOS — Central de Aparência: o que a tela mostra e o que cada escolha muda no Plasma.
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>
#include <QObject>
#include <QUrl>
#include <QVariantList>

class Aparencia : public QObject
{
    Q_OBJECT
    // "claro", "escuro" ou "auto"
    Q_PROPERTY(QString tema READ tema NOTIFY temaMudou)
    // o que está na tela agora (no automático, depende da hora)
    Q_PROPERTY(bool escuroAgora READ escuroAgora NOTIFY temaMudou)
    // paisagens do SerraOS: {id, nome, caminho, dia, noite}
    Q_PROPERTY(QVariantList papeis READ papeis CONSTANT)
    // pasta da paisagem (terminada em /) ou arquivo de imagem
    Q_PROPERTY(QString papelAtual READ papelAtual NOTIFY papelMudou)
    // tamanho do texto em pontos (9 a 12)
    Q_PROPERTY(int tamanhoTexto READ tamanhoTexto NOTIFY tamanhoMudou)

public:
    explicit Aparencia(QObject *parent = nullptr);

    QString tema() const;
    bool escuroAgora() const;
    QVariantList papeis() const { return m_papeis; }
    QString papelAtual() const { return m_papelAtual; }
    int tamanhoTexto() const;

    Q_INVOKABLE void definirTema(const QString &tema);
    Q_INVOKABLE bool definirPapel(const QString &caminho);
    Q_INVOKABLE void definirTamanhoTexto(int pontos);
    Q_INVOKABLE QString caminhoLocal(const QUrl &url) const { return url.toLocalFile(); }
    // "ipe" → pasta da paisagem; qualquer outra coisa é tratada como caminho
    QString resolverPapel(const QString &idOuCaminho) const;

Q_SIGNALS:
    void temaMudou();
    void papelMudou();
    void tamanhoMudou();

private:
    void carregarPapeis();
    void lerPapelAtual();
    static QString normalizar(QString caminho);
    void avisarMudanca(const QString &arquivo, const QString &grupo, const QByteArrayList &chaves);

    KSharedConfigPtr m_kdeglobals;
    KConfigWatcher::Ptr m_vigia;
    QVariantList m_papeis;
    QString m_papelAtual;
};
