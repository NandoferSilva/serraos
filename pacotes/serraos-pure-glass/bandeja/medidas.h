// SerraOS — bandeja do topo (0.7.6): os Layouts do Qt só recalculam a altura quando a janela desenha. Num painel ainda escondido isso
// dava uma primeira medida errada e um salto na abertura. assentar() pede essa conta antes, com a função pública do Qt
// (QQuickItem::ensurePolished), de fora para dentro (as larguras) e
// de volta (as alturas). Não desenha nem muda nada.
#pragma once
#include <QObject>
#include <QQmlEngine>
#include <QQuickItem>

class Medidas : public QObject
{
    Q_OBJECT
    QML_ELEMENT
    QML_SINGLETON
public:
    using QObject::QObject;
    Q_INVOKABLE void assentar(QQuickItem *item)
    {
        if (!item) return;
        item->ensurePolished();
        const auto filhos = item->childItems();
        for (QQuickItem *f : filhos) assentar(f);
        item->ensurePolished();
    }
};
