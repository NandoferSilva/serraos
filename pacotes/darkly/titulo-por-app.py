# SerraOS: barra de título translúcida só nos apps onde a barra de ferramentas também fica
# translúcida (apps de janela clássica do Qt, como Dolphin, Konsole e Notepad Next).
# Nos apps em QML/Kirigami (Haruna, Merkuro, Configurações…) o Darkly não consegue deixar o
# conteúdo translúcido, e o título transparente ficava destoando do resto da janela.
# Lista em darklyrc [Windeco] TranslucentTitleBarApps (pedaços do nome da classe da janela);
# lista vazia = comportamento original (todos).
import sys
p = sys.argv[1]
s = open(p).read()
antes = '''        if (!c->isActive() && style.readEntry("OpaqueInactiveWindows", false))
            opacity = 100;
'''
depois = antes + '''        // SerraOS: só nos apps da lista
        const QStringList apps = KSharedConfig::openConfig(QStringLiteral("darklyrc"))
                                     ->group(QStringLiteral("Windeco"))
                                     .readEntry("TranslucentTitleBarApps", QStringList());
        if (!apps.isEmpty()) {
            const QString classe = c->windowClass();
            bool naLista = false;
            for (const QString &app : apps) {
                if (!app.trimmed().isEmpty() && classe.contains(app.trimmed(), Qt::CaseInsensitive)) {
                    naLista = true;
                    break;
                }
            }
            if (!naLista)
                opacity = 100;
        }
'''
assert s.count(antes) == 1, "trecho do Darkly mudou: revisar o titulo-por-app.py"
open(p, 'w').write(s.replace(antes, depois))
