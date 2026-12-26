// Conferência da classificação dos erros, com o formato real das mensagens do cliente 2.5.12.
// Roda no check() do pacote; não é instalado.
#include "diagnostico.h"
#include <cstdio>

using namespace Qt::Literals::StringLiterals;

int main()
{
    const QString cab = u"ERROR: Microsoft OneDrive API returned an error with the following message:"_s;
    const QString dns = u"Could not resolve hostname on handle 5581"_s;
    struct Caso { const char *nome; QStringList linhas; qsizetype i; Diagnostico::Tipo tipo; };
    const QList<Caso> casos = {
        {"queda de rede, com a causa na linha de antes", {u"Cannot connect to the Microsoft OneDrive Service - Network Connection Issue: "_s + dns, cab, u"  Error Message:       "_s + dns}, 1, Diagnostico::SemRede},
        {"outra falha de conexão da mesma tentativa", {u"Cannot connect to the Microsoft OneDrive Service - Socket Issue: Network is unreachable"_s, cab, u"  Error Message:       Network is unreachable"_s}, 1, Diagnostico::SemRede},
        {"tempo esgotado sem a linha de antes", {cab, u"  Error Message:       Timeout was reached on handle 7F"_s}, 0, Diagnostico::SemRede},
        {"só o cabeçalho genérico", {cab}, 0, Diagnostico::Incerto},
        {"cabeçalho genérico logo depois de uma queda", {u"Cannot connect to the Microsoft OneDrive Service - Network Connection Issue: "_s + dns, cab}, 1, Diagnostico::Incerto},
        {"causa de outra tentativa não vale", {u"Cannot connect to the Microsoft OneDrive Service - Network Connection Issue: "_s + dns, cab, u"  Error Message:       HTTP request returned status code 400 (Bad Request)"_s}, 1, Diagnostico::Incerto},
        {"permissão", {cab, u"  Error Message:       HTTP request returned status code 403 (Forbidden)"_s, u"  Error Reason:        Access denied"_s, u"  Error Code:          accessDenied"_s, u"  API Request ID:      0000-507-401"_s}, 0, Diagnostico::Permissao},
        {"cota", {cab, u"  Error Message:       HTTP request returned status code 507 (Insufficient Storage)"_s, u"  Error Code:          quotaLimitReached"_s}, 0, Diagnostico::SemEspacoNaNuvem},
        {"sessão, código 401", {cab, u"  Error Message:       HTTP request returned status code 401 (Unauthorized)"_s, u"  Error Code:          InvalidAuthenticationToken"_s}, 0, Diagnostico::Sessao},
        {"sessão, pedido de novo login", {u"ERROR: You will need to issue a --reauth and re-authorise this client to obtain a fresh auth token."_s}, 0, Diagnostico::Sessao},
        {"desistiu de reconectar", {u"ERROR: Was unable to reconnect to the Microsoft OneDrive service after 100 attempts!"_s}, 0, Diagnostico::Desistiu},
        {"conta cheia, aviso do cliente", {u"ERROR: OneDrive account currently has zero space available. Please free up some space online or purchase additional capacity."_s}, 0, Diagnostico::SemEspacoNaNuvem},
        {"arquivo não enviado por falta de espaço", {u"Skipping uploading modified file: ./a.bin due to insufficient free space available on Microsoft OneDrive"_s}, 0, Diagnostico::SemEspacoNaNuvem},
        {"disco do PC cheio", {u"ERROR: Zero disk space detected"_s}, 0, Diagnostico::SemEspacoNoPc},
        {"erro desconhecido", {u"ERROR: Something else"_s}, 0, Diagnostico::Incerto},
    };
    int falhas = 0;
    for (const Caso &c : casos) {
        const Diagnostico d = diagnosticar(c.linhas, c.i);
        bool ok = d.tipo == c.tipo && textoDoDiagnostico(d.tipo).isEmpty() == (c.tipo == Diagnostico::SemRede);
        ok = ok && !d.tecnico.contains(u"0000-507-401"_s);
        std::printf("%s  %s\n", ok ? "ok    " : "FALHOU", c.nome);
        falhas += ok ? 0 : 1;
    }
    // "Detalhes" não mostra dados de acesso nem identificadores
    const QString sujo = u"ERROR: https://login.exemplo.com/token?code=M.C5_abc&x=1 fulano@exemplo.com 0F1E2D3C4B5A6978!123 "
                         "3f2504e0-4f89-11d3-9a0c-0305e82c3301 EwBwA8l6BAAUbDba3x2OMJElkF7gJ4zPbR1AAWkLm9Qx /home/fulano/OneDrive/Fotos da serra/a.jpg"_s;
    const QString limpo = diagnosticar({sujo}, 0).tecnico;
    bool sigilo = limpo.contains(u"https://login.exemplo.com/token"_s) && limpo.contains(u"~/OneDrive/Fotos da serra/a.jpg"_s);
    for (const QString &x : {u"M.C5"_s, u"fulano"_s, u"0F1E2D3C"_s, u"3f2504e0"_s, u"EwBwA8"_s}) sigilo = sigilo && !limpo.contains(x);
    std::printf("%s  detalhes sem dados pessoais: %s\n", sigilo ? "ok    " : "FALHOU", qPrintable(limpo));
    falhas += sigilo ? 0 : 1;
    return falhas ? 1 : 0;
}
