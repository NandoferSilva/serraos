// SerraOS — Pure Glass: a cor de destaque do sistema, como o Plasma a vê (a escolhida em Cores ou a tirada do papel de
// parede). É o papel "FocusColor" do estilo: o KDE grava ali o destaque puro; a cor de seleção é ele diluído a 70 %.
// Só ouve os avisos que o Plasma já dá na troca de cores e de tema: nada é gravado nem consultado de tempos em tempos.
#pragma once
#include <Plasma/Theme>
#include <QColor>
#include <QLoggingCategory>
#include <QObject>
#include <QQmlEngine>

class Destaque : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
    Q_PROPERTY(QColor cor READ cor NOTIFY corChanged)
public:
    explicit Destaque(QObject *parent = nullptr)
        : QObject(parent)
    {
        connect(&m_tema, &Plasma::Theme::themeChanged, this, &Destaque::ler);
        ler();
    }
    QColor cor() const { return m_cor; }
Q_SIGNALS:
    void corChanged();

private:
    void ler()
    {
        static const QLoggingCategory diario("serraos.painel", QtWarningMsg);
        const QColor c = m_tema.color(Plasma::Theme::FocusColor);
        if (!c.isValid() || c.alpha() < 255 || c == m_cor) return; // no meio de uma troca: vale a última boa
        m_cor = c;
        qCDebug(diario).noquote() << "serraos-painel: destaque" << c.name() << "seleção" << m_tema.color(Plasma::Theme::HighlightColor).name();
        Q_EMIT corChanged();
    }
    Plasma::Theme m_tema;
    QColor m_cor; // inválida até a primeira leitura boa: Cores usa então o par de reserva
};
