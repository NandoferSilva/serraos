// SerraOS — Painel do OneDrive: o que o registro do cliente diz de um erro. Só leitura e só
// apresentação: o registro, o cliente e as novas tentativas não mudam.
// Base: mensagens do cliente abraunegg 2.5.12 (util.d e onedrive.d).
#pragma once
#include <QString>
#include <QStringList>

struct Diagnostico {
    enum Tipo { Nenhum, SemRede, Incerto, Desistiu, Permissao, SemEspacoNoPc, SemEspacoNaNuvem, Sessao };
    Tipo tipo = Nenhum;
    qsizetype linha = -1;   // onde está no registro
    QString tecnico;        // o que o cliente disse, para "Detalhes" (sem identificadores nem dados de acesso)
};

// Analisa o erro que começa na linha i. O cabeçalho genérico da API não diz a causa: ela está nas
// linhas recuadas seguintes do mesmo erro e, na falta de rede, na linha "Cannot connect…" de antes.
Diagnostico diagnosticar(const QStringList &mensagens, qsizetype i);

// falhas confirmadas em que nada volta sozinho: valem mais que a falta de rede
bool exigeAcao(Diagnostico::Tipo tipo);

// texto em português para o quadro do painel; vazio quando não há o que avisar
QString textoDoDiagnostico(Diagnostico::Tipo tipo);
