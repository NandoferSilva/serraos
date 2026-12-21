// SerraOS — prova 0.6 r6: leitura do papel de parede para escolher branco ou grafite no topo.
// Lê o arquivo de configuração do Plasma (qual imagem, que encaixe) e a própria imagem, só
// quando algo muda (papel de parede, tema claro/escuro, tamanho da tela). Sem captura de tela,
// sem consultas periódicas: arquivos observados pelo QFileSystemWatcher e pela paleta.
#pragma once

#include <QFileSystemWatcher>
#include <QImage>
#include <QObject>
#include <QQmlEngine>
#include <QTimer>
#include <QVariantMap>

class Paisagem : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON

    // muda sempre que a imagem, o tema ou a preferência de cor mudam: quem usa reavalia
    Q_PROPERTY(int revisao READ revisao NOTIFY mudou)
    Q_PROPERTY(QString arquivo READ arquivo NOTIFY mudou)
    Q_PROPERTY(QString motivo READ motivo NOTIFY mudou)
    // auto | branco | grafite (~/.config/serraos-topo-livrerc, [Topo] Cor)
    Q_PROPERTY(QString modo READ modo NOTIFY mudou)
    // acabamento do branco: 1 · Anterior (r5) ou 2 · Nítido (r6, padrão)  ([Topo] Branco)
    Q_PROPERTY(int branco READ branco NOTIFY mudou)

public:
    explicit Paisagem(QObject *parent = nullptr);

    int revisao() const { return m_revisao; }
    QString arquivo() const { return m_arquivo; }
    QString motivo() const { return m_motivo; }
    QString modo() const { return m_modo; }
    int branco() const { return m_branco; }

    // Retângulo em coordenadas da tela (lógicas). Devolve tinta ("branco"/"grafite"),
    // guarda ("normal"/"funda"/"borda"), percentis 5/50/95 da luminância e os contrastes.
    Q_INVOKABLE QVariantMap analisar(qreal x, qreal y, qreal largura, qreal altura,
                                     qreal larguraTela, qreal alturaTela, qreal limite) ;

Q_SIGNALS:
    void mudou();

protected:
    bool eventFilter(QObject *alvo, QEvent *evento) override;

private:
    void agendar();
    void recarregar();
    bool montarFaixa(const QSize &tela);
    QString resolverImagem(QString &erro, int &encaixe, QColor &cor) const;

    QFileSystemWatcher m_vigia;
    QTimer m_espera;
    QString m_arquivo, m_motivo, m_modo = QStringLiteral("auto");
    int m_encaixe = 2;
    QColor m_cor;
    QImage m_faixa;          // topo da tela, já no tamanho e posição em que o Plasma mostra
    QSize m_telaDaFaixa;
    int m_revisao = 0;
    int m_branco = 2;
    bool m_escuro = false;
};
