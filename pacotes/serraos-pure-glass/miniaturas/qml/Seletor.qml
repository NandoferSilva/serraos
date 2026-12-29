// SerraOS — miniaturas da Dock: o seletor. O modelo é o do próprio gerenciador de
// tarefas; ativar, fechar e o menu são pedidos feitos a ele, pela posição no modelo.
import QtQuick
import QtQuick.Window
import QtQml.Models
import org.kde.plasma.components as PlasmaComponents
import org.serraos.painel

Item {
    id: raiz
    property Item delegado                   // o Loader nativo: grupo, janelas, título, estado
    property Cores cores
    property var midia: null                 // só quando alguma janela do grupo tem comandos certos
    property var realce                      // a espiada (Realce)
    property var diario
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    property int sobraBaixo: 52
    property int sobraLado: 40
    readonly property int sobraCima: 20

    readonly property Item tarefa: delegado ? delegado.parentTask : null
    readonly property var gerente: tarefa ? tarefa.tasksRoot : null
    readonly property var modelo: gerente ? gerente.tasksModel : null
    readonly property bool grupo: delegado ? delegado.isGroup : false
    readonly property int quantas: grupo ? filhos.count : 1
    property int escolhida: -1
    property string parte: ""                // o controle escolhido pelo teclado, dentro da janela escolhida

    readonly property real margem: 6 * escala
    // com controles, o grupo todo usa a forma larga, para títulos e imagens ficarem alinhados. Se ela não couber na tela, vale
    // a estreita, com os mesmos controles
    readonly property bool larga: alturaDosControles > 0 && quantas * 290 * escala + (quantas - 1) * 3 * escala + 2 * margem <= larguraMaxima
    readonly property real larguraDaMiniatura: (larga ? 290 : 213) * escala
    // com controles em uma janela, todas guardam a linha deles; as imagens ficam alinhadas pelo alto
    readonly property var vinculos: midia ? Array.from(delegado.windows).map(j => midia.doProcesso(midia.pidDe(j))) : []
    // uma sessão conta pelo que deixa fazer. Depois de contar, conta até o seletor fechar: um tocador que troca de faixa pode
    // ficar um instante sem ações, e a janela não deve mudar de tamanho sob o ponteiro
    property var contadas: []
    function comAcoes(s) {
        if (!s) return false
        if (!(s.canPlay || s.canPause || s.canGoPrevious || s.canGoNext)) return contadas.indexOf(s) >= 0
        if (contadas.indexOf(s) < 0) contadas.push(s)
        return true
    }
    readonly property real alturaDosControles: (vinculos.some(v => comAcoes(v.sessao) || v.fluxos.length > 0) ? 40 : 0) * escala
    readonly property real alturaDaMiniatura: (larga ? 197 : 162) * escala + alturaDosControles
    readonly property real larguraTotal: quantas * larguraDaMiniatura + (quantas - 1) * 3 * escala
    readonly property real larguraMaxima: Screen.width - 24
    // a janela inteira, com a folga do estilo (4 px de cada lado), tem de caber na tela, ou o KWin a empurra de lado
    readonly property int lado: Math.max(0, Math.min(sobraLado, Math.floor((Screen.width - 8 - Math.min(larguraMaxima, larguraTotal + 2 * margem)) / 2)))
    readonly property bool sobra: larguraTotal + 2 * margem > larguraMaxima
    readonly property rect cartao: Qt.rect(cartaoItem.x, cartaoItem.y, cartaoItem.width, cartaoItem.height)

    implicitWidth: Math.ceil(Math.min(larguraMaxima, larguraTotal + 2 * margem)) + 2 * lado
    implicitHeight: Math.ceil(alturaDaMiniatura + 2 * margem + (sobra ? 8 * escala : 0)) + sobraCima + sobraBaixo

    // ---- a espiada: com o ponteiro na imagem, só aquela janela fica à vista. É a preferência do próprio gerenciador de
    // tarefas ("Destacar janelas"). Botões, volume, × e o ícone da Dock não a começam. Depois de uma tecla, do menu, de
    // ativar ou de fechar, ela só volta quando o ponteiro andar de novo: a imagem que veio parar embaixo dele não conta
    readonly property bool espia: !!gerente && !!gerente.plasmoid && gerente.plasmoid.configuration.highlightWindows === true
    readonly property bool naTela: Window.window !== null && Window.window.visible
    property string apontada: ""
    property bool contida: false
    property var partida: null               // onde o ponteiro estava quando a espiada foi contida
    function apontar(j, sim) {
        if (sim) apontada = j
        else if (apontada === j) apontada = ""
    }
    function perder(j) {                     // a janela fechou, ou outra tomou o lugar dela
        if (j === "" || apontada !== j) return
        apontada = ""
        conter()
    }
    function andou(p) {
        if (!contida) return
        if (!partida) partida = Qt.point(p.x, p.y)
        else if (Math.abs(p.x - partida.x) + Math.abs(p.y - partida.y) >= 6) contida = false
    }
    function conter() { partida = null; contida = true }
    onNaTelaChanged: { fecharVolume(); if (naTela) conter(); else contadas = [] }    // aberto pelo teclado com o mouse parado ali: também espera ele andar
    onWidthChanged: partida = null           // a janela do seletor mudou de lugar sob o ponteiro: isso não é andar
    readonly property string aVer: espia && naTela && !contida && volumeEm === null ? apontada : ""
    onAVerChanged: if (realce) realce.mostrar(aVer)
    Component.onDestruction: if (realce) realce.largar()

    // ---- o volume, sob demanda: uma coluna por vez, sobre a imagem da janela a que o som pertence. Com ela aberta não há
    // espiada, e o primeiro clique fora só a recolhe. Se o som ou a janela some, ela fecha
    property Item volumeEm: null
    onVolumeEmChanged: if (!volumeEm) {      // também quando a miniatura deixa de existir com a coluna aberta
        console.info(diario, "serraos-miniaturas: volume: fechado")
        Qt.callLater(raiz.conferirFoco)
    }
    function abrirVolume(m, peloTeclado) {
        if (!m || !m.comSom) return
        volumeEm = m
        conter()
        if (peloTeclado) { parte = "vol"; console.info(diario, "serraos-miniaturas: foco:", escolhida, parte) }
        console.info(diario, "serraos-miniaturas: volume:", m.janela)
    }
    function fecharVolume() {
        const m = volumeEm
        if (!m && parte !== "vol" && parte !== "mudo") return
        volumeEm = null
        conter()
        if (parte === "vol" || parte === "mudo") { parte = m && m.comSom ? "som" : ""; console.info(diario, "serraos-miniaturas: foco:", escolhida, parte) }
    }
    function alternarVolume(m) { volumeEm === m ? fecharVolume() : abrirVolume(m, false) }
    function rodarSom(m, angulo) {
        if (volumeEm !== m) { fecharVolume(); abrirVolume(m, false) }
        if (volumeEm === m) m.comando.rodar(angulo)
    }
    function noAltoFalante(x, y) {           // o ponto, no seletor, cai no alto-falante de alguma janela?
        for (let i = 0; i < quantas; ++i) {
            const m = miniatura(i)
            if (m) { const p = raiz.mapToItem(m, x, y); if (m.noSom(p.x, p.y)) return true }
        }
        return false
    }

    // ---- ações, todas do gerenciador de tarefas do Plasma
    function indice(i) { return grupo ? modelo.makeModelIndex(delegado.rootIndex.row, i) : delegado.rootIndex }
    function ativar(i) {
        const t = tarefa
        modelo.requestActivate(indice(i))
        conter()
        t.hideImmediately()
    }
    function fechar(i) {
        conter()
        modelo.requestClose(indice(i))
    }
    function menu(i) { conter(); gerente.createContextMenu(tarefa, indice(i)).show() }

    function irPara(i) {
        fecharVolume()
        escolhida = Math.max(0, Math.min(quantas - 1, i))
        parte = ""
        lista.positionViewAtIndex(escolhida, ListView.Contain)
        return true
    }
    function mover(n) { return irPara(escolhida < 0 ? (n > 0 ? 0 : quantas - 1) : escolhida + n) }
    function ativarEscolhida() {
        if (escolhida < 0 || escolhida >= quantas) return false
        if (parte === "som") {
            const m = miniatura(escolhida)
            volumeEm === m ? fecharVolume() : abrirVolume(m, true)
            return true
        }
        if (parte !== "") return miniatura(escolhida).acionar(parte)
        ativar(escolhida)
        return true
    }
    function miniatura(i) { return grupo ? lista.itemAtIndex(i) : unica.item }
    // Tab: janela, controles dela se houver, próxima janela. Passando do fim, o Tab segue para a Dock
    function percorrer(n) {
        const l = []
        for (let i = 0; i < quantas; ++i) { l.push([i, ""]); const m = miniatura(i); for (const p of m ? m.partes : []) l.push([i, p]) }
        const agora = l.findIndex(x => x[0] === escolhida && x[1] === parte)
        const k = agora < 0 ? (n > 0 ? 0 : l.length - 1) : agora + n
        if (k < 0 || k >= l.length) {        // o foco segue pela Dock: o seletor não fica aberto para trás
            const t = tarefa
            escolhida = -1
            parte = ""
            t.hideImmediately()
            return false
        }
        const ficaNoVolume = volumeEm !== null && miniatura(l[k][0]) === volumeEm && ["som", "vol", "mudo"].indexOf(l[k][1]) >= 0
        if (ficaNoVolume) parte = l[k][1]
        else { irPara(l[k][0]); parte = l[k][1] }
        console.info(diario, "serraos-miniaturas: foco:", escolhida, parte)
        return true
    }
    // o vínculo se perdeu (abriu outra janela, a sessão acabou): o foco volta à janela, nunca a um botão que sumiu
    onVinculosChanged: Qt.callLater(raiz.conferirFoco)
    function conferirFoco() {
        if (parte === "") return
        const m = miniatura(escolhida)
        if (!m || m.partes.indexOf(parte) < 0) { parte = ""; console.info(diario, "serraos-miniaturas: foco:", escolhida, parte) }
    }
    onQuantasChanged: { parte = ""; if (escolhida >= quantas) escolhida = quantas - 1 }

    Item {
        id: cartaoItem
        x: Math.round((parent.width - width) / 2)
        y: parent.height - raiz.sobraBaixo - height
        width: raiz.implicitWidth - 2 * raiz.lado
        height: raiz.implicitHeight - raiz.sobraCima - raiz.sobraBaixo

        Material {
            anchors.fill: parent
            raio: 20 * raiz.escala
            cores: raiz.cores
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
        }
        DelegateModel {
            id: filhos
            model: raiz.grupo ? raiz.modelo : null
            rootIndex: raiz.grupo ? raiz.delegado.rootIndex : undefined
            delegate: Miniatura {
                id: filha
                required property int index
                required property var model
                cores: raiz.cores
                escala: raiz.escala
                completo: model.display || ""
                aplicativo: raiz.delegado.appName
                icone: model.decoration
                janela: model.WinIdList && model.WinIdList.length > 0 ? String(model.WinIdList[0]) : ""
                pronta: model.IsMapped !== false
                minimizada: model.IsMinimized === true
                escolhida: raiz.escolhida === index && raiz.parte === ""
                parteEscolhida: raiz.escolhida === index ? raiz.parte : ""
                midia: raiz.midia
                altura: raiz.alturaDaMiniatura
                larga: raiz.larga
                onAtivada: raiz.ativar(index)
                onFechada: raiz.fechar(index)
                volumeAberto: raiz.volumeEm === filha
                onVolumePedido: raiz.alternarVolume(filha)
                onRodada: (a) => raiz.rodarSom(filha, a)
                onMenuPedido: raiz.menu(index)
                onApontada: (sim) => raiz.apontar(janela, sim)
                onMoveu: (p) => raiz.andou(p)
                onJanelaChanged: { raiz.perder(raiz.apontada); if (volumeAberto) raiz.fecharVolume() }
                onComSomChanged: if (!comSom && volumeAberto) raiz.fecharVolume()
                Component.onDestruction: raiz.perder(janela)
            }
        }
        ListView {
            id: lista
            visible: raiz.grupo
            x: raiz.margem
            y: raiz.margem
            width: parent.width - 2 * raiz.margem
            height: raiz.alturaDaMiniatura
            orientation: ListView.Horizontal
            spacing: 3 * raiz.escala
            clip: raiz.sobra
            interactive: raiz.sobra
            boundsBehavior: Flickable.StopAtBounds
            model: filhos
            Component.onCompleted: if (raiz.sobra && raiz.tarefa.model.IsActive) {
                positionViewAtIndex(raiz.modelo.activeTask.row, ListView.Center)      // a janela ativa à vista, como no nativo
            }
            PlasmaComponents.ScrollBar.horizontal: PlasmaComponents.ScrollBar {
                parent: cartaoItem
                x: lista.x + 14
                width: lista.width - 28
                y: cartaoItem.height - height - 1
                visible: raiz.sobra
            }
            WheelHandler {
                enabled: raiz.sobra
                acceptedDevices: PointerDevice.Mouse | PointerDevice.TouchPad
                onWheel: (e) => {
                    const d = e.angleDelta.y || e.angleDelta.x
                    lista.contentX = Math.max(0, Math.min(lista.contentWidth - lista.width, lista.contentX - d))
                }
            }
        }
        Loader {
            id: unica
            active: !raiz.grupo && raiz.delegado !== null
            x: raiz.margem
            y: raiz.margem
            sourceComponent: Miniatura {
                id: so
                cores: raiz.cores
                escala: raiz.escala
                completo: raiz.delegado.display
                aplicativo: raiz.delegado.appName
                icone: raiz.delegado.icon
                janela: raiz.delegado.windows.length > 0 ? String(raiz.delegado.windows[0]) : ""
                pronta: raiz.delegado.isReadyForPainting
                minimizada: raiz.delegado.isMinimized
                escolhida: raiz.escolhida === 0 && raiz.parte === ""
                parteEscolhida: raiz.escolhida === 0 ? raiz.parte : ""
                midia: raiz.midia
                altura: raiz.alturaDaMiniatura
                larga: raiz.larga
                onAtivada: raiz.ativar(0)
                onFechada: raiz.fechar(0)
                volumeAberto: raiz.volumeEm === so
                onVolumePedido: raiz.alternarVolume(so)
                onRodada: (a) => raiz.rodarSom(so, a)
                onMenuPedido: raiz.menu(0)
                onApontada: (sim) => raiz.apontar(janela, sim)
                onMoveu: (p) => raiz.andou(p)
                onJanelaChanged: { raiz.perder(raiz.apontada); if (volumeAberto) raiz.fecharVolume() }
                onComSomChanged: if (!comSom && volumeAberto) raiz.fecharVolume()
                Component.onDestruction: raiz.perder(janela)
            }
        }
    }
    MouseArea {                              // com a coluna aberta: o clique fora dela só a recolhe
        anchors.fill: parent
        visible: raiz.volumeEm !== null
        hoverEnabled: true
        acceptedButtons: Qt.AllButtons
        onPressed: (m) => { if (raiz.noAltoFalante(m.x, m.y)) m.accepted = false; else raiz.fecharVolume() }
        onWheel: (w) => { w.accepted = false; if (!raiz.noAltoFalante(w.x, w.y)) raiz.fecharVolume() }
    }
    Volume {
        id: coluna
        visible: raiz.volumeEm !== null
        cores: raiz.cores
        escala: raiz.escala
        de: raiz.volumeEm ? raiz.volumeEm.comando : null
        escolhida: raiz.parte
        readonly property Item m: raiz.volumeEm
        readonly property real xDaMiniatura: !m ? 0 : raiz.grupo ? lista.x + m.x - lista.contentX : unica.x
        // 4 px para dentro da imagem, à direita e embaixo. Na forma estreita ela sobe sobre o título: o curso não encolhe
        x: m ? Math.round(cartaoItem.x + Math.max(raiz.margem, Math.min(cartaoItem.width - raiz.margem - width, xDaMiniatura + 9 * escala + m.imagemL - 4 * escala - width))) : 0
        y: m ? Math.round(cartaoItem.y + raiz.margem + 38 * escala + m.imagemA - 4 * escala - height) : 0
    }
}
