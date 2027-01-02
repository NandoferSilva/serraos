#!/bin/sh
# ensaio local do painel do Tempo, com dados inventados. sh tests/piloto-07/local/rodar.sh
set -e; a=$(cd "$(dirname "$0")" && pwd); P="$a"/../../../pacotes/serraos-pure-glass; T=/tmp/tempo-local; rm -rf /tmp/tempo-local; mkdir -p $T/org/serraos/controles $T/org/serraos/painel $T/org/serraos/topo $T/fotos
mod() { { echo "module $1"; for f in "$2"/*.qml; do n=$(basename "$f" .qml); grep -q "pragma Singleton" "$f" && echo "singleton $n 1.0 $n.qml" || echo "$n 1.0 $n.qml"; done; } > "$2/qmldir"; }
cp "$P"/controles/qml/CoresDaBandeja.qml $T/org/serraos/controles/; mod org.serraos.controles $T/org/serraos/controles
cp "$P"/painel/qml/*.qml "$P"/painel/qml/derivar.js $T/org/serraos/painel/; printf 'import QtQuick\nRectangle { property Cores cores; property bool comVidro; property real transparencia; property real raio: 20; radius: raio; color: Qt.rgba(cores.solido.r, cores.solido.g, cores.solido.b, 1 - 0.65 * transparencia); border.width: 1; border.color: cores.moldura }\n' > $T/org/serraos/painel/Material.qml   # a sombra de verdade trava neste desenho por programa
printf 'pragma Singleton\nimport QtQuick\nQtObject { property color cor: "#B1912C" }\n' > $T/org/serraos/painel/Destaque.qml; mod org.serraos.painel $T/org/serraos/painel
printf 'pragma Singleton\nimport QtQuick\nQtObject { property bool desfoque: true; property string nivel: "medium" }\n' > $T/org/serraos/topo/Vidro.qml; mod org.serraos.topo $T/org/serraos/topo
U="$P"/plasmoides/org.serraos.topo.clima/contents/ui; cp "$U"/Tempo.qml "$U"/Ceu.qml "$U"/Serra.qml "$U"/Acao.qml "$P"/plasmoides/org.serraos.topo.clima/contents/ui/lugares.js "$a"/cena.qml $T/
cd $T && timeout 120 xvfb-run -a -s "-screen 0 1400x1000x24" env QT_QPA_PLATFORM=xcb LIBGL_ALWAYS_SOFTWARE=1 python3 -u "$a"/ensaio.py $T
