// SerraOS — bandeja do topo (0.7.6): o painel de mídia, dentro da bandeja nativa. O Plasma cria este arquivo no lugar do painel dele;
// "app" (o miniaplicativo nativo) e "modelo" (a lista de tocadores dele) chegam logo depois. Todo comando sai por eles:
// uma ordem por gesto, só ao tocador escolhido. Nada é inventado: sem duração não há linha do tempo, sem capa não há
// imagem, e uma ação que o tocador não oferece não aparece (ou fica apagada, quando é passageira).
import QtQuick
import QtQuick.Effects
import QtQuick.Layouts
import QtQuick.Window
import org.kde.kirigami as Kirigami
import org.kde.plasma.components as PC3
import org.kde.plasma.extras as PlasmaExtras
import org.kde.plasma.private.mpris as Mpris
import org.serraos.topo
import org.serraos.painel
import org.serraos.controle

Item {
    id: m
    objectName: "serraos-midia"
    property Item app: null
    property var modelo: null
    readonly property var jog: modelo ? modelo.currentPlayer : null
    readonly property bool aberto: app !== null && app.expanded
    readonly property real escala: Math.max(1, Paisagem.tamanhoTexto / 10)
    readonly property int lado: 10
    // a janela da bandeja segue esta medida. É uma soma de seções, e não a altura de um Layout, porque os Layouts só se
    // refazem com a janela à vista: assim a altura já está certa quando o painel abre
    readonly property real serraosAltura: Math.ceil(imagem.alto + nomesLargos.alto + cartao.alto + tempo.alto + comandos.alto + fonteAtual.alto + listaFontes.alto + extras.alto) + 8
    implicitWidth: 432
    implicitHeight: serraosAltura
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    Cores { id: tons; escuro: m.escuro }

    // ---- o que o tocador informa
    readonly property string faixa: app ? app.track : ""
    readonly property string fonte: app ? app.identity : ""
    readonly property bool tocando: app !== null && app.isPlaying
    readonly property bool comanda: app !== null && app.canControl
    readonly property bool podeTocar: app !== null && (tocando ? app.canPause : app.canPlay)
    readonly property double duracao: jog ? jog.length : 0
    readonly property bool comTempo: faixa !== "" && duracao >= 1e6
    readonly property bool podeBuscar: jog !== null && jog !== undefined && jog.canSeek
    readonly property bool temAleatorio: comanda && app.shuffle !== Mpris.ShuffleStatus.Unknown
    readonly property bool temRepetir: comanda && app.loopStatus !== Mpris.LoopStatus.Unknown
    readonly property bool temFaixas: app !== null && (app.canGoPrevious || app.canGoNext)
    readonly property bool temVelocidade: app !== null && (app.minimumPlaybackRate <= 0.75 || app.maximumPlaybackRate >= 1.25)
    readonly property bool temAcoes: app !== null && (app.canRaise || app.canQuit || (comanda && app.canStop))
    readonly property int fontes: Math.max(0, linhas.count - 1)         // a primeira linha é "escolher automaticamente"
    property bool escolhendo: false
    onFontesChanged: if (fontes < 2) escolhendo = false
    onAbertoChanged: { if (!aberto) escolhendo = false; else reler() }

    // ---- posição: a do tocador, somando 1 s por segundo enquanto toca e o painel está à vista (como no nativo)
    property double posicao: 0
    property double alvo: 0
    function reler() { if (jog) { posicao = jog.position; jog.updatePosition() } }
    function buscar(v) { posicao = v; alvo = v; pedido.restart() }
    onJogChanged: { pedido.stop(); reler() }
    onDuracaoChanged: { if (!pedido.running) { posicao = 0; if (jog) jog.updatePosition() } }
    Connections {
        target: m.jog ?? null
        function onPositionChanged() { if (!regua.arrastando && !pedido.running) m.posicao = m.jog.position }
    }
    Timer { id: pedido; interval: 100; onTriggered: if (m.jog && m.podeBuscar && m.jog.position !== m.alvo) m.jog.position = m.alvo }
    Timer {
        interval: 1000 / Math.max(0.1, m.app ? m.app.playbackRate : 1)
        repeat: true
        running: m.aberto && m.tocando && m.comTempo && !regua.arrastando
        onTriggered: if (m.posicao + 1e6 > m.duracao) m.jog.updatePosition(); else m.posicao += 1e6
    }

    // ---- capa: troca só quando a nova terminou de carregar, para o painel não encolher e crescer no meio
    readonly property string pedida: app ? app.albumArt : ""
    property string capa: ""
    property size capaTamanho: Qt.size(0, 0)
    readonly property real razao: capaTamanho.height > 0 ? capaTamanho.width / capaTamanho.height : 0
    readonly property bool larga: razao >= 1.25 && capaTamanho.width >= 320
    readonly property bool junto: !larga && Math.min(capaTamanho.width, capaTamanho.height) >= 48
    onPedidaChanged: resolver()
    function resolver() {
        if (pedida === "") { semCapa.restart(); return }
        if (nova.status === Image.Ready) { semCapa.stop(); capaTamanho = Qt.size(nova.implicitWidth, nova.implicitHeight); capa = pedida }
        else if (nova.status === Image.Error) { semCapa.stop(); capa = ""; capaTamanho = Qt.size(0, 0) }
    }
    Timer { id: semCapa; interval: 350; onTriggered: if (m.pedida === "") { m.capa = ""; m.capaTamanho = Qt.size(0, 0) } }
    // arquivo local: lido na hora, para o painel já abrir na medida da capa; da internet, em segundo plano
    Image { id: nova; visible: false; asynchronous: !m.pedida.startsWith("file:"); source: m.pedida; sourceSize.width: 1280; onStatusChanged: m.resolver() }

    // ---- teclado: os atalhos do painel nativo. Um botão com o foco usa as teclas dele antes
    property int apertada: 0
    Keys.onPressed: (e) => {
        apertada = e.key
        if ((e.key === Qt.Key_Tab || e.key === Qt.Key_Backtab) && (e.modifiers & Qt.ControlModifier)) {
            e.accepted = true
            if (fontes > 1) { const volta = e.key === Qt.Key_Backtab || (e.modifiers & Qt.ShiftModifier); modelo.currentIndex = (modelo.currentIndex + (volta ? -1 : 1) + linhas.count) % linhas.count }
        } else if ((e.modifiers & Qt.AltModifier) && e.key >= Qt.Key_0 && e.key <= Qt.Key_9) {
            const i = e.key === Qt.Key_0 ? 9 : e.key - Qt.Key_1
            if (i < linhas.count) { e.accepted = true; modelo.currentIndex = i }
        } else if (e.key === Qt.Key_Escape && escolhendo) { e.accepted = true; escolhendo = false }
        else if (activeFocus && comTempo && podeBuscar && (e.key === Qt.Key_Left || e.key === Qt.Key_Right)) {
            e.accepted = true; buscar(Math.max(0, Math.min(duracao, posicao + (e.key === Qt.Key_Left ? -5e6 : 5e6))))
        }
    }
    Keys.onReleased: (e) => {
        if (e.modifiers || e.isAutoRepeat || apertada !== e.key || !app) return
        apertada = 0
        const anda = (v) => { if (comTempo && podeBuscar) buscar(Math.max(0, Math.min(duracao, v))) }
        e.accepted = true
        if (e.key === Qt.Key_Space || e.key === Qt.Key_K) { if (podeTocar) app.togglePlaying() }
        else if (e.key === Qt.Key_P) { if (app.canGoPrevious) app.previous() }
        else if (e.key === Qt.Key_N) { if (app.canGoNext) app.next() }
        else if (e.key === Qt.Key_S) { if (app.canStop) app.stop() }
        else if (e.key === Qt.Key_J) anda(posicao - 5e6)
        else if (e.key === Qt.Key_L) anda(posicao + 5e6)
        else if (e.key === Qt.Key_Home) anda(0)
        else if (e.key === Qt.Key_End) anda(duracao)
        else if (e.key >= Qt.Key_0 && e.key <= Qt.Key_9) anda(duracao * (e.key - Qt.Key_0) / 10)
        else e.accepted = false
    }

    component Recorte: Item {           // a imagem inteira da caixa, com cantos suaves
        id: rec
        property real raio: 13
        property int modo: Image.PreserveAspectCrop
        Image { id: img; anchors.fill: parent; source: m.capa; sourceSize.width: 1280; fillMode: rec.modo; visible: false; mipmap: true; smooth: true }
        Item { id: molde; anchors.fill: parent; visible: false; layer.enabled: true; Rectangle { anchors.fill: parent; radius: rec.raio } }
        MultiEffect { anchors.fill: parent; source: img; maskEnabled: true; maskSource: molde; maskThresholdMin: 0.5; maskSpreadAtMin: 1 }
        Rectangle { anchors.fill: parent; radius: rec.raio; color: "transparent"; border.width: 1; border.color: Qt.rgba(1, 1, 1, m.escuro ? 0.10 : 0.25) }
    }
    component Secao: Item {
        property real alto: 0
        visible: alto > 0
        width: parent ? parent.width : 0
        height: alto
    }
    component Textos: Item {            // nome e autor
        readonly property real alto: nome.implicitHeight + (autor.text !== "" ? 2 + autor.implicitHeight : 0)
        height: alto
        Text {
            id: nome
            width: parent.width
            text: m.faixa !== "" ? m.faixa : m.fonte !== "" ? m.fonte : "Nada tocando"
            textFormat: Text.PlainText
            wrapMode: Text.Wrap
            maximumLineCount: 3
            elide: Text.ElideRight
            color: tons.texto
            font.pixelSize: 16 * m.escala; font.weight: 640
            lineHeight: 1.05
            Accessible.role: Accessible.StaticText
            Accessible.name: text
            HoverHandler { id: sobreNome }
            PC3.ToolTip { text: nome.text; visible: sobreNome.hovered && nome.truncated; delay: 500 }
        }
        Text {
            id: autor
            y: nome.implicitHeight + 2
            width: parent.width
            text: {
                if (!m.app || m.faixa === "") return ""
                const p = [m.app.artist, m.app.album !== m.faixa ? m.app.album : "", m.fontes < 2 ? m.fonte : ""]
                return p.filter((x, i) => x && p.indexOf(x) === i).join(" · ")
            }
            textFormat: Text.PlainText
            wrapMode: Text.Wrap
            maximumLineCount: 2
            elide: Text.ElideRight
            color: tons.apoio
            font.pixelSize: 13 * m.escala
            HoverHandler { id: sobreAutor }
            PC3.ToolTip { text: autor.text; visible: sobreAutor.hovered && autor.truncated; delay: 500 }
        }
    }

    Flickable {
        id: rolo
        anchors.fill: parent
        contentHeight: m.serraosAltura
        interactive: contentHeight > height + 1
        clip: interactive
        boundsBehavior: Flickable.StopAtBounds
        PC3.ScrollBar.vertical: PC3.ScrollBar { visible: rolo.interactive }

        Column {
            id: tudo
            x: m.lado
            width: Math.max(m.width, m.implicitWidth) - 2 * m.lado     // a largura útil nunca é menor que 432, mesmo antes de o Plasma arrumar o painel

            // ---- imagem larga: região panorâmica
            Secao {
                id: imagem
                alto: m.larga ? 2 + Math.min(205 * m.escala, Math.round(tudo.width / 2.12)) : 0
                Recorte { y: 2; width: parent.width; height: parent.height - 2 }
            }
            Secao {
                id: nomesLargos
                alto: m.larga ? 14 + textosLargos.alto : 0
                Textos { id: textosLargos; y: 14; width: parent.width }
            }

            // ---- capa quadrada (inteira) ou sem capa: ao lado dos textos
            Secao {
                id: cartao
                readonly property real cima: m.junto ? 2 : 8
                readonly property real caixa: m.junto ? capaJunto.height : 55 * m.escala
                readonly property real miolo: Math.max(caixa, textosJunto.alto)
                alto: m.larga ? 0 : cima + miolo + (m.junto ? 13 : 11)
                Recorte {
                    id: capaJunto
                    visible: m.junto
                    readonly property real teto: 132 * m.escala
                    readonly property real reduz: Math.min(1, teto / Math.max(1, m.capaTamanho.width / Screen.devicePixelRatio), teto / Math.max(1, m.capaTamanho.height / Screen.devicePixelRatio))
                    y: cartao.cima + (cartao.miolo - height) / 2
                    width: Math.round(m.capaTamanho.width / Screen.devicePixelRatio * reduz)
                    height: Math.round(m.capaTamanho.height / Screen.devicePixelRatio * reduz)
                    modo: Image.PreserveAspectFit
                }
                Rectangle {
                    id: semImagem
                    visible: !m.junto
                    y: cartao.cima + (cartao.miolo - height) / 2
                    width: 55 * m.escala
                    height: width
                    radius: 14
                    color: tons.sobre
                    Kirigami.Icon { id: icone; anchors.centerIn: parent; width: 30 * m.escala; height: width; source: m.icone(m.jog); fallback: "emblem-music-symbolic"; visible: valid }
                    Desenho { anchors.centerIn: parent; visible: !icone.valid; nome: "musica"; cor: tons.destaque; tamanho: 26 * m.escala }
                }
                Textos {
                    id: textosJunto
                    x: m.junto ? capaJunto.width + 16 : semImagem.width + 13
                    y: cartao.cima + (cartao.miolo - alto) / 2
                    width: parent.width - x
                }
            }

            // ---- tempo
            Secao {
                id: tempo
                alto: m.comTempo ? 7 + regua.implicitHeight - 2 + decorrido.implicitHeight : 0
                Posicao {
                    id: regua
                    y: 7
                    width: parent.width
                    height: implicitHeight
                    cores: tons
                    escala: m.escala
                    duracao: m.duracao
                    posicao: m.posicao
                    pode: m.podeBuscar
                    onPedido: (v) => m.buscar(v)
                }
                component Tempo: Text { y: regua.y + regua.height - 2; color: tons.apoio; font.pixelSize: 11.5 * m.escala; font.features: { "tnum": 1 } }
                Tempo { id: decorrido; text: regua.texto(regua.mostrado) }
                Tempo { anchors.right: parent.right; text: "−" + regua.texto(m.duracao - regua.mostrado) }
            }

            // ---- comandos
            Secao {
                id: comandos
                readonly property bool so: !m.temFaixas && !m.temAleatorio && !m.temRepetir     // só tocar e pausar
                alto: 4 + (so ? 36 : 46) * m.escala + 15
              RowLayout {
                y: 4
                width: parent.width
                height: parent.height - 19
                spacing: 0
                Botao {
                    visible: m.temAleatorio && !comandos.so
                    cores: tons; escala: m.escala; glifo: "aleatorio"
                    marcado: m.app !== null && m.app.shuffle === Mpris.ShuffleStatus.On
                    nome: marcado ? "Aleatório ligado" : "Aleatório"
                    onAcionado: m.jog.shuffle = marcado ? Mpris.ShuffleStatus.Off : Mpris.ShuffleStatus.On
                }
                Item { Layout.fillWidth: true }
                Botao {
                    visible: !comandos.so && m.temFaixas
                    cores: tons; escala: m.escala; glifo: "anterior"; tamanho: 23
                    nome: "Anterior"
                    ligado: m.app !== null && m.app.canGoPrevious
                    onAcionado: { m.posicao = 0; m.app.previous() }
                }
                Item { Layout.fillWidth: true }
                Botao {
                    visible: !comandos.so
                    cores: tons; escala: m.escala; cheio: true; tamanho: 23
                    Layout.preferredWidth: 46 * m.escala; Layout.preferredHeight: 46 * m.escala
                    glifo: m.tocando ? "pausar" : "tocar"
                    nome: m.tocando ? "Pausar" : "Reproduzir"
                    ligado: m.podeTocar
                    onAcionado: m.app.togglePlaying()
                }
                Acionavel {                                 // com texto, quando é a única ação
                    id: unico
                    visible: comandos.so
                    cores: tons
                    nome: m.tocando ? "Pausar" : "Reproduzir"
                    ligado: m.podeTocar
                    raio: height / 2
                    opacity: ligado ? 1 : 0.38
                    Layout.preferredWidth: rotuloUnico.width + 48 * m.escala
                    Layout.preferredHeight: 36 * m.escala
                    onAcionado: m.app.togglePlaying()
                    Rectangle { anchors.fill: parent; radius: unico.raio; color: tons.destaque }
                    Rectangle { anchors.fill: parent; radius: unico.raio; color: Qt.rgba(1, 1, 1, 0.14); visible: unico.sobre }
                    Row {
                        id: rotuloUnico
                        anchors.centerIn: parent
                        spacing: 8
                        Desenho { anchors.verticalCenter: parent.verticalCenter; nome: m.tocando ? "pausar" : "tocar"; cor: tons.sobreAcao; tamanho: 16 * m.escala }
                        Text { anchors.verticalCenter: parent.verticalCenter; text: unico.nome; color: tons.sobreAcao; font.pixelSize: 13 * m.escala; font.weight: 600 }
                    }
                }
                Item { Layout.fillWidth: true }
                Botao {
                    visible: !comandos.so && m.temFaixas
                    cores: tons; escala: m.escala; glifo: "proximo"; tamanho: 23
                    nome: "Próximo"
                    ligado: m.app !== null && m.app.canGoNext
                    onAcionado: { m.posicao = 0; m.app.next() }
                }
                Item { Layout.fillWidth: true }
                Botao {
                    id: repetir
                    visible: m.temRepetir && !comandos.so
                    readonly property int modo: m.app ? m.app.loopStatus : 0
                    cores: tons; escala: m.escala; glifo: "repetir"
                    marcado: modo === Mpris.LoopStatus.Playlist || modo === Mpris.LoopStatus.Track
                    nome: modo === Mpris.LoopStatus.Track ? "Repetindo a faixa" : marcado ? "Repetindo a lista" : "Repetir"
                    onAcionado: m.jog.loopStatus = modo === Mpris.LoopStatus.Playlist ? Mpris.LoopStatus.Track : modo === Mpris.LoopStatus.Track ? Mpris.LoopStatus.None : Mpris.LoopStatus.Playlist
                    Text { visible: repetir.modo === Mpris.LoopStatus.Track; anchors.centerIn: parent; text: "1"; color: tons.destaque; font.pixelSize: 9 * m.escala; font.weight: 700 }
                }
            }
            }

            // ---- fonte: só com mais de um tocador
            Secao {
              id: fonteAtual
              alto: m.fontes > 1 ? 38 * m.escala : 0
              Acionavel {
                id: escolher
                anchors.fill: parent
                cores: tons
                nome: "Fonte de mídia: " + m.fonte
                descricao: m.escolhendo ? "Aberta" : "Fechada"
                raio: 11
                onAcionado: m.escolhendo = !m.escolhendo
                Rectangle { anchors.fill: parent; radius: escolher.raio; color: tons.sobre }
                Rectangle { anchors.fill: parent; radius: escolher.raio; color: tons.sobre; visible: escolher.sobre }
                RowLayout {
                    anchors.fill: parent; anchors.leftMargin: 12; anchors.rightMargin: 12
                    spacing: 8
                    Kirigami.Icon { Layout.preferredWidth: 21 * m.escala; Layout.preferredHeight: 21 * m.escala; source: m.icone(m.jog); fallback: "emblem-music-symbolic" }
                    Text { Layout.fillWidth: true; text: m.fonte; textFormat: Text.PlainText; elide: Text.ElideRight; color: tons.texto; font.pixelSize: 13 * m.escala; font.weight: 550 }
                    Desenho { nome: "descer"; cor: tons.texto; tamanho: 16 * m.escala; rotation: m.escolhendo ? 180 : 0 }
                }
            }
            }
            Secao {
              id: listaFontes
              alto: m.escolhendo ? 4 + linhas.count * (46 * m.escala + 2) : 0
              Column {
                y: 4
                width: parent.width
                spacing: 2
                Repeater {
                    id: linhas
                    model: m.modelo
                    delegate: Acionavel {
                        id: linha
                        required property int index
                        required property string identity
                        required property string iconName
                        required property string desktopEntry
                        required property string track
                        required property bool isMultiplexer
                        readonly property bool escolhida: m.modelo !== null && m.modelo.currentIndex === index
                        cores: tons
                        nome: isMultiplexer ? "Escolher automaticamente" : identity + (track !== "" ? ", " + track : "")
                        papel: Accessible.RadioButton
                        Accessible.checked: escolhida
                        raio: 10
                        width: parent ? parent.width : 0
                        height: 46 * m.escala
                        onAcionado: { m.modelo.currentIndex = index; m.escolhendo = false; if (linha.focoVisivel) escolher.forceActiveFocus() }
                        Rectangle { anchors.fill: parent; radius: linha.raio; color: tons.sobre; visible: linha.sobre }
                        RowLayout {
                            anchors.fill: parent; anchors.leftMargin: 9; anchors.rightMargin: 12
                            spacing: 9
                            Kirigami.Icon { Layout.preferredWidth: 21 * m.escala; Layout.preferredHeight: 21 * m.escala; source: m.icone(linha); fallback: "emblem-music-symbolic" }
                            ColumnLayout {
                                Layout.fillWidth: true
                                spacing: 0
                                Text { Layout.fillWidth: true; text: linha.isMultiplexer ? "Escolher automaticamente" : linha.identity; textFormat: Text.PlainText; elide: Text.ElideRight; color: tons.texto; font.pixelSize: 13.5 * m.escala }
                                Text { Layout.fillWidth: true; visible: text !== "" && !linha.isMultiplexer; text: linha.track; textFormat: Text.PlainText; elide: Text.ElideRight; color: tons.apoio; font.pixelSize: 12 * m.escala }
                            }
                            Desenho { visible: linha.escolhida; nome: "certo"; cor: tons.texto; tamanho: 18 * m.escala }
                        }
                    }
                }
            }
            }

            // ---- ações do tocador e velocidade: menus do Plasma
            Secao {
              id: extras
              alto: m.temAcoes || m.temVelocidade ? (m.fontes > 1 ? 4 : 0) + 26 * m.escala : 0
              RowLayout {
                x: -2
                y: parent.height - height
                width: parent.width + 4
                height: 26 * m.escala
                component Rotulo: Acionavel {
                    id: rot
                    property string texto
                    property string glifo
                    property bool fundo: false
                    cores: tons
                    raio: 9
                    Layout.preferredWidth: conteudoRot.width + 16
                    Layout.preferredHeight: 26 * m.escala
                    Rectangle { anchors.fill: parent; radius: rot.raio; color: tons.sobre; visible: rot.fundo || rot.sobre }
                    Row {
                        id: conteudoRot
                        anchors.centerIn: parent
                        spacing: 7
                        Desenho { visible: rot.glifo !== ""; anchors.verticalCenter: parent.verticalCenter; nome: rot.glifo; cor: tons.apoio; tamanho: 17 * m.escala }
                        Text { anchors.verticalCenter: parent.verticalCenter; text: rot.texto; color: rot.fundo || rot.sobre ? tons.texto : tons.apoio; font.pixelSize: 12 * m.escala }
                    }
                }
                Rotulo { id: acoes; visible: m.temAcoes; nome: "Ações do tocador"; texto: nome; glifo: "mais"; papel: Accessible.ButtonMenu; onAcionado: menuAcoes.openRelative() }
                Item { Layout.fillWidth: true }
                Rotulo {
                    id: velocidade
                    visible: m.temVelocidade
                    nome: "Velocidade de reprodução: " + texto
                    texto: m.vezes(m.app ? m.app.playbackRate : 1)
                    fundo: true
                    papel: Accessible.ButtonMenu
                    onAcionado: menuVelocidade.openRelative()
                    PC3.ToolTip { text: "Velocidade de reprodução"; visible: velocidade.sobre; delay: 700 }
                }
            }
            }
        }
    }
    // o ícone que o Plasma achou; quando ele só tem o genérico, o de mesmo nome do aplicativo
    function icone(t) { return !t ? "" : t.iconName && t.iconName !== "emblem-music-symbolic" ? t.iconName : t.desktopEntry || t.iconName }
    function vezes(v) { return String(Math.round(v * 100) / 100).replace(".", ",") + "×" }

    PlasmaExtras.Menu {
        id: menuAcoes
        visualParent: acoes
        placement: PlasmaExtras.Menu.BottomPosedLeftAlignedPopup
        PlasmaExtras.MenuItem { text: "Abrir tocador"; icon: "go-up-symbolic"; visible: m.app !== null && m.app.canRaise; onClicked: m.app.raise() }
        PlasmaExtras.MenuItem { text: "Parar"; icon: "media-playback-stop"; visible: m.comanda && m.app.canStop; onClicked: m.app.stop() }
        PlasmaExtras.MenuItem { text: "Encerrar tocador"; icon: "application-exit"; visible: m.app !== null && m.app.canQuit; onClicked: m.app.quit() }
    }
    PlasmaExtras.Menu {
        id: menuVelocidade
        visualParent: velocidade
        placement: PlasmaExtras.Menu.BottomPosedRightAlignedPopup
    }
    Instantiator {
        model: {
            if (!m.app || !m.temVelocidade) return []
            const l = [0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2].filter((v) => v >= m.app.minimumPlaybackRate && v <= m.app.maximumPlaybackRate)
            if (l.indexOf(m.app.playbackRate) < 0) l.push(m.app.playbackRate)
            return l.sort((a, b) => a - b)
        }
        delegate: PlasmaExtras.MenuItem {
            required property real modelData
            text: m.vezes(modelData) + (modelData === 1 ? " (normal)" : "")
            checkable: true
            checked: m.app !== null && m.app.playbackRate === modelData
            onClicked: m.jog.rate = modelData
        }
        onObjectAdded: (i, o) => menuVelocidade.addMenuItem(o)
        onObjectRemoved: (i, o) => menuVelocidade.removeMenuItem(o)
    }
}
