#!/bin/sh
# ensaio local dos avisos, sem VM: uma cópia da estrutura do aviso e do histórico do Plasma, em PySide6. sh tests/piloto-03/local/rodar.sh
set -e; q=$(cd "$(dirname "$0")/../../.." && pwd); T=/tmp/i3; mkdir -p $T/f; cp -r "$q/tests/piloto-03/local/imita/." $T/m/ 2>/dev/null || { mkdir -p $T/m; cp -r "$q/tests/piloto-03/local/imita/." $T/m/; }
cp "$q"/tests/piloto-03/local/cena.qml $T/; cp "$q"/tests/piloto-03/local/ensaio.py $T/t.py; P="$q/pacotes/serraos-pure-glass"
cp "$P"/painel/qml/* $T/m/org/serraos/painel/; cp "$P"/controle/qml/Acionavel.qml $T/m/org/serraos/controle/
A=$T/m/org/serraos/avisos; cp "$q"/tests/piloto-03/pacote/modulo/qml/* $A/; { echo "module org.serraos.avisos"; for f in $A/*.qml; do n=$(basename $f .qml); [ $n = Registro ] && echo "singleton Registro 1.0 Registro.qml" || echo "$n 1.0 $n.qml"; done; } > $A/qmldir
cd $T; if [ -n "$FOTOS" ]; then xvfb-run -a -s "-screen 0 1600x1200x24" env QT_QPA_PLATFORM=xcb LIBGL_ALWAYS_SOFTWARE=1 python3 t.py; else QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software python3 t.py; fi
