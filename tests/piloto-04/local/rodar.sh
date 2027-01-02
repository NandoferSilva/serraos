#!/bin/sh
# ensaio local dos trajes do Piloto 04. sh tests/piloto-04/local/rodar.sh
set -e; q=$(cd "$(dirname "$0")/.." && pwd); T=/tmp/ctl; rm -rf /tmp/ctl; mkdir -p $T/org/serraos/controles $T/org/serraos/painel $T/org/serraos/controle $T/org/serraos/topo $T/org/kde/kirigami; P="$q"/../../pacotes/serraos-pure-glass
mod() { { echo "module $1"; for f in "$2"/*.qml; do n=$(basename "$f" .qml); grep -q "pragma Singleton" "$f" && echo "singleton $n 1.0 $n.qml" || echo "$n 1.0 $n.qml"; done; } > "$2/qmldir"; }
cp "$P"/controles/qml/*.qml $T/org/serraos/controles/; printf 'pragma Singleton\nimport QtQuick\nQtObject { property bool doPlasma: false; property bool linhaDoPlasma: false; property bool dicasDoPlasma: false; property bool listasDoPlasma: false; property bool aparelhosDoPlasma: false }\n' > $T/org/serraos/controles/Preferencia.qml; printf 'import QtQuick\nQtObject { property Item item; property bool mostrarNoTab; property bool teclado: false }\n' > $T/org/serraos/controles/Entrada.qml; mod org.serraos.controles $T/org/serraos/controles
cp "$P"/painel/qml/Cores.qml "$P"/painel/qml/derivar.js $T/org/serraos/painel/; printf 'pragma Singleton\nimport QtQuick\nQtObject { property color cor: "#B1912C" }\n' > $T/org/serraos/painel/Destaque.qml; mod org.serraos.painel $T/org/serraos/painel
cp "$P"/controle/qml/Cartao.qml $T/org/serraos/controle/; mod org.serraos.controle $T/org/serraos/controle
printf 'pragma Singleton\nimport QtQuick\nQtObject { property bool desfoque: true; property string nivel: "NIVEL" }\n' > $T/org/serraos/topo/Vidro.qml; mod org.serraos.topo $T/org/serraos/topo
printf 'pragma Singleton\nimport QtQuick\nQtObject { enum B { Dark, Light }\n function brightnessForColor(c) { return c.hslLightness < 0.5 ? 0 : 1 } }\n' > $T/org/kde/kirigami/ColorUtils.qml; mod org.kde.kirigami $T/org/kde/kirigami
sed -i "s/NIVEL/${NIVEL:-medium}/" $T/org/serraos/topo/Vidro.qml
cp "$q"/local/cena.qml "$q"/local/linha.qml "$q"/local/ensaio.py "$q"/local/linha.py $T/
cd $T; xvfb-run -a -s "-screen 0 800x800x24" env QT_QPA_PLATFORM=xcb LIBGL_ALWAYS_SOFTWARE=1 QT_QUICK_CONTROLS_STYLE=Basic python3 ensaio.py $T
xvfb-run -a -s "-screen 0 800x800x24" env QT_QPA_PLATFORM=xcb LIBGL_ALWAYS_SOFTWARE=1 QT_QUICK_CONTROLS_STYLE=Basic python3 linha.py $T
