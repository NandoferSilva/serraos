#!/bin/sh
# ensaio local dos indicadores, sem VM: uma cópia do serviço do Plasma e do de som, em PySide6. sh tests/piloto-02/local/rodar.sh
set -e; q=$(cd "$(dirname "$0")/../../.." && pwd); rm -rf /tmp/i; mkdir -p /tmp/i; cp "$q/tests/piloto-02/local/cena.qml" /tmp/i/; cp "$q/tests/piloto-02/local/ensaio.py" /tmp/i/t.py; cp -r "$q/tests/piloto-02/local/imita" /tmp/i/m
mkdir -p /tmp/i/m/org/serraos/painel; cp "$q"/pacotes/serraos-pure-glass/painel/qml/* /tmp/i/m/org/serraos/painel/; printf 'module org.serraos.painel\nCores 1.0 Cores.qml\n' > /tmp/i/m/org/serraos/painel/qmldir
cp "$q"/pacotes/serraos-pure-glass/indicadores/qml/* /tmp/i/m/org/serraos/indicadores/; sed -i 's/PulseAudio.NormalVolume/PulseAudio.normalV/' /tmp/i/m/org/serraos/indicadores/Aparelhos.qml
cd /tmp/i; python3 t.py
