// SerraOS — Pure Glass 0.6 · r6: lançador como primeiro elemento da Dock (SVG aprovado da r2).
// Declara-se "lançador de aplicativos" (org.kde.plasma.launchermenu): o Plasma o aciona pela
// tecla Super sozinha, como antes fazia com o símbolo do topo. Um acionamento por gesto.
// Também desenha o vidro da Dock pela preferência do usuário: o contêiner da Dock
// passa a "sem fundo" e este miniaplicativo põe, atrás dos ícones, um retângulo de raio 20 com
// o preenchimento do nível escolhido e pede ao KWin o desfoque só nessa área.
import QtQuick
import QtQuick.Layouts
import QtQuick.Shapes
import QtQuick.Window
import QtQml
import org.kde.ksvg as KSvg
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.kde.plasma.workspace.dbus as DBus
import org.serraos.topo
import org.serraos.miniaturas

PlasmoidItem {
    id: raiz

    preferredRepresentation: fullRepresentation
    toolTipMainText: "Central de Aplicativos"
    toolTipSubText: "Clique ou tecla Super"

    Plasmoid.icon: "serraos-aplicativos"
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    Plasmoid.onActivated: raiz.alternar()

    readonly property real escala: Math.max(1, Kirigami.Theme.defaultFont.pointSize / 10)
    // referência QHD: ícones de 44 px a cada 60 px
    Layout.minimumWidth: 60
    Layout.preferredWidth: 60
    Layout.maximumWidth: 60
    Layout.fillHeight: true

    function alternar() {
        DBus.SessionBus.asyncCall({
            "service": "org.serraos.Central",
            "path": "/Central",
            "iface": "org.serraos.Central",
            "member": "Alternar"
        })
    }

    MouseArea {
        id: area
        anchors.fill: parent
        activeFocusOnTab: true
        hoverEnabled: true
        onClicked: Plasmoid.activated()
        Keys.onPressed: (e) => {
            if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) {
                Plasmoid.activated()
                e.accepted = true
            }
        }
        Accessible.name: "Central de Aplicativos"
        Accessible.role: Accessible.Button
        Accessible.onPressAction: Plasmoid.activated()

        Rectangle {
            anchors.centerIn: parent
            width: 60
            height: Math.min(parent.height, 60)
            radius: 14
            color: Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.10)
            visible: area.containsMouse
        }
        // r7: sem arredondar para os tamanhos-padrão de ícone (o Kirigami.Icon, por padrão,
        // levava 44 → 32 px); a célula e a área de clique têm 60 px.
        Kirigami.Icon {
            anchors.centerIn: parent
            width: 44
            height: 44
            roundToIconSize: false
            source: Plasmoid.icon
            active: area.containsMouse
        }
    }

    // ---- vidro da Dock ----
    readonly property bool escuro: Kirigami.ColorUtils.brightnessForColor(Kirigami.Theme.backgroundColor) === Kirigami.ColorUtils.Dark
    readonly property bool encostada: (Plasmoid.containmentDisplayHints & PlasmaCore.Types.ContainmentPrefersOpaqueBackground) !== 0
    // os mesmos níveis da Central (claro 0/24/38/44 %, escuro 0/24/32/40 %)
    readonly property var tabela: ({ claro: { off: 0, low: 24, medium: 38, high: 44 },
                                     escuro: { off: 0, low: 24, medium: 32, high: 40 } })
    readonly property real transparencia: (tabela[escuro ? "escuro" : "claro"][Vidro.nivel] || 0) / 100
    readonly property bool comVidro: Vidro.desfoque && transparencia > 0 && !encostada

    property Item conteiner: null
    property Item fundoDock: null
    // O item do contêiner (o painel da Dock) só fica acima do miniaplicativo depois que o
    // Plasma o encaixa no layout, então a busca se repete até achar (no máximo ~10 s).
    function acharConteiner() {
        let p = raiz.parent
        let profundidade = 0
        while (p) {
            if (p.plasmoid && p.plasmoid.isContainment) {
                conteiner = p
                console.warn("serraos-topo: vidro da Dock no contêiner", p, "a", profundidade, "níveis")
                return true
            }
            p = p.parent
            ++profundidade
        }
        return false
    }
    Timer {
        id: procurar
        interval: 250
        repeat: true
        property int tentativas: 0
        onTriggered: {
            if (raiz.acharConteiner() || ++tentativas > 40) {
                stop()
                if (!raiz.conteiner) {
                    console.warn("serraos-topo: contêiner da Dock não encontrado; a Dock fica com o fundo nativo")
                }
            }
        }
    }
    onParentChanged: if (!conteiner) procurar.restart()
    Component {
        id: fundoComponente
        MaterialDock {
            z: -1000
            anchors.fill: parent
            escuro: raiz.escuro
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
            encostada: raiz.encostada
        }
    }
    // r10: foco do teclado na Dock (Meta+Alt+P e Tab). A linha que o Plasma desenha no alto se
    // confunde com o fio de luz do vidro; um anel em volta do item segue o mesmo foco. Só com o
    // painel ativo pelo teclado: clique e ponteiro não mostram anel.
    Component {
        id: anelComponente
        Shape {
            id: anel
            readonly property Item alvo: {
                const j = raiz.conteiner ? raiz.conteiner.Window.window : null
                let i = j && j.active ? j.activeFocusItem : null
                for (let p = i; p; p = p.parent) {
                    if (p === raiz.conteiner) {
                        return i === raiz.conteiner ? null : i
                    }
                }
                return null
            }
            readonly property point canto: alvo ? (raiz.conteiner.width, alvo.x, alvo.mapToItem(raiz.conteiner, 0, 0)) : Qt.point(0, 0)
            z: -1   // sobre o vidro e sob os itens: ícone e indicador ficam por cima do anel
            visible: alvo !== null && alvo.width < 120
            x: canto.x + 3
            y: 4
            width: alvo ? alvo.width - 6 : 0
            height: raiz.conteiner ? raiz.conteiner.height - 8 : 0
            // r11: onde há indicador embaixo, o anel abre para ele (o traço e a cápsula do grupo
            // têm a mesma cor do anel e se fundiam com a linha de baixo)
            readonly property bool comIndicador: {
                const m = alvo && ("tasksRoot" in alvo) ? alvo.model : null
                return !!m && m.IsWindow === true
            }
            readonly property real vao: comIndicador ? 14 : 0   // metade da abertura
            preferredRendererType: Shape.CurveRenderer
            ShapePath {
                strokeWidth: 2
                strokeColor: raiz.escuro ? "#82BAFF" : "#343E16"
                fillColor: "transparent"
                capStyle: ShapePath.RoundCap
                startX: anel.width / 2 + anel.vao
                startY: anel.height - 1
                PathLine { x: anel.width - 14; y: anel.height - 1 }
                PathArc { x: anel.width - 1; y: anel.height - 14; radiusX: 13; radiusY: 13; direction: PathArc.Counterclockwise }
                PathLine { x: anel.width - 1; y: 14 }
                PathArc { x: anel.width - 14; y: 1; radiusX: 13; radiusY: 13; direction: PathArc.Counterclockwise }
                PathLine { x: 14; y: 1 }
                PathArc { x: 1; y: 14; radiusX: 13; radiusY: 13; direction: PathArc.Counterclockwise }
                PathLine { x: 1; y: anel.height - 14 }
                PathArc { x: 14; y: anel.height - 1; radiusX: 13; radiusY: 13; direction: PathArc.Counterclockwise }
                PathLine { x: anel.width / 2 - anel.vao; y: anel.height - 1 }
            }
        }
    }
    property Item anelFoco: null

    // ---- r11: janelas agrupadas ----
    // O gerenciador de tarefas é o do Plasma, sem alteração. Aqui só se escolhe, no próprio item
    // nativo do "+", qual desenho do estilo SerraOS ele mostra, e o Esc fecha o seletor aberto.
    property Item listaTarefas: null
    readonly property var tarefas: {
        const l = []
        for (const f of listaTarefas ? listaTarefas.children : []) {
            if (("tasksRoot" in f) && ("model" in f)) l.push(f)
        }
        return l
    }
    function acharTarefas(item, nivel) {
        if (!item || nivel > 16) {
            return null
        }
        if (("animationsRunning" in item) && ("animating" in item)) {
            return item
        }
        for (const f of item.children) {
            const r = acharTarefas(f, nivel + 1)
            if (r) return r
        }
        return null
    }
    Timer {
        property int tentativas: 0
        interval: 500
        repeat: true
        running: raiz.conteiner !== null && raiz.listaTarefas === null && tentativas < 60
        onTriggered: {
            ++tentativas
            raiz.listaTarefas = raiz.acharTarefas(raiz.conteiner, 0)
            if (raiz.listaTarefas) {
                tentativas = 0
                console.info("serraos-topo: tarefas encontradas:", raiz.tarefas.length)
            }
        }
    }
    // os desenhos extras só existem nos estilos serraos-dock-*; com outro estilo, o "+" fica o nativo
    KSvg.Svg {
        id: estiloTarefas
        imagePath: "widgets/tasks"
        property bool comEstados: false
        function conferir() {
            comEstados = hasElement("group-expander-ativo") && hasElement("group-expander-atencao")
        }
        onRepaintNeeded: conferir()
        Component.onCompleted: conferir()
    }
    component MarcaGrupo: QtObject {
        id: marca
        required property var modelData
        readonly property Item tarefa: modelData
        readonly property string elemento: {
            const m = tarefa ? tarefa.model : null
            if (!estiloTarefas.comEstados || !m || !m.IsGroupParent) return ""
            const s = tarefa.smartLauncherItem
            if (m.IsDemandingAttention || (s && s.urgent)) return "group-expander-atencao"
            if (!m.IsActive) return ""
            return "group-expander-ativo"
        }
        // o item nativo do "+" (um SvgItem de widgets/tasks, filho direto da tarefa)
        readonly property var setas: {
            const l = []
            for (const f of tarefa ? tarefa.children : []) {
                if (("elementId" in f) && ("naturalSize" in f)) l.push(f)
            }
            return l
        }
        // Escrita direta, e não um Binding que restaura ao sair: quando a lista de tarefas muda,
        // as marcas são refeitas, e a restauração da marca antiga chegava depois da marca nova.
        // A Dock fica sempre embaixo; o nome nativo é o da borda de baixo.
        function aplicar() {
            for (const s of setas) {
                if (s) s.elementId = elemento || "group-expander-bottom"
            }
        }
        // depois de o Plasma terminar de criar o item (ele define o próprio elementId ao nascer)
        onElementoChanged: Qt.callLater(aplicar)
        onSetasChanged: Qt.callLater(aplicar)
        Component.onCompleted: Qt.callLater(aplicar)
    }
    Instantiator {
        model: raiz.tarefas
        delegate: MarcaGrupo {}
    }
    // ---- 0.7.3: as miniaturas das janelas, com o desenho do SerraOS
    Miniaturas {
        id: miniaturas
        tarefas: raiz.tarefas
        conteiner: raiz.listaTarefas ? raiz.conteiner : null
        escuro: raiz.escuro
        comVidro: Vidro.desfoque && raiz.tabela[raiz.escuro ? "escuro" : "claro"][Vidro.nivel] > 0
        transparencia: raiz.transparencia
        escala: raiz.escala
    }
    // ---- 0.7.12: o progresso das tarefas, com o desenho do SerraOS
    Loader {
        id: progresso
        source: Qt.resolvedUrl("Progresso.qml")
        onStatusChanged: if (status === Loader.Error) console.warn("serraos-mare: sem o módulo do SerraOS: o progresso da Dock continua o do Plasma")
        Binding { target: progresso.item; property: "tarefas"; value: raiz.tarefas; when: progresso.item !== null }
        Binding { target: progresso.item; property: "escuro"; value: raiz.escuro; when: progresso.item !== null }
    }
    // Esc com o seletor aberto por clique ou Enter: fecha o seletor pelo método público da
    // própria tarefa e mantém o foco nela. Sem seletor aberto, o Esc segue para o Plasma.
    function fecharSeletor() {
        if (miniaturas.recolherVolume()) return true      // com a coluna do volume aberta, o primeiro Esc só a recolhe
        for (const t of tarefas) {
            if (t.toolTipOpen && t.tasksRoot && t.tasksRoot.toolTipOpenedByClick === t) {
                t.hideImmediately()
                console.info("serraos-topo: Esc fechou o seletor de", t.model ? t.model.AppName : "?")
                return true
            }
        }
        return false
    }
    // ---- 0.7.5: o vidro quando uma janela encosta na Dock e sai
    // O painel do Plasma desce e sobe alguns pixels nessa hora, e a cada passo dessa animação, e mais
    // uma vez no fim, refaz a própria máscara (PanelView::updateMask), que apaga o desfoque. A Dock
    // ficava transparente até a conferência de 1,5 s. Nos passos, ele avisa a área livre da tela logo
    // depois de apagar: o pedido volta ali mesmo. No fim não há aviso, e quem responde é a própria
    // animação (Ajustes.seguirAnimacao). Se um dia ela não for achada, o pedido volta uma volta do
    // laço depois do último passo de "floatingness".
    property Item painelNativo: null
    function desfocar() {
        if (!conteiner) {
            return
        }
        const p = conteiner.mapToItem(null, 0, 0)
        Ajustes.desfoque(conteiner, Qt.rect(p.x, p.y, conteiner.width, conteiner.height), 20, comVidro)
    }
    Connections {
        target: raiz.painelNativo
        ignoreUnknownSignals: true
        function onFloatingnessChanged() { Qt.callLater(raiz.desfocar) }
        function onFloatingnessTargetChanged() { fimDaAnimacao.restart() }
    }
    Connections {
        target: Plasmoid.containment ? Plasmoid.containment.corona : null
        ignoreUnknownSignals: true
        function onAvailableScreenRegionChanged() {
            if (raiz.painelNativo) Ajustes.seguirAnimacao(raiz.painelNativo)
            if (raiz.comVidro) raiz.desfocar()
        }
    }
    Timer {
        // a janela que encosta e sai antes do primeiro passo: a animação termina sem mudar o valor
        id: fimDaAnimacao
        interval: (raiz.painelNativo ? raiz.painelNativo.floatingnessAnimationDuration || 0 : 0) + 40
        onTriggered: raiz.desfocar()
    }
    function aplicarVidro() {
        if (!conteiner) {
            return
        }
        const c = Plasmoid.containment
        if (c && c.backgroundHints !== PlasmaCore.Types.NoBackground) c.backgroundHints = PlasmaCore.Types.NoBackground
        if (!fundoDock) {
            fundoDock = fundoComponente.createObject(conteiner)
        }
        if (!anelFoco) {
            anelFoco = anelComponente.createObject(conteiner)
        }
        Ajustes.aoApertarEsc(conteiner, raiz.fecharSeletor)
        if (!painelNativo) {
            for (let i = conteiner; i && !painelNativo; i = i.parent) {
                if (("floatingness" in i) && ("floatingnessTarget" in i)) painelNativo = i
            }
        }
        desfocar()
        const p = conteiner.mapToItem(null, 0, 0)
        const j = conteiner.Window.window
        console.info("serraos-topo: dock · nível", Vidro.nivel, "· transparência", transparencia,
                     "· desfoque", Vidro.desfoque, "· vidro", comVidro, "· região", p.x, p.y, conteiner.width, conteiner.height,
                     "· janela", j ? j.width + "×" + j.height : "?", "· fundo nativo", c ? c.backgroundHints : "?", "· painel", painelNativo !== null, c && c.corona ? "corona" : "sem corona")
    }
    Timer {
        id: reaplicar
        interval: 50
        onTriggered: raiz.aplicarVidro()
    }
    // o próprio painel do Plasma refaz a região dele quando o efeito volta: confere depois
    Timer {
        id: conferirDepois
        interval: 1500
        onTriggered: raiz.aplicarVidro()
    }
    onComVidroChanged: { desfocar(); reaplicar.restart(); conferirDepois.restart() }
    onConteinerChanged: reaplicar.restart()
    Connections {
        target: Vidro
        function onMudou() { reaplicar.restart() }
    }
    Connections {
        target: raiz.conteiner
        ignoreUnknownSignals: true
        function onWidthChanged() { reaplicar.restart() }
        function onHeightChanged() { reaplicar.restart() }
        function onXChanged() { reaplicar.restart() }
        function onYChanged() { reaplicar.restart() }
    }
    Component.onCompleted: {
        if (!acharConteiner()) {
            procurar.start()
        }
        reaplicar.restart()
    }
}
