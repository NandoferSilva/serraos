// SerraOS — Painel do OneDrive: uma conta do OneDrive (hoje só a pessoal)
#pragma once
#include "diagnostico.h"

#include <QDateTime>
#include <QObject>
#include <QPointer>

class QProcess;

class Conta : public QObject
{
    Q_OBJECT
    Q_PROPERTY(QString id MEMBER m_id CONSTANT)
    Q_PROPERTY(QString nome MEMBER m_nome CONSTANT)
    Q_PROPERTY(QString pasta MEMBER m_pasta CONSTANT)
    Q_PROPERTY(QString icone MEMBER m_icone CONSTANT)
    // semlogin | entrando | iniciando | sincronizando | emdia | semconexao | pausado | parado | erro | desconhecido
    // pausado: só quando a pausa foi pedida aqui e confirmada. parado: o serviço não está em
    // execução e não há registro de pausa nem de falha.
    Q_PROPERTY(QString estado READ estado NOTIFY mudou)
    Q_PROPERTY(QString detalhe READ detalhe NOTIFY mudou)
    Q_PROPERTY(QString tamanho READ tamanho NOTIFY mudou)
    Q_PROPERTY(QString aviso READ aviso NOTIFY mudou)
    Q_PROPERTY(QString avisoTecnico READ avisoTecnico NOTIFY mudou)   // o que o cliente disse, para "Detalhes"
    Q_PROPERTY(bool rodando READ rodando NOTIFY mudou)   // há um serviço para pausar

public:
    Conta(const QString &id, const QString &nome, const QString &pasta, const QString &icone, QObject *parent = nullptr);

    QString estado() const { return m_estado; }
    QString detalhe() const { return m_detalhe; }
    QString tamanho() const { return m_tamanho; }
    QString aviso() const { return m_aviso; }
    QString avisoTecnico() const { return m_avisoTecnico; }
    bool rodando() const { return m_rodando; }
    QString caminho() const;

    void atualizar();          // estado (rápido)
    void atualizarTamanho();   // tamanho da pasta (lento, de vez em quando)

    Q_INVOKABLE void abrirPasta();
    Q_INVOKABLE void pausar();
    Q_INVOKABLE void retomar();
    Q_INVOKABLE void entrar();
    Q_INVOKABLE void cancelarEntrada();
    Q_INVOKABLE void sair();

Q_SIGNALS:
    void mudou();
    void avisar(const QString &titulo, const QString &texto);

private:
    bool logado() const;
    bool loginMaisNovoQue(const QDateTime &t) const;
    QString servico() const;
    enum class Situacao { Ativo, Iniciando, Pausado, Parado, Falhou, Desconhecida };
    void lerDiario(Situacao sit, bool tentando);
    bool pausaConfirmada() const;
    void guardarPausa(bool pausada);
    void definir(const QString &estado, const QString &detalhe);

    QString m_id, m_nome, m_pasta, m_icone;
    QString m_estado = QStringLiteral("semlogin");
    Diagnostico m_vigente;      // falha que exige ação, enquanto nada confirma que foi resolvida
    QDateTime m_inicioEntrada;
    QString m_detalhe, m_tamanho, m_aviso, m_avisoTecnico;
    QPointer<QProcess> m_entrada;
    QPointer<QProcess> m_consulta;
    bool m_avisouErro = false;
    bool m_primeira = true;     // primeira leitura do registro
    bool m_rodando = false;
    bool m_pausando = false;
};
