#!/bin/sh
# ensaio local da Maré, sem VM: a estrutura da tarefa da Dock imitada em PySide6. sh tests/dock-progresso/local/rodar.sh
set -e; q=$(cd "$(dirname "$0")/.." && pwd); T=/tmp/mare; rm -rf $T; mkdir -p $T/m/org/serraos/mare; cp -r "$q"/local/imita/org $T/m/; cp "$q"/local/imita/*.qml "$q"/local/cena.qml "$q"/local/ensaio.py $T/
A=$T/m/org/serraos/mare; cp "$q"/../../pacotes/serraos-pure-glass/mare/qml/*.qml $A/; { echo "module org.serraos.mare"; for f in $A/*.qml; do n=$(basename $f .qml); echo "$n 1.0 $n.qml"; done; } > $A/qmldir
pyside6-qsb --glsl "100 es,120,150" --hlsl 50 --msl 12 -o $T/mare.frag.qsb "$q"/../../pacotes/serraos-pure-glass/mare/mare.frag
printf '<RCC><qresource prefix="/org/serraos/mare"><file>mare.frag.qsb</file></qresource></RCC>' > $T/r.qrc; (cd $T && pyside6-rcc -o recursos.py r.qrc)
cd $T; QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software python3 ensaio.py $T; xvfb-run -a -s "-screen 0 800x600x24" env QT_QPA_PLATFORM=xcb LIBGL_ALWAYS_SOFTWARE=1 python3 ensaio.py $T
