// SerraOS — Painel do OneDrive: classificação dos erros do cliente (ver diagnostico.h)
#include "diagnostico.h"

#include <QRegularExpression>

using namespace Qt::Literals::StringLiterals;

namespace
{
const QString Cabecalho = u"ERROR: Microsoft OneDrive API returned an error with the following message:"_s;

// as falhas de rede que o próprio cliente trata como passageiras (onedrive.d, "curl error message")
bool redeCaiu(const QString &m)
{
    return m.contains(u"connect to server on handle"_s) || m.contains(u"resolve host name on handle"_s)
        || m.contains(u"resolve hostname on handle"_s) || m.contains(u"Timeout was reached on handle"_s);
}

// a mensagem de "Cannot connect to the Microsoft OneDrive Service - Network Connection Issue: X"
QString motivoSemConexao(const QString &m)
{
    static const QRegularExpression r(u"^Cannot connect to the Microsoft OneDrive Service - (?:Network Connection|Socket) Issue: (.+)$"_s);
    return r.match(m).captured(1).trimmed();
}

// "Detalhes" vai para a tela: sem conta, senha, código de acesso, identificador ou pasta pessoal
QString limpar(QString t)
{
    static const QRegularExpression endereco(u"(https?://[^\\s?#]+)[?#]\\S+"_s, QRegularExpression::CaseInsensitiveOption);
    static const QRegularExpression email(u"[\\w.+-]+@[\\w-]+(?:\\.[\\w-]+)+"_s);
    static const QRegularExpression guid(u"\\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\\b"_s, QRegularExpression::CaseInsensitiveOption);
    static const QRegularExpression unidade(u"\\b[0-9a-f]{16}(?:![\\w.]+)?(?![\\w])"_s, QRegularExpression::CaseInsensitiveOption);
    static const QRegularExpression codigo(u"[A-Za-z0-9_\\-.~+/=!*$]{40,}"_s);
    static const QRegularExpression casa(u"/home/[^/\\s]+"_s);
    const QString oculto = u"(oculto)"_s;
    t.replace(endereco, u"\\1"_s).replace(email, oculto).replace(guid, oculto).replace(casa, u"~"_s);
    // um código longo mistura letras e números; um caminho ou uma frase colada, não
    static const QRegularExpression misto(u"(?=.*[A-Za-z])(?=.*\\d)"_s);
    for (qsizetype de = 0;;) {
        const auto m = codigo.match(t, de);
        if (!m.hasMatch()) break;
        const bool caminho = m.captured().startsWith(u'/') || m.captured().startsWith(u"~/"_s) || m.captured().startsWith(u"http"_s);
        if (!caminho && misto.match(m.captured()).hasMatch()) {
            t.replace(m.capturedStart(), m.capturedLength(), oculto);
            de = m.capturedStart() + oculto.size();
        } else {
            de = m.capturedEnd();
        }
    }
    return t.replace(unidade, oculto);
}

Diagnostico::Tipo tipoDoTexto(const QString &t)
{
    // códigos HTTP e códigos de erro da API da Microsoft; a ordem é a da gravidade
    static const QRegularExpression sessao(u"--reauth|\\bAADSTS\\d+|\\b401\\b|InvalidAuthenticationToken|unauthenticated|invalid_grant"_s,
                                           QRegularExpression::CaseInsensitiveOption);
    static const QRegularExpression nuvemCheia(u"\\b507\\b|quotaLimitReached|insufficientStorage|storage quota|zero space available|insufficient free space available on Microsoft OneDrive"_s, QRegularExpression::CaseInsensitiveOption);
    static const QRegularExpression permissao(u"\\b403\\b|accessDenied"_s, QRegularExpression::CaseInsensitiveOption);
    if (sessao.match(t).hasMatch()) return Diagnostico::Sessao;
    if (nuvemCheia.match(t).hasMatch()) return Diagnostico::SemEspacoNaNuvem;
    if (t.contains(u"Zero disk space detected"_s) || t.contains(u"Insufficient local disk space"_s)) return Diagnostico::SemEspacoNoPc;
    if (permissao.match(t).hasMatch()) return Diagnostico::Permissao;
    if (t.contains(u"Was unable to reconnect to the Microsoft OneDrive service"_s)) return Diagnostico::Desistiu;
    return Diagnostico::Incerto;
}
}

