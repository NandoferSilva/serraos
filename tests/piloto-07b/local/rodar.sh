#!/bin/sh
# ensaio local da previsão da bandeja, com dados inventados e as peças do Plasma imitadas. sh tests/piloto-07b/local/rodar.sh
set -e; a=$(cd "$(dirname "$0")" && pwd); P="$a"/../../../pacotes/serraos-pure-glass; T=/tmp/previsao-local; rm -rf /tmp/previsao-local; M=$T/m
mkdir -p $M/org/serraos/controles $M/org/serraos/painel $M/org/serraos/topo $M/org/serraos/bandeja $M/org/kde/kirigami $M/org/kde/plasma/components $M/plasma/applet/org/kde/plasma/weather $T/fotos $T/p
mod() { { echo "module $1"; for f in "$2"/*.qml; do n=$(basename "$f" .qml); grep -q "pragma Singleton" "$f" && echo "singleton $n 1.0 $n.qml" || echo "$n 1.0 $n.qml"; done; } > "$2/qmldir"; }
cp "$P"/controles/qml/CoresDaBandeja.qml "$P"/controles/qml/Anel.qml $M/org/serraos/controles/; printf 'import QtQuick\nQtObject { property Item item; property bool teclado: false }\n' > $M/org/serraos/controles/Entrada.qml; mod org.serraos.controles $M/org/serraos/controles
cp "$P"/painel/qml/*.qml "$P"/painel/qml/derivar.js $M/org/serraos/painel/; rm $M/org/serraos/painel/Material.qml; printf 'pragma Singleton\nimport QtQuick\nQtObject { property color cor: "#B1912C" }\n' > $M/org/serraos/painel/Destaque.qml; mod org.serraos.painel $M/org/serraos/painel
printf 'pragma Singleton\nimport QtQuick\nQtObject { property bool desfoque: true; property string nivel: "medium" }\n' > $M/org/serraos/topo/Vidro.qml; printf 'pragma Singleton\nimport QtQuick\nQtObject { property real tamanhoTexto: 10 }\n' > $M/org/serraos/topo/Paisagem.qml; mod org.serraos.topo $M/org/serraos/topo
printf 'pragma Singleton\nimport QtQuick\nQtObject { function ler(o) { return o.lista } }\n' > $M/org/serraos/bandeja/Semana.qml; mod org.serraos.bandeja $M/org/serraos/bandeja
printf 'pragma Singleton\nimport QtQuick\nQtObject { property color backgroundColor: "black" }\n' > $M/org/kde/kirigami/Theme.qml; printf 'pragma Singleton\nimport QtQuick\nQtObject { enum Brilho { Light, Dark } function brightnessForColor(c) { return c.hslLightness < 0.5 ? 1 : 0 } }\n' > $M/org/kde/kirigami/ColorUtils.qml; mod org.kde.kirigami $M/org/kde/kirigami
printf 'import QtQuick.Controls.Basic\nToolTip { }\n' > $M/org/kde/plasma/components/ToolTip.qml; printf 'import QtQuick.Controls.Basic\nScrollBar { }\n' > $M/org/kde/plasma/components/ScrollBar.qml; mod org.kde.plasma.components $M/org/kde/plasma/components
cat > $M/plasma/applet/org/kde/plasma/weather/Util.qml <<'Q'
pragma Singleton
import QtQuick
QtObject {
    property string unknownWeatherIcon: "weather-none-available"
    function n(v, c) { return v.toFixed(c).replace(".", ",") }
    function temperatureToDisplayString(u, v, de, r, g) { return (r ? Math.round(v) : n(Math.trunc(v * 10) / 10, 1)) + " °C" }
    function valueToDisplayString(u, v, de, c) { return n(u === 1 ? v / 3.6 : v, c) + [" hPa", " m/s", " km"][u] }
    function percentToDisplayString(v) { return Math.trunc(v) + " %" }
}
Q
mod plasma.applet.org.kde.plasma.weather $M/plasma/applet/org/kde/plasma/weather
cp -r "$P"/plasmoides/org.serraos.bandeja "$P"/plasmoides/org.serraos.topo.clima $T/p/; cp "$a"/cena.qml $T/p/org.serraos.bandeja/contents/ui/
cd $T && timeout 200 xvfb-run -a -s "-screen 0 1400x1100x24" env QT_QPA_PLATFORM=xcb LIBGL_ALWAYS_SOFTWARE=1 LC_ALL=C.UTF-8 python3 -u "$a"/ensaio.py $T
