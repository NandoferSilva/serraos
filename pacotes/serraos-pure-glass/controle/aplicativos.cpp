#include "aplicativos.h"
#include "diario.h"

#include <abstracttasksmodel.h>
#include <windowtasksmodel.h>

#include <QCoreApplication>
#include <QMap>

using namespace Qt::StringLiterals;
using T = TaskManager::AbstractTasksModel;

AplicativosAbertos::AplicativosAbertos(QObject *parent)
    : QObject(parent)
{
    m_juntar.setSingleShot(true);
    m_juntar.setInterval(0);
    connect(&m_juntar, &QTimer::timeout, this, &AplicativosAbertos::ler);
}

AplicativosAbertos::~AplicativosAbertos() = default;

void AplicativosAbertos::definirAtivo(bool sim)
{
    if (sim == ativo()) {
        return;
    }
    if (sim) {
        m_modelo = std::make_unique<TaskManager::WindowTasksModel>();
        const auto rever = [this] { m_juntar.start(); };
        connect(m_modelo.get(), &QAbstractItemModel::rowsInserted, this, rever);
        connect(m_modelo.get(), &QAbstractItemModel::rowsRemoved, this, rever);
        connect(m_modelo.get(), &QAbstractItemModel::modelReset, this, rever);
        connect(m_modelo.get(), &QAbstractItemModel::dataChanged, this, rever);
    } else {
        m_juntar.stop();
        m_modelo.reset();
    }
    ler();
}

void AplicativosAbertos::ler()
{
    QMap<QString, QString> nomes; // identificador → nome
    bool cheia = false;
    for (int i = 0; m_modelo && i < m_modelo->rowCount(); ++i) {
        const QModelIndex x = m_modelo->index(i, 0);
        if (x.data(T::IsActive).toBool() && x.data(T::IsFullScreen).toBool()) {
            cheia = true;
        }
        // painéis e outras superfícies do próprio Plasma não são aplicativos
        if (x.data(T::SkipTaskbar).toBool() && x.data(T::AppPid).toLongLong() == QCoreApplication::applicationPid()) {
            continue;
        }
        const QString nome = x.data(T::AppName).toString();
        const QString id = x.data(T::AppId).toString();
        nomes.insert(id.isEmpty() ? nome : id, nome);
    }
    const QString um = nomes.size() == 1 ? nomes.first() : QString();
    if (um == m_aplicativo && nomes.size() == m_quantos && cheia == m_telaCheia) {
        return;
    }
    m_aplicativo = um;
    m_quantos = nomes.size();
    m_telaCheia = cheia;
    qCDebug(CONTROLE).noquote() << "serraos-controle: aplicativos abertos" << m_quantos << (um.isEmpty() ? "· sem nome único" : "· nome único") << (cheia ? "· tela cheia" : "");
    Q_EMIT mudou();
}

#include "moc_aplicativos.cpp"