Diagnostico diagnosticar(const QStringList &mensagens, qsizetype i)
{
    Diagnostico d;
    if (i < 0 || i >= mensagens.size()) {
        return d;
    }
    d.linha = i;
    const QString primeira = mensagens[i].trimmed();
    if (primeira != Cabecalho) {
        d.tipo = tipoDoTexto(primeira);
        d.tecnico = limpar(primeira);
        return d;
    }
    // as linhas do mesmo erro vêm recuadas: "  Error Message:", "  Error Reason:", "  Error Code:"…
    QString mensagem;
    QStringList partes;
    for (qsizetype j = i + 1; j < mensagens.size() && mensagens[j].startsWith(u"  "_s); ++j) {
        const QString l = mensagens[j].trimmed();
        const QString valor = l.section(u':', 1).trimmed();
        if (l.startsWith(u"Error Message:"_s)) mensagem = valor;
        // horário, identificador do pedido e função interna ficam só no registro
        if (!valor.isEmpty() && (l.startsWith(u"Error Message:"_s) || l.startsWith(u"Error Reason:"_s) || l.startsWith(u"Error Code:"_s)))
            partes << valor;
    }
    d.tecnico = partes.isEmpty() ? primeira : partes.join(u" · "_s);
    // o teste de conexão do cliente escreve a causa logo antes, com o mesmo texto do erro
    qsizetype antes = i - 1;
    while (antes >= 0 && mensagens[antes].trimmed().isEmpty()) --antes;   // o cliente separa os blocos com linha vazia
    const QString motivo = antes >= 0 ? motivoSemConexao(mensagens[antes].trimmed()) : QString();
    const bool mesmaTentativa = !motivo.isEmpty() && !mensagem.isEmpty() && motivo.startsWith(mensagem);
    // só a mensagem de rede: com motivo ou código da API, houve resposta e não é queda de conexão
    if (!mensagem.isEmpty() && partes.size() == 1 && (mesmaTentativa || redeCaiu(mensagem))) {
        d.tipo = Diagnostico::SemRede;
    } else {
        d.tipo = tipoDoTexto(d.tecnico);
    }
    d.tecnico = limpar(d.tecnico);
    return d;
}

bool exigeAcao(Diagnostico::Tipo tipo)
{
    return tipo == Diagnostico::Sessao || tipo == Diagnostico::SemEspacoNaNuvem || tipo == Diagnostico::SemEspacoNoPc || tipo == Diagnostico::Desistiu;
}

QString textoDoDiagnostico(Diagnostico::Tipo tipo)
{
    switch (tipo) {
    case Diagnostico::Sessao:
        return u"O OneDrive não aceitou o login salvo. Em “Mais opções”, desconecte a conta e entre novamente."_s;
    case Diagnostico::SemEspacoNaNuvem:
        return u"Não há espaço livre no OneDrive. Libere espaço para continuar a sincronização."_s;
    case Diagnostico::SemEspacoNoPc:
        return u"O disco deste PC está cheio. Libere espaço para continuar a sincronização."_s;
    case Diagnostico::Permissao:
        return u"O OneDrive recusou o acesso a um item. Os outros arquivos podem continuar sincronizando."_s;
    case Diagnostico::Desistiu:
        return u"O OneDrive não conseguiu se reconectar depois de várias tentativas. Pause e retome para tentar de novo."_s;
    case Diagnostico::Incerto:
        return u"O OneDrive informou um problema na sincronização."_s;
    case Diagnostico::SemRede:
    case Diagnostico::Nenhum:
        break;
    }
    return QString();
}
