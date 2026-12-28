// SerraOS — bandeja do topo (0.7.6): leva a transparência da Central de Aparência às janelas que o Plasma desenha (KRunner,
// área de transferência, avisos, volume na tela, Tempo). Cada processo do Plasma já escuta o nome do estilo no plasmarc e
// recarrega as imagens quando ele muda: é o caminho da troca claro/escuro. Aqui só o nome acompanha o nível escolhido:
//   serraos-dock-escuro (Médio), serraos-dock-escuro-off, -low e -high; o mesmo para o claro.
// Não há outra preferência: o nome sai sempre do nível e do tema. Nada é consultado de tempos em tempos.
#pragma once
#include <KConfig>
#include <KConfigGroup>
#include <KConfigWatcher>
#include <KSharedConfig>
#include <QDebug>
#include <QObject>
#include <QQmlEngine>
#include <QRegularExpression>
#include <QStandardPaths>

class Estilo : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    Q_PROPERTY(QString nivel READ nivel WRITE setNivel NOTIFY nivelChanged)
public:
    explicit Estilo(QObject *parent = nullptr)
        : QObject(parent)
        , m_vigia(KConfigWatcher::create(KSharedConfig::openConfig(QStringLiteral("plasmarc"))))
    {
        // a troca de tema (também a automática) grava o nome-base: o nível é posto de volta em seguida
        connect(m_vigia.get(), &KConfigWatcher::configChanged, this, [this](const KConfigGroup &g, const QByteArrayList &chaves) {
            if (g.name() == QLatin1String("Theme") && chaves.contains(QByteArrayLiteral("name"))) acertar();
        });
    }
    QString nivel() const { return m_nivel; }
    void setNivel(const QString &n)
    {
        if (n == m_nivel) return;
        m_nivel = n;
        Q_EMIT nivelChanged();
        acertar();
    }
Q_SIGNALS:
    void nivelChanged();

private:
    void acertar()
    {
        if (m_nivel.isEmpty()) return;
        const QString conf = QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation);
        const QString tema = QStringLiteral("Theme");
        // um estilo escolhido pelo usuário vale mais que o do tema: não se mexe nele
        if (KConfig(conf + QStringLiteral("/plasmarc"), KConfig::SimpleConfig).group(tema).hasKey("name")) return;
        KConfig padrao(conf + QStringLiteral("/kdedefaults/plasmarc"), KConfig::SimpleConfig); // onde o KDE guarda o estilo do tema global
        const QString atual = padrao.group(tema).readEntry("name", QString());
        static const QRegularExpression nosso(QStringLiteral("^(serraos-dock-(?:claro|escuro))(?:-(?:off|low|high))?$"));
        const auto m = nosso.match(atual);
        if (!m.hasMatch()) return;
        const QString quer = m.captured(1) + (m_nivel == QLatin1String("medium") ? QString() : QLatin1Char('-') + m_nivel);
        if (quer == atual) return;
        if (QStandardPaths::locate(QStandardPaths::GenericDataLocation, QStringLiteral("plasma/desktoptheme/%1/metadata.json").arg(quer)).isEmpty()) {
            qWarning().noquote() << "serraos-bandeja: sem o estilo" << quer << "- fica" << atual;
            return;
        }
        KConfigGroup g = padrao.group(tema);
        g.writeEntry("name", quer);
        padrao.sync();
        // o aviso aos processos sai como na troca de tema do KDE (KLookAndFeelManager::writeNewDefaults)
        KConfig aviso(QStringLiteral("plasmarc"));
        KConfigGroup ga = aviso.group(tema);
        ga.revertToDefault("name", KConfig::Notify);
        aviso.sync();
        qWarning().noquote() << "serraos-bandeja: estilo" << atual << "->" << quer;
    }
    KConfigWatcher::Ptr m_vigia;
    QString m_nivel;
};
