// SerraOS — Pure Glass 0.6 · r7: leitura do papel de parede para escolher a cor de cada grupo do topo.
//
// Uma regra só para qualquer foto estática (sem tabela por nome, caminho ou região de papel):
//  - os pixels vêm do mesmo caminho que o Plasma usa para mostrar a imagem (QImageReader com
//    orientação automática, o mesmo tamanho de leitura e o mesmo recorte/encaixe do
//    TransientImage do Plasma 6.8), só na faixa de cima da tela;
//  - cada grupo manda as suas "células" (cada algarismo da hora, o símbolo do tempo...) com o
//    alvo de cada uma (4,5:1 texto, 3:1 símbolo);
//  - candidatos, nesta ordem: branco 2 · Nítido ou grafite #1C1D20 (acabamento aprovado);
//    grafite mais escuro, passo a passo até o preto puro; e, se nenhum tom único passa,
//    borda externa fina da cor oposta, com a menor opacidade que atinge o alvo.
//  - percentil 5 de cada célula para aprovar; o pior pixel de cada célula vai no registro.
// Processamento por evento, com a faixa guardada: só relê a imagem quando muda o que o Plasma
// mostra (imagem, encaixe, cor de fundo, variante clara/escura, tamanho da tela). Sem captura
// de tela, sem laço.
#pragma once

#include <KConfigWatcher>
#include <KSharedConfig>

#include <QColor>
#include <QFileSystemWatcher>
#include <QHash>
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

    // muda sempre que a imagem mostrada, o tema ou a preferência de cor mudam: quem usa reavalia
    Q_PROPERTY(int revisao READ revisao NOTIFY mudou)
    Q_PROPERTY(QString arquivo READ arquivo NOTIFY mudou)
    Q_PROPERTY(QString motivo READ motivo NOTIFY mudou)
    // auto | branco | grafite (~/.config/serraos-topo-livrerc, [Topo] Cor)
    Q_PROPERTY(QString modo READ modo NOTIFY mudou)
    // acabamento do branco: 1 · Anterior (r5) ou 2 · Nítido (r6, padrão e aprovado)
    Q_PROPERTY(int branco READ branco NOTIFY mudou)
    // tamanho do texto do sistema em pontos (kdeglobals [General] font), lido pelo aviso do KConfig
    Q_PROPERTY(qreal tamanhoTexto READ tamanhoTexto NOTIFY textoMudou)
    // simulação para testes ([Teste] Hora / Temperatura em serraos-topo-livrerc); vazio = real
    Q_PROPERTY(QString horaTeste READ horaTeste NOTIFY testeMudou)
    Q_PROPERTY(QString temperaturaTeste READ temperaturaTeste NOTIFY testeMudou)
    // r8 · diagnóstico de custo ([Diagnostico] em serraos-topo-livrerc; lidos ao iniciar e por aviso)
    Q_PROPERTY(bool semEfeitos READ semEfeitos NOTIFY testeMudou)   // sem sombras, bordas e camadas
    Q_PROPERTY(bool semClima READ semClima NOTIFY testeMudou)       // sem a fonte de clima

public:
    explicit Paisagem(QObject *parent = nullptr);

    int revisao() const { return m_revisao; }
    QString arquivo() const { return m_arquivo; }
    QString motivo() const { return m_motivo; }
    QString modo() const { return m_modo; }
    int branco() const { return m_branco; }
    qreal tamanhoTexto() const { return m_tamanhoTexto; }
    QString horaTeste() const { return m_horaTeste; }
    QString temperaturaTeste() const { return m_temperaturaTeste; }
    bool semEfeitos() const { return m_semEfeitos; }
    bool semClima() const { return m_semClima; }

    // celulas: lista de { x, y, w, h, limite, nome } em coordenadas lógicas da tela.
    // Devolve { disponivel, motivo, tinta, cor, acabamento (normal|escurecido|borda),
    //           corBorda, opacidadeBorda, aprovado, celulas: [{ nome, p5, pior, limite }] }.
    Q_INVOKABLE QVariantMap avaliar(const QString &grupo, const QVariantList &celulas,
                                    qreal larguraTela, qreal alturaTela, qreal escalaTela);

Q_SIGNALS:
    void mudou();
    void textoMudou();
    void testeMudou();

protected:
    bool eventFilter(QObject *alvo, QEvent *evento) override;

private:
    struct Origem {
        QString arquivo;
        int encaixe = 2;
        QColor cor;
        bool escuro = false;
        bool operator==(const Origem &o) const
        {
            return arquivo == o.arquivo && encaixe == o.encaixe && cor == o.cor && escuro == o.escuro;
        }
    };

    void agendar();
    void recarregar();
    void lerTexto();
    void lerPreferencias();
    bool montarFaixa(const QSize &tela);
    QString resolverImagem(QString &erro, int &encaixe, QColor &cor) const;

    QFileSystemWatcher m_vigia;
    QTimer m_espera;
    KSharedConfigPtr m_globais, m_pref;
    KConfigWatcher::Ptr m_vigiaGlobais, m_vigiaPref;
    Origem m_origem;
    QString m_arquivo, m_motivo, m_modo = QStringLiteral("auto");
    QImage m_faixa;          // topo da tela, já como o Plasma mostra (pixels físicos)
    QSize m_telaDaFaixa;
    QString m_motivoFaixa;
    QHash<QString, QString> m_ultimoRegistro;
    int m_revisao = 0;
    int m_branco = 2;
    qreal m_tamanhoTexto = 10;
    QString m_horaTeste, m_temperaturaTeste;
    bool m_escuro = false;
    bool m_semEfeitos = false, m_semClima = false, m_semLeitura = false, m_devolver = false, m_semLeituraBorda = true;
};
