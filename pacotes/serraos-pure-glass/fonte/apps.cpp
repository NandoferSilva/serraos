// SerraOS — lista de aplicativos da Central
#include "apps.h"

#include <KApplicationTrader>
#include <KIO/ApplicationLauncherJob>
#include <KService>
#include <KSycoca>
#include <QCollator>

using namespace Qt::Literals::StringLiterals;

static QString semAcentos(const QString &s)
{
    const QString d = s.normalized(QString::NormalizationForm_D);
    QString r;
    r.reserve(d.size());
    for (const QChar c : d) {
        if (c.category() != QChar::Mark_NonSpacing) {
            r.append(c.toLower());
        }
    }
    return r;
}

// Grupo de cada app pela primeira categoria do .desktop que bate (na ordem abaixo; Jogos
// primeiro, porque a Steam também se declara Network). 0 = sem categoria mapeada.
// Índices iguais à lista de filtros: 1 Trabalho, 2 Internet, 3 Multimídia, 4 Jogos, 5 Utilitários.
static int grupoDe(const QStringList &categorias)
{
    static const QList<QPair<int, QStringList>> mapa = {
        {4, {u"Game"_s}},
        {1, {u"Office"_s, u"Development"_s}},
        {2, {u"Network"_s, u"WebBrowser"_s, u"Email"_s, u"Chat"_s, u"InstantMessaging"_s, u"FileTransfer"_s, u"P2P"_s}},
        {3, {u"AudioVideo"_s, u"Audio"_s, u"Video"_s, u"Graphics"_s, u"Photography"_s}},
        {5, {u"Utility"_s, u"System"_s, u"Settings"_s}},
    };
    for (const auto &[grupo, nomes] : mapa) {
        for (const QString &n : nomes) {
            if (categorias.contains(n)) {
                return grupo;
            }
        }
    }
    return 0;
}

Apps::Apps(QObject *pai)
    : QObject(pai)
{
    connect(KSycoca::self(), &KSycoca::databaseChanged, this, &Apps::recarregar);
    recarregar();
}

QStringList Apps::filtros() const
{
    return {u"Todos"_s, u"Trabalho"_s, u"Internet"_s, u"Multimídia"_s, u"Jogos"_s, u"Utilitários"_s};
}

void Apps::conferirMudancas()
{
    // Se a base de apps do KDE mudou, o KSycoca emite databaseChanged e a lista é relida
    KSycoca::self()->ensureCacheValid();
}

void Apps::recarregar()
{
    const KService::List servicos = KApplicationTrader::query([](const KService::Ptr &s) {
        return !s->noDisplay() && s->showInCurrentDesktop() && s->showOnCurrentPlatform();
    });
    m_todos.clear();
    for (const KService::Ptr &s : servicos) {
        App a;
        a.id = s->storageId();
        a.nome = s->name();
        a.icone = s->icon();
        a.grupo = grupoDe(s->categories());
        const QString exec = s->exec().section(u' ', 0, 0).section(u'/', -1);
        a.chave = semAcentos(QStringList{s->name(), s->genericName(), s->untranslatedName(), s->keywords().join(u' '), exec}.join(u'\n'));
        m_todos.append(a);
    }
    QCollator ordem;
    ordem.setCaseSensitivity(Qt::CaseInsensitive);
    std::sort(m_todos.begin(), m_todos.end(), [&](const App &x, const App &y) {
        return ordem.compare(x.nome, y.nome) < 0;
    });
    filtrar();
}

void Apps::definirBusca(const QString &texto)
{
    if (texto != m_busca) {
        m_busca = texto;
        filtrar();
    }
}

void Apps::definirFiltro(int filtro)
{
    if (filtro != m_filtro && filtro >= 0 && filtro < 6) {
        m_filtro = filtro;
        filtrar();
    }
}

void Apps::filtrar()
{
    const QString termo = semAcentos(m_busca.trimmed());
    QList<int> comeco, resto;
    for (int i = 0; i < m_todos.size(); ++i) {
        const App &a = m_todos.at(i);
        if (m_filtro != 0 && a.grupo != m_filtro) {
            continue;
        }
        if (termo.isEmpty()) {
            resto.append(i);
        } else if (semAcentos(a.nome).startsWith(termo)) {
            comeco.append(i); // nome que começa com o termo vem primeiro
        } else if (a.chave.contains(termo)) {
            resto.append(i);
        }
    }
    m_visiveis = comeco + resto;
    ++m_revisao;
    Q_EMIT mudou();
}

QString Apps::nome(int i) const
{
    return (i >= 0 && i < m_visiveis.size()) ? m_todos.at(m_visiveis.at(i)).nome : QString();
}

QString Apps::icone(int i) const
{
    return (i >= 0 && i < m_visiveis.size()) ? m_todos.at(m_visiveis.at(i)).icone : QString();
}

QString Apps::identificador(int i) const
{
    return (i >= 0 && i < m_visiveis.size()) ? m_todos.at(m_visiveis.at(i)).id : QString();
}

bool Apps::abrir(int i)
{
    if (i < 0 || i >= m_visiveis.size()) {
        return false;
    }
    const KService::Ptr servico = KService::serviceByStorageId(m_todos.at(m_visiveis.at(i)).id);
    if (!servico) {
        return false;
    }
    auto *job = new KIO::ApplicationLauncherJob(servico);
    connect(job, &KJob::result, this, [this, job] {
        Q_EMIT aberto(job->error() == 0);
    });
    job->start();
    return true;
}
