// SerraOS — bandeja do topo (0.7.19): a previsão do tempo, opção A · Tudo junto (Piloto 07B, escolhida por Fernando em 02/01/2027): agora, a semana e as
// medições numa vista só. Tudo o que aparece já está no miniaplicativo do Plasma, com as unidades dele: aqui não há consulta, temporizador nem
// preferência. O que a fonte não trouxe fica de fora ou vira um traço, nunca zero. A serra e os símbolos são os do Tempo do canto esquerdo.
import QtQuick
import QtQuick.Shapes
import QtQuick.Templates as T
import org.kde.kirigami as Kirigami
import org.kde.plasma.components as PC3
import plasma.applet.org.kde.plasma.weather
import org.serraos.bandeja
import org.serraos.controles as Controles
import org.serraos.topo
import "../../../org.serraos.topo.clima/contents/ui" as Tempo
import "../../../org.serraos.topo.clima/contents/ui/lugares.js" as Lugares

FocusScope {
    id: raiz
    focus: true
    property Item app: null
    property var dados: null
    readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
    readonly property real em: 14 * escala
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property Controles.CoresDaBandeja cores: Controles.CoresDaBandeja { escuro: raiz.escuro }
    // letras finas sobre o vidro: quanto mais transparente, mais as legendas e o azul da chuva se aproximam do texto. Sem transparência, são os da prévia
    function misturar(a, b, k) { return Qt.rgba(a.r + (b.r - a.r) * k, a.g + (b.g - a.g) * k, a.b + (b.b - a.b) * k, 1) }
    readonly property color apoio: misturar(cores.apoioLido, cores.texto, cores.lidas.veu > 0 ? 0.4 : 0)
    readonly property color chuva: misturar(Qt.color(escuro ? "#9DDAFF" : "#14638C"), cores.texto, (escuro ? { high: 0.62, medium: 0.5, low: 0.25 } : { high: 0.28, medium: 0.15, low: 0.05 })[Vidro.nivel] ?? 0)
    readonly property Controles.Entrada entrada: Controles.Entrada { item: raiz }
    readonly property bool aberto: app !== null && app.expanded
    readonly property real lado: 8           // mais os 8 px da janela: 16 até a borda
    readonly property real dentro: width - 2 * lado
    // por soma, e não por um Layout: a medida precisa estar certa antes de a janela aparecer
    readonly property real altura: Math.ceil(conteudo.height)
    implicitWidth: 432
    implicitHeight: altura

    // ---------------------------------------------------------------- o que o miniaplicativo tem
    readonly property int situacao: dados ? dados.status : 1     // 0 normal, 1 buscando, 2 sem cidade, 3 sem resposta
    readonly property string onde: app ? String(app.weatherPlaceInfo || "") : ""
    readonly property var agoraNoPlasma: dados ? dados.forecast : null
    property var lido: null                  // o que está à vista: {onde, obs, meta, nome, dias, avisos}
    property bool atrasado: false            // a última tentativa falhou, e o que se vê é a leitura anterior
    function ha(v) { return v !== undefined && v !== null && !(typeof v === "number" && isNaN(v)) }
    // a cidade e a leitura mudam em instantes diferentes: uma leitura só vale para o lugar de onde veio
    function daqui(f) {
        const p = onde.split("||"), e = f.station
        return p.length !== 3 || !e || !ha(e.latitude) || !ha(e.longitude) || (Math.abs(p[1] - e.latitude) < 0.01 && Math.abs(p[2] - e.longitude) < 0.01)
    }
    function outroLugar() { if (lido && lido.onde !== onde) lido = null; ler() }
    function ler() {
        const f0 = dados ? dados.forecast : null, f = f0 && daqui(f0) ? f0 : null, dias = f && f.futureDays ? Semana.ler(f.futureDays) : []
        if (f && ((f.lastObservation && ha(f.lastObservation.temperature)) || dias.length)) {
            lido = { onde: onde, obs: f.lastObservation ?? null, meta: f.metaData ?? null, nome: f.station && f.station.place ? String(f.station.place) : "", dias: dias, avisos: f.warnings ?? null }
            atrasado = false
            return
        }
        // o Plasma esvazia a previsão quando uma atualização falha. A leitura anterior continua valendo por 2 horas, como no Tempo da esquerda
        const q = lido && lido.onde === onde && lido.obs && lido.obs.observationTimestamp ? lido.obs.observationTimestamp : null
        if (q && Date.now() - q.getTime() < 2 * 3600 * 1000) { if (situacao !== 1) atrasado = true }
        else { lido = null; atrasado = false }
    }
    onAgoraNoPlasmaChanged: ler()
    onSituacaoChanged: ler()
    onOndeChanged: Qt.callLater(outroLugar)
    onAbertoChanged: if (aberto) { ler(); rolo.contentY = 0 }       // a data pode ter virado desde a última leitura
    Component.onCompleted: ler()

    readonly property var obs: lido ? lido.obs : null
    readonly property var meta: lido ? lido.meta : null
    readonly property var dias: lido ? lido.dias : []
    readonly property bool tem: lido !== null
    readonly property bool semCidade: situacao === 2
    readonly property string cidade: onde.indexOf("||") > 0 ? Lugares.curto(onde) : lido ? lido.nome : ""

    // ---------------------------------------------------------------- medidas, na formatação do Plasma: [número, unidade]
    function partir(t) { const i = t.lastIndexOf(" "); return i < 0 ? [t, ""] : [t.slice(0, i), t.slice(i + 1)] }
    function graus(v) { return meta && ha(meta.temperatureUnit) && ha(v) && !isNaN(v) ? partir(Util.temperatureToDisplayString(app.displayTemperatureUnit, v, meta.temperatureUnit, true, false)) : null }
    function valor(qual, v, unidade, casas) { return meta && ha(unidade) && ha(v) && !isNaN(v) ? partir(Util.valueToDisplayString(qual, v, unidade, casas)) : null }
    function curto(v) { const g = graus(v); return g ? g[0] + (g[1].charAt(0) === "°" ? "°" : "") : "—" }
    function inteiro(v) { const g = graus(v); return g ? g[0] + " " + g[1] : "" }
    function maiuscula(t) { t = String(t || ""); return t.charAt(0).toUpperCase() + t.slice(1) }

    readonly property var temperatura: obs ? graus(obs.temperature) : null
    readonly property string sensacao: !obs ? "" : inteiro(ha(obs.windchill) ? obs.windchill : ha(obs.heatIndex) ? obs.heatIndex : obs.humidex)
    readonly property var vento: obs && meta ? valor(app.displaySpeedUnit, obs.windSpeed, meta.windSpeedUnit, 1) : null
    readonly property var rosa: ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
    readonly property var nomesDaRosa: ["norte", "norte-nordeste", "nordeste", "leste-nordeste", "leste", "leste-sudeste", "sudeste", "sul-sudeste", "sul", "sul-sudoeste", "sudoeste", "oeste-sudoeste", "oeste", "oeste-noroeste", "noroeste", "norte-noroeste"]
    readonly property int rumo: obs && ha(obs.windDirection) ? rosa.indexOf(String(obs.windDirection)) : -1
    readonly property string icone: {
        const i = obs && obs.conditionIcon ? String(obs.conditionIcon) : ""
        return i !== "" && i !== Util.unknownWeatherIcon ? i : dias.length && dias[0].icone ? dias[0].icone : ""
    }
    readonly property var medicoes: {
        if (!obs || !meta) return []
        const por = (icone, nome, v) => v && v[0] !== "" ? [{ icone: icone, nome: nome, numero: v[0], unidade: v[1] }] : []
        const u = meta.visibilityUnit, vis = obs.visibility
        return [].concat(
            por("pressao", "Pressão", valor(app.displayPressureUnit, obs.pressure, meta.pressureUnit, 2)),
            por("umidade", "Umidade", ha(obs.humidity) && ha(meta.humidityUnit) ? partir(Util.percentToDisplayString(obs.humidity)) : null),
            por("vento", "Rajada", valor(app.displaySpeedUnit, obs.windGust, meta.windSpeedUnit, 1)),
            por("umidade", "Ponto de orvalho", ha(obs.dewpoint) && ha(meta.temperatureUnit) ? partir(Util.temperatureToDisplayString(app.displayTemperatureUnit, obs.dewpoint, meta.temperatureUnit, false, false)) : null),
            por("pressao", "Tendência da pressão", ha(obs.pressureTendency) ? [maiuscula(obs.pressureTendency), ""] : null),
            por("olho", "Visibilidade", typeof vis === "string" ? [vis, ""] : valor(app.displayVisibilityUnit, vis, u, 1)))
    }
    // uma escala só para a semana: da menor mínima à maior máxima dos dias que têm as duas
    function completo(d) { return ha(d.minima) && ha(d.maxima) && d.maxima >= d.minima }
    readonly property var completos: dias.filter(completo)
    readonly property real piso: completos.length ? Math.min(...completos.map((d) => d.minima)) : 0
    readonly property real teto: completos.length ? Math.max(...completos.map((d) => d.maxima)) : 0
    // do azul ao âmbar ao longo da escala da semana
    readonly property var tons: escuro ? [[0, 0x75, 0xC5, 0xF8], [1, 0xFF, 0xD1, 0x78]] : [[0, 0x32, 0x81, 0xB9], [0.3, 0x65, 0xA7, 0xC4], [0.7, 0xE7, 0xBA, 0x76], [1, 0xD5, 0x8C, 0x16]]
    function tom(t) {
        let i = 1
        while (i < tons.length - 1 && t > tons[i][0]) ++i
        const a = tons[i - 1], b = tons[i], k = Math.max(0, Math.min(1, (t - a[0]) / (b[0] - a[0])))
        return Qt.rgba((a[1] + (b[1] - a[1]) * k) / 255, (a[2] + (b[2] - a[2]) * k) / 255, (a[3] + (b[3] - a[3]) * k) / 255, 1)
    }
    readonly property bool comChuva: dias.some((d) => ha(d.chance))
    readonly property bool comGraus: dias.some((d) => ha(d.minima) || ha(d.maxima))
    readonly property bool parcial: tem && (!temperatura || !obs.currentConditions || dias.length === 0
        || dias.some((d) => !ha(d.minima) || !ha(d.maxima) || (comChuva && !ha(d.chance))))

    // ---------------------------------------------------------------- teclado: o anel só para quem o usa; o que recebe o foco entra à vista
    function rolar(y) { rolo.contentY = Math.max(0, Math.min(rolo.contentHeight - rolo.height, y)) }
    function mostrar(i) { const y = i.mapToItem(conteudo, 0, 0).y; if (y < rolo.contentY) rolar(y - 8); else if (y + i.height > rolo.contentY + rolo.height) rolar(y + i.height - rolo.height + 8) }

    component Letra: Text {
        property real corpo: 1               // em relação ao texto do painel
        color: raiz.cores.texto
        font.pixelSize: Math.round(corpo * raiz.em)
        textFormat: Text.PlainText
        Accessible.role: Accessible.StaticText
        Accessible.name: text
    }
    component Risco: Shape {                 // os sinais de linha, numa caixa de 24 × 24
        property string caminho
        property real lado: 1.21
        property color cor: raiz.cores.texto
        property bool cheio: false
        readonly property real k: lado * raiz.em / 24
        width: lado * raiz.em; height: width
        preferredRendererType: Shape.CurveRenderer
        ShapePath {
            scale: Qt.size(k, k)
            strokeColor: cheio ? "transparent" : cor; strokeWidth: cheio ? -1 : 1.8 * k; fillColor: cheio ? cor : "transparent"; capStyle: ShapePath.RoundCap; joinStyle: ShapePath.RoundJoin
            PathSvg { path: caminho }
        }
    }
    component Cartao: Item {
        Rectangle { anchors.fill: parent; radius: 14; color: raiz.cores.veu; visible: raiz.cores.lidas.veu > 0 }
        Rectangle { anchors.fill: parent; radius: 14; color: raiz.cores.cartao; border.width: 1; border.color: raiz.cores.cartaoBorda }
    }
    component Acionavel: Item {
        id: acao
        property alias corpo: escrita.corpo
        property alias sublinhado: escrita.font.underline
        property string texto
        property color cor: raiz.cores.texto
        property int papel: Accessible.Button
        property real folga: 0
        signal acionado()
        implicitWidth: escrita.implicitWidth + 2 * folga
        implicitHeight: escrita.implicitHeight + folga
        activeFocusOnTab: visible || activeFocus
        Accessible.role: papel
        Accessible.name: texto
        Accessible.focusable: true
        Accessible.onPressAction: acionado()
        onActiveFocusChanged: if (activeFocus) raiz.mostrar(acao)
        Keys.onPressed: (ev) => { if ([Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space].indexOf(ev.key) >= 0) { ev.accepted = true; if (!ev.isAutoRepeat) acao.acionado() } }
        Rectangle { visible: acao.folga > 0; anchors.fill: parent; radius: 9; color: raiz.cores.fundoDoBotao; Rectangle { anchors.fill: parent; radius: 9; color: raiz.cores.sobre; visible: sob.containsMouse } }
        Letra { id: escrita; anchors.centerIn: parent; text: acao.texto; color: acao.cor; Accessible.ignored: true }
        Controles.Anel { cores: raiz.cores; anchors.fill: parent; anchors.margins: -3; radius: acao.folga > 0 ? 12 : 6; visible: acao.activeFocus && raiz.entrada.teclado }
        MouseArea { id: sob; anchors.fill: parent; hoverEnabled: true; cursorShape: Qt.PointingHandCursor; onClicked: acao.acionado() }
    }
    readonly property var riscos: ({
        lugar: "M19.5 10c0 4-7.5 11.5-7.5 11.5S4.5 14 4.5 10a7.5 7.5 0 1 1 15 0ZM15 10a3 3 0 1 1-6 0 3 3 0 0 1 6 0",
        cortada: "M3 3l18 18M2 9q1.4-1.4 3.6-2.2M10 5.2Q17 4.4 22 9M5 13q2.2-2 4.4-2.4M16 11q1.4.6 3 2M8.6 16.5Q12 14 15.4 16.5M12 20h.01",
        nuvem: "M7 18a5 5 0 0 1-1-10 6 6 0 0 1 11 1 4.5 4.5 0 1 1 .5 9Z",
        umidade: "M12 2C10 6 5 10 5 15a7 7 0 0 0 14 0c0-5-5-9-7-13Z",
        pressao: "M4 18a10 10 0 1 1 16 0ZM12 15l5-7M5 12h1m6-8v2m6 6h1M11 15a1 1 0 1 1 2 0 1 1 0 0 1-2 0Z",
        vento: "M3 8h11a3 3 0 1 0-3-3M2 12h17a2.5 2.5 0 1 0-2.4-3M4 16h10a3 3 0 1 1-3 3",
        olho: "M2 12q4.5-7 10-7t10 7q-4.5 7-10 7T2 12ZM15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0",
        aviso: "M12 3 22 20H2ZM12 10v4M12 17h.01",
        seta: "M12 1.5 18 22l-6-4.5L6 22Z"
    })

    Flickable {
        id: rolo
        anchors.fill: parent
        contentWidth: width
        contentHeight: raiz.altura
        interactive: contentHeight > height + 1
        boundsBehavior: Flickable.StopAtBounds
        clip: interactive
        focus: true
        activeFocusOnTab: true              // o alfinete do Plasma manda o Tab para o primeiro item do painel: ele precisa existir sempre
        Accessible.role: Accessible.Pane
        Accessible.name: "Previsão do tempo" + (raiz.cidade !== "" ? ", " + raiz.cidade : "")
        Keys.onPressed: (ev) => {
            if (!interactive) return
            const passos = { [Qt.Key_Up]: -3 * raiz.em, [Qt.Key_Down]: 3 * raiz.em, [Qt.Key_PageUp]: -height * 0.9, [Qt.Key_PageDown]: height * 0.9, [Qt.Key_Home]: -contentHeight, [Qt.Key_End]: contentHeight }
            const p = passos[ev.key]
            if (p === undefined || (p < 0 && contentY <= 0) || (p > 0 && atYEnd)) return          // no começo, a seta para cima segue para o cabeçalho
            ev.accepted = true
            raiz.rolar(contentY + p)
        }
        T.ScrollBar.vertical: T.ScrollBar {          // a do Plasma traz um risco vertical, que cortava a coluna das máximas. Esta cabe na margem
            visible: rolo.interactive
            width: 6; padding: 1
            contentItem: Rectangle { implicitWidth: 4; radius: 2; color: raiz.cores.texto; opacity: parent.pressed ? 0.6 : parent.hovered ? 0.5 : 0.35 }
        }

        Item {
            id: conteudo
            x: raiz.lado
            width: raiz.dentro
            height: raiz.tem ? credito.y + credito.height + 8 : vazio.y + vazio.height + 8

            // ---- agora
            Item {
                id: agora
                visible: raiz.tem
                y: 0
                width: parent.width
                height: !raiz.tem ? 0 : Math.max(9.4 * raiz.em, leituras.y + leituras.height + 2.08 * raiz.em)
                Tempo.Serra {
                    anchors.fill: parent
                    escuro: raiz.escuro
                    raio: 14
                    parte: 0.38
                    texto: String(raiz.cores.texto)
                    base: raiz.escuro ? "#21303E" : "#F0F4F7"
                    fio: raiz.escuro ? Qt.rgba(220 / 255, 239 / 255, 1, 0.196) : Qt.rgba(38 / 255, 58 / 255, 75 / 255, 0.2)
                }
                Risco { x: 1.06 * raiz.em; y: 0.9 * raiz.em + 0.02 * raiz.em; caminho: raiz.riscos.lugar; visible: lugarAgora.text !== "" }
                Letra {
                    id: lugarAgora
                    x: 2.56 * raiz.em; y: 0.9 * raiz.em
                    width: (ceu.visible ? ceu.x : parent.width - raiz.em) - x - 0.4 * raiz.em
                    corpo: 1.07; font.weight: 620
                    wrapMode: Text.Wrap; maximumLineCount: 3; elide: Text.ElideRight
                    text: raiz.cidade
                    Accessible.role: Accessible.Heading
                }
                Item {
                    id: medida
                    x: 1.06 * raiz.em
                    y: lugarAgora.y + (lugarAgora.text !== "" ? lugarAgora.height + 0.15 * raiz.em : 0)
                    width: lugarAgora.x + lugarAgora.width - x
                    readonly property real aoLado: numero.visible ? grau.x + grau.width + 0.9 * raiz.em : 0
                    readonly property bool embaixo: numero.visible && palavra.width > width - aoLado       // com o texto ampliado, uma palavra não se parte
                    height: embaixo ? 3.55 * raiz.em + (condicao.visible ? condicao.height : 0) : Math.max(numero.visible ? 3.55 * raiz.em : 0, condicao.visible ? condicao.height : 0)
                    TextMetrics { id: palavra; font: condicao.font; text: condicao.text.split(" ").reduce((a, b) => b.length > a.length ? b : a, "") }
                    Letra {
                        id: numero
                        x: -0.12 * raiz.em
                        visible: raiz.temperatura !== null
                        y: ((medida.embaixo ? 3.55 * raiz.em : medida.height) - height) / 2
                        corpo: 3.34; font.letterSpacing: -2 * raiz.escala; font.features: { "tnum": 1 }
                        text: raiz.temperatura ? raiz.temperatura[0] : ""
                        Accessible.name: raiz.temperatura ? "Agora: " + raiz.temperatura[0] + " " + raiz.temperatura[1] : ""
                    }
                    Letra { id: grau; visible: numero.visible; x: numero.x + numero.width + 0.3 * raiz.em; y: numero.y + 0.5 * raiz.em; corpo: 1.67; text: raiz.temperatura ? raiz.temperatura[1] : ""; Accessible.ignored: true }
                    Letra {
                        id: condicao
                        visible: text !== ""
                        x: medida.embaixo ? 0 : medida.aoLado
                        width: parent.width - x
                        y: medida.embaixo ? 3.55 * raiz.em : (medida.height - height) / 2
                        corpo: 1.03; font.weight: 610
                        wrapMode: Text.Wrap
                        text: raiz.obs && raiz.obs.currentConditions ? raiz.maiuscula(raiz.obs.currentConditions) : ""
                    }
                }
                Tempo.Ceu {
                    id: ceu
                    visible: raiz.icone !== ""
                    x: parent.width - width - 1.7 * raiz.em
                    y: 1.1 * raiz.em
                    tamanho: 5.6 * raiz.em
                    escuro: raiz.escuro
                    icone: raiz.icone
                }
                Item {                       // sensação e vento: lado a lado ou, sem largura, um sob o outro
                    id: leituras
                    x: 1.06 * raiz.em
                    y: medida.y + medida.height + 0.25 * raiz.em
                    width: parent.width - 2 * x
                    readonly property real linha: 1.35 * raiz.em
                    readonly property bool emDuas: sente.visible && sopra.visible && sente.implicitWidth + dizVento.implicitWidth + 2.6 * raiz.em > 0.72 * width       // lado a lado, sem chegar ao pico da serra
                    height: !(sente.visible || sopra.visible) ? 0 : emDuas ? 2 * linha : linha
                    Letra { id: sente; visible: raiz.sensacao !== ""; height: leituras.linha; verticalAlignment: Text.AlignVCenter; corpo: 0.91; font.weight: 520; text: "Sensação de " + raiz.sensacao }
                    Item {
                        id: sopra
                        visible: raiz.vento !== null
                        readonly property bool comSeta: raiz.rumo >= 0 && raiz.vento !== null && raiz.obs.windSpeed > 0
                        readonly property real recuo: sente.visible && !leituras.emDuas ? 1.1 * raiz.em : 0
                        x: leituras.emDuas || !sente.visible ? 0 : sente.width; y: leituras.emDuas ? leituras.linha : 0
                        width: seta.x + seta.width + dizVento.implicitWidth
                        height: leituras.linha
                        Accessible.role: Accessible.StaticText
                        Accessible.name: dizVento.text + (comSeta ? ", vindo do " + raiz.nomesDaRosa[raiz.rumo] : "")
                        Rectangle { visible: sopra.recuo > 0; x: 0.55 * raiz.em; anchors.verticalCenter: parent.verticalCenter; width: 1; height: 0.95 * raiz.em; color: raiz.cores.texto; opacity: 0.3 }
                        // a convenção do Plasma: a seta aponta para onde o vento vai
                        Risco { id: seta; visible: sopra.comSeta; x: sopra.recuo; anchors.verticalCenter: parent.verticalCenter; lado: 0.9; cheio: true; caminho: raiz.riscos.seta; rotation: raiz.rumo * 22.5 + 180 }
                        Letra { id: dizVento; x: sopra.comSeta ? seta.x + 1.25 * raiz.em : sopra.recuo; height: parent.height; verticalAlignment: Text.AlignVCenter; corpo: 0.91; font.weight: 520; text: raiz.vento ? (raiz.obs.windSpeed > 0 ? "Vento " + raiz.vento.join(" ") : "Sem vento") : ""; Accessible.ignored: true }
                        HoverHandler { id: sobreVento }
                        PC3.ToolTip { text: "Vento vindo do " + raiz.nomesDaRosa[Math.max(0, raiz.rumo)]; visible: sobreVento.hovered && sopra.comSeta; delay: 500 }
                    }
                }
            }

            // ---- sem atualizar, ou com falta de algo
            Cartao {
                id: recado
                visible: raiz.tem && (raiz.atrasado || raiz.parcial)
                y: agora.y + agora.height + (visible ? 10 : 0)
                width: parent.width
                height: visible ? dizer.implicitHeight + 1.1 * raiz.em : 0
                Risco { x: 0.78 * raiz.em; anchors.verticalCenter: parent.verticalCenter; caminho: raiz.atrasado ? raiz.riscos.cortada : raiz.riscos.nuvem }
                Letra { id: dizer; x: 2.6 * raiz.em; anchors.verticalCenter: parent.verticalCenter; width: parent.width - x - 0.78 * raiz.em; corpo: 0.91; wrapMode: Text.Wrap; text: raiz.atrasado ? "Não foi possível atualizar · Últimos dados disponíveis" : "Algumas informações estão indisponíveis." }
            }

            // ---- os avisos da meteorologia, com as fontes que os têm
            Column {
                id: avisos
                y: recado.y + recado.height
                width: parent.width
                height: visible ? implicitHeight : 0
                visible: raiz.lido !== null && raiz.lido.avisos !== null && linhasDeAviso.count > 0
                Repeater {
                    id: linhasDeAviso
                    model: raiz.lido ? raiz.lido.avisos : null
                    Item {
                        id: aviso
                        required property var model
                        width: avisos.width
                        height: 10 + textoDoAviso.height + 1.1 * raiz.em
                        Cartao { y: 10; width: parent.width; height: parent.height - 10 }
                        Risco { x: 0.78 * raiz.em; y: 10 + 0.5 * raiz.em; caminho: raiz.riscos.aviso; cor: aviso.model.priority >= 2 ? raiz.cores.avisoSinal : raiz.cores.texto }
                        Column {
                            id: textoDoAviso
                            x: 2.6 * raiz.em; y: 10 + 0.55 * raiz.em
                            width: parent.width - x - 0.78 * raiz.em
                            spacing: 0.2 * raiz.em
                            Letra { width: parent.width; wrapMode: Text.Wrap; corpo: 0.91; font.weight: 560; text: aviso.model.description ?? "" }
                            Letra { visible: text !== ""; width: parent.width; corpo: 0.82; color: raiz.apoio; text: aviso.model.timestamp ? aviso.model.timestamp.toLocaleString(Qt.locale(), Locale.ShortFormat) : "" }
                            Acionavel { visible: !!aviso.model.info; corpo: 0.91; texto: "Mais informações"; cor: raiz.cores.acaoLida; papel: Accessible.Link; onAcionado: Qt.openUrlExternally(aviso.model.info) }
                        }
                    }
                }
            }

            // ---- a semana
            Cartao {
                id: semana
                visible: raiz.tem && raiz.dias.length > 0
                y: avisos.y + avisos.height + (visible ? 10 : 0)
                width: parent.width
                height: visible ? cabeca.height + raiz.dias.length * alturaDoDia + 0.3 * raiz.em + 4 : 0
                Accessible.role: Accessible.List
                Accessible.name: "Próximos dias"
                readonly property real alturaDoDia: 2.77 * raiz.em
                readonly property real folga: 0.78 * raiz.em
                readonly property bool justa: width < 24 * raiz.em                                     // texto ampliado: as colunas se aproximam, como na prévia
                readonly property real xCeu: folga + Math.max((justa ? 2.65 : 3.2) * raiz.em, maiorDia.width + 0.2 * raiz.em) + (justa ? 0 : 0.55) * raiz.em
                readonly property real xChuva: xCeu + (justa ? 2.4 : 2.85) * raiz.em
                readonly property real xMin: raiz.comChuva ? xChuva + (justa ? 3.6 : 4.15) * raiz.em : xCeu + 2.75 * raiz.em
                readonly property real larguraDoGrau: Math.max(maiorGrau.width, 1.9 * raiz.em) + 2
                readonly property real xBarra: xMin + larguraDoGrau + 0.5 * raiz.em
                readonly property real xMax: width - folga - larguraDoGrau
                readonly property real larguraDaBarra: xMax - 0.5 * raiz.em - xBarra
                // a barra só ajuda: sem lugar para ela, ou com a semana toda na mesma temperatura, ficam os números
                readonly property bool comBarra: larguraDaBarra >= 2.5 * raiz.em && raiz.teto > raiz.piso
                TextMetrics { id: maiorDia; font.pixelSize: Math.round(raiz.em); font.weight: 700; text: "Hoje" }
                TextMetrics { id: maiorGrau; font.pixelSize: Math.round(raiz.em); font.weight: 620; font.features: { "tnum": 1 }; text: raiz.dias.reduce((a, d) => [a, raiz.curto(d.maxima), raiz.curto(d.minima)].sort((x, y) => y.length - x.length)[0], "20°") }

                Item {
                    id: cabeca
                    y: 4
                    width: parent.width
                    height: 1.95 * raiz.em
                    component Titulo: Letra { corpo: 0.82; anchors.verticalCenter: parent.verticalCenter; color: raiz.apoio; Accessible.ignored: true }
                    Titulo { x: semana.folga; text: "Dia" }
                    Titulo { visible: raiz.comChuva; x: semana.xChuva; text: "Chuva" }
                    Titulo { visible: raiz.comGraus; x: semana.xMin; text: "Mín." }
                    Titulo { visible: raiz.comGraus; anchors.right: parent.right; anchors.rightMargin: semana.folga; text: "Máx." }
                }
                Repeater {
                    model: raiz.dias
                    Item {
                        id: dia
                        required property var modelData
                        required property int index
                        readonly property date quando: new Date(modelData.data + "T12:00:00")
                        readonly property string condicao: raiz.maiuscula(modelData.condicao)
                        readonly property bool inteiro: raiz.completo(modelData)
                        function comChance(o) { return raiz.maiuscula(o.condicao) + (raiz.ha(o.chance) ? " (" + Math.round(o.chance) + "%)" : "") }
                        readonly property string dica: modelData.noite ? [modelData.condicao ? "Dia: " + comChance(modelData) : "", modelData.noite.condicao ? "Noite: " + comChance(modelData.noite) : ""].filter((x) => x !== "").join("\n") : modelData.condicao ? comChance(modelData) : ""
                        y: cabeca.y + cabeca.height + index * semana.alturaDoDia
                        width: semana.width
                        height: semana.alturaDoDia
                        Accessible.role: Accessible.ListItem
                        Accessible.name: [modelData.hoje ? "Hoje" : Qt.locale().dayName(quando.getDay(), Locale.LongFormat) + ", " + quando.getDate(), condicao || "condição indisponível",
                            raiz.ha(modelData.chance) ? "chance de chuva de " + Math.round(modelData.chance) + "%" : raiz.comChuva ? "chance de chuva indisponível" : "",
                            raiz.ha(modelData.minima) ? "mínima de " + raiz.inteiro(modelData.minima) : "mínima indisponível", raiz.ha(modelData.maxima) ? "máxima de " + raiz.inteiro(modelData.maxima) : "máxima indisponível"].filter((x) => x !== "").join(", ")
                        Rectangle { x: semana.folga; width: parent.width - 2 * x; height: 1; color: raiz.cores.linha }
                        Letra {
                            x: semana.folga; anchors.verticalCenter: parent.verticalCenter
                            text: dia.modelData.hoje ? "Hoje" : raiz.maiuscula(Qt.locale().dayName(dia.quando.getDay(), Locale.ShortFormat)).replace(".", "")
                            font.weight: dia.modelData.hoje ? 700 : 520
                            color: dia.modelData.hoje ? raiz.cores.acaoLida : raiz.cores.texto
                            Accessible.ignored: true
                        }
                        Tempo.Ceu { visible: icone !== ""; x: semana.xCeu; anchors.verticalCenter: parent.verticalCenter; tamanho: 2.1 * raiz.em; escuro: raiz.escuro; icone: dia.modelData.icone ?? (dia.modelData.noite ? dia.modelData.noite.icone ?? "" : "") }
                        Letra { visible: !dia.modelData.icone && !(dia.modelData.noite && dia.modelData.noite.icone); x: semana.xCeu + (2.1 * raiz.em - width) / 2; anchors.verticalCenter: parent.verticalCenter; color: raiz.apoio; text: "—"; Accessible.ignored: true }
                        Item {
                            visible: raiz.comChuva
                            x: semana.xChuva
                            height: parent.height
                            Risco { visible: raiz.ha(dia.modelData.chance); y: (parent.height - height) / 2; x: -0.1 * raiz.em; lado: 0.95; cor: raiz.chuva; caminho: raiz.riscos.umidade }
                            Letra { x: raiz.em; anchors.verticalCenter: parent.verticalCenter; corpo: 0.95; font.weight: 550; color: raiz.ha(dia.modelData.chance) ? raiz.chuva : raiz.apoio; text: raiz.ha(dia.modelData.chance) ? Math.round(dia.modelData.chance) + "%" : "—"; Accessible.ignored: true }
                        }
                        Letra { visible: raiz.comGraus; x: semana.xMin; anchors.verticalCenter: parent.verticalCenter; color: raiz.apoio; font.features: { "tnum": 1 }; text: raiz.curto(dia.modelData.minima); Accessible.ignored: true }
                        Rectangle {
                            visible: semana.comBarra && dia.inteiro
                            x: semana.xBarra; anchors.verticalCenter: parent.verticalCenter
                            width: semana.larguraDaBarra; height: 0.4 * raiz.em; radius: height / 2
                            color: raiz.cores.trilho
                            Item {                       // as cores são as da escala da semana: aqui aparece só o trecho do dia
                                id: trecho
                                readonly property real de: dia.inteiro ? (dia.modelData.minima - raiz.piso) / (raiz.teto - raiz.piso) : 0
                                readonly property real ate: dia.inteiro ? (dia.modelData.maxima - raiz.piso) / (raiz.teto - raiz.piso) : 0
                                objectName: "intervalo"
                                x: de * parent.width
                                width: Math.max(parent.height, (ate - de) * parent.width)
                                height: parent.height
                                Rectangle {
                                    anchors.fill: parent; radius: height / 2
                                    gradient: Gradient {
                                        orientation: Gradient.Horizontal
                                        GradientStop { position: 0; color: raiz.tom(trecho.de) }
                                        GradientStop { position: 0.25; color: raiz.tom(trecho.de + 0.25 * (trecho.ate - trecho.de)) }
                                        GradientStop { position: 0.5; color: raiz.tom((trecho.de + trecho.ate) / 2) }
                                        GradientStop { position: 0.75; color: raiz.tom(trecho.de + 0.75 * (trecho.ate - trecho.de)) }
                                        GradientStop { position: 1; color: raiz.tom(trecho.ate) }
                                    }
                                }
                            }
                        }
                        Letra { visible: raiz.comGraus; anchors.right: parent.right; anchors.rightMargin: semana.folga; anchors.verticalCenter: parent.verticalCenter; font.weight: 620; font.features: { "tnum": 1 }; text: raiz.curto(dia.modelData.maxima); Accessible.ignored: true }
                        HoverHandler { id: sobreDia }
                        PC3.ToolTip { text: dia.dica; visible: sobreDia.hovered && dia.dica !== ""; delay: 500 }
                    }
                }
            }

            // ---- as medições
            Cartao {
                id: detalhes
                visible: raiz.tem && raiz.medicoes.length > 0
                y: semana.y + semana.height + (visible ? 10 : 0)
                width: parent.width
                readonly property real util: width - 1.2 * raiz.em
                readonly property real maior: { let m = 0; for (let i = 0; i < medidas.count; ++i) { const c = medidas.itemAt(i); if (c) m = Math.max(m, c.precisa) } return m }
                readonly property int colunas: { for (let n = Math.min(3, raiz.medicoes.length); n > 1; --n) if (maior <= util / n) return n; else if (raiz.medicoes.length <= 3) break; return 1 }
                readonly property bool empilhada: colunas === 1
                readonly property real alturaDaLinha: empilhada ? 2.3 * raiz.em : 3.5 * raiz.em
                height: visible ? Math.ceil(raiz.medicoes.length / colunas) * alturaDaLinha + 1.1 * raiz.em : 0
                Accessible.role: Accessible.List
                Accessible.name: "Medições de agora"
                Repeater {
                    id: medidas
                    model: raiz.medicoes
                    Item {
                        id: celula
                        required property var modelData
                        required property int index
                        readonly property int coluna: index % detalhes.colunas
                        readonly property int linha: Math.floor(index / detalhes.colunas)
                        readonly property int naLinha: Math.min(detalhes.colunas, raiz.medicoes.length - linha * detalhes.colunas)
                        readonly property real precisa: Math.max(nome.implicitWidth + 1.45 * raiz.em, numeroMedido.implicitWidth + unidade.implicitWidth + 0.3 * raiz.em) + raiz.em
                        width: detalhes.util / naLinha
                        height: detalhes.alturaDaLinha
                        x: 0.6 * raiz.em + coluna * width
                        y: 0.55 * raiz.em + linha * height
                        Accessible.role: Accessible.ListItem
                        Accessible.name: modelData.nome + ": " + modelData.numero + (modelData.unidade !== "" ? " " + modelData.unidade : "")
                        Rectangle { visible: celula.coluna > 0; y: 0.2 * raiz.em; width: 1; height: parent.height - 0.4 * raiz.em; color: raiz.cores.linha }
                        Rectangle { visible: detalhes.empilhada && celula.linha > 0; x: 0.3 * raiz.em; width: parent.width - 2 * x; height: 1; color: raiz.cores.linha }
                        Item {
                            width: 1.45 * raiz.em + nome.implicitWidth
                            height: 1.5 * raiz.em
                            x: detalhes.empilhada ? 0.3 * raiz.em : (parent.width - width) / 2
                            y: detalhes.empilhada ? (parent.height - height) / 2 : 0.15 * raiz.em
                            Risco { anchors.verticalCenter: parent.verticalCenter; lado: 1.15; cor: raiz.apoio; caminho: raiz.riscos[celula.modelData.icone] }
                            Letra { id: nome; x: 1.45 * raiz.em; anchors.verticalCenter: parent.verticalCenter; corpo: 0.88; color: raiz.apoio; text: celula.modelData.nome; Accessible.ignored: true }
                        }
                        Item {
                            readonly property real vao: celula.modelData.unidade === "" || celula.modelData.unidade === "%" ? 0 : 0.27 * raiz.em
                            width: numeroMedido.implicitWidth + vao + unidade.implicitWidth
                            height: 1.5 * raiz.em
                            x: detalhes.empilhada ? parent.width - width - 0.3 * raiz.em : (parent.width - width) / 2
                            y: detalhes.empilhada ? (parent.height - height) / 2 : 1.8 * raiz.em
                            Letra { id: numeroMedido; anchors.verticalCenter: parent.verticalCenter; corpo: 1.09; font.weight: 610; text: celula.modelData.numero; Accessible.ignored: true }
                            Letra { id: unidade; x: numeroMedido.implicitWidth + parent.vao; anchors.baseline: numeroMedido.baseline; corpo: celula.modelData.unidade === "%" ? 1.09 : 0.91; font.weight: celula.modelData.unidade === "%" ? 610 : 450; text: celula.modelData.unidade; Accessible.ignored: true }
                        }
                    }
                }
            }

            // ---- de onde vêm
            Acionavel {
                id: credito
                visible: raiz.tem && texto !== ""
                readonly property string endereco: raiz.meta && raiz.meta.creditURL ? String(raiz.meta.creditURL) : ""
                x: parent.width - width - 4
                y: detalhes.y + detalhes.height + (visible ? 0.75 * raiz.em : 0)
                width: Math.min(implicitWidth, parent.width - 8)
                height: visible ? implicitHeight : 0
                corpo: 0.83
                texto: raiz.meta && raiz.meta.credit ? String(raiz.meta.credit) : ""
                cor: raiz.cores.texto
                papel: endereco !== "" ? Accessible.Link : Accessible.StaticText
                activeFocusOnTab: (visible && endereco !== "") || activeFocus
                enabled: endereco !== ""
                onAcionado: if (endereco !== "") Qt.openUrlExternally(endereco)
            }

            // ---- nada para mostrar: sem cidade, buscando ou sem resposta
            Cartao {
                id: vazio
                visible: !raiz.tem
                y: 3
                width: parent.width
                height: escolher.y + (escolher.visible ? escolher.height : 0) + 1.3 * raiz.em
                Risco { id: sinal; y: 1.3 * raiz.em; anchors.horizontalCenter: parent.horizontalCenter; lado: 2.5; caminho: raiz.semCidade ? raiz.riscos.lugar : raiz.situacao === 1 ? raiz.riscos.nuvem : raiz.riscos.cortada }
                Letra { id: titulo; x: raiz.em; y: sinal.y + sinal.height + 0.7 * raiz.em; width: parent.width - 2 * x; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.Wrap; corpo: 1.14; font.weight: 620; text: raiz.semCidade ? "Escolha uma cidade" : raiz.situacao === 1 ? "Buscando a previsão…" : "Previsão indisponível" }
                Letra { id: explica; x: raiz.em; y: titulo.y + titulo.height + 0.3 * raiz.em; width: parent.width - 2 * x; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.Wrap; corpo: 0.95; color: raiz.apoio
                    text: raiz.semCidade ? "A previsão precisa de um local." : raiz.situacao === 1 ? "Os dados chegam em instantes." : "Ainda não há dados" + (raiz.cidade !== "" ? " de " + raiz.cidade : " para esta cidade") + "." }
                Acionavel { id: escolher; visible: raiz.semCidade; anchors.horizontalCenter: parent.horizontalCenter; y: explica.y + explica.height + (visible ? 0.9 * raiz.em : 0); folga: 0.8 * raiz.em; corpo: 0.9; texto: "Definir local…"; cor: raiz.cores.acaoNoBotao; onAcionado: raiz.app.plasmoid.internalAction("configure").trigger() }
            }
        }
    }
    Controles.Anel {                         // o conteúdo todo é uma parada do teclado: dali as setas rolam, quando falta altura
        cores: raiz.cores
        anchors.fill: parent; anchors.margins: 1
        radius: 14
        visible: rolo.activeFocus && raiz.entrada.teclado
    }
}
