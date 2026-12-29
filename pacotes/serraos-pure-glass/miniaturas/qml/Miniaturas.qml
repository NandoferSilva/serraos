// SerraOS — miniaturas da Dock. O gerenciador de tarefas é o do Plasma, sem cópia e sem alteração de
// arquivo: ele continua decidindo quando abrir e fechar, e é dono do modelo, das imagens e das ações.
//
// O PONTO DE INTEGRAÇÃO: o Plasma mostra as miniaturas num Loader (ToolTipDelegate.qml, um só para todas as
// tarefas com janela). Aqui se troca o "sourceComponent" desse Loader pelo nosso desenho, com um Binding que
// devolve o original quando sai. São nomes internos do applet, conferidos antes de usar: se algum faltar numa
// versão nova do Plasma, nada é trocado e o seletor nativo continua.
//
// Há um desenho só: o do SerraOS. Os controles de mídia aparecem embaixo da janela que os recebe com certeza
// (Midia.qml); sem essa certeza, a miniatura fica compacta, sem comandos. O seletor nativo completo só volta se faltar
// uma peça de que este desenho depende.
import QtQuick
import QtQuick.Window
import org.serraos.painel

Item {
    id: raiz
    visible: false

    property var tarefas: []                // os itens de tarefa da Dock (nativos)
    property Item conteiner                 // a janela da Dock, para as teclas
    property bool escuro: false
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    readonly property bool valendo: delegado !== null && !moldura.incompativel

    // ---------------------------------------------------------------- o Loader nativo
    property Item delegado: null
    readonly property Item achado: {
        for (const t of tarefas) {
            if (t && t.model && t.model.IsWindow && t.mainItem) return t.mainItem
        }
        return null
    }
    onAchadoChanged: if (!delegado) Qt.callLater(adotar)
    function adotar() {
        const d = achado
        if (delegado || !d) return
        for (const p of ["sourceComponent", "asynchronous", "parentTask", "rootIndex", "windows", "isGroup", "display",
                         "appName", "icon", "isMinimized", "isReadyForPainting", "blockingUpdates"]) {
            if (!(p in d)) {
                console.warn("serraos-miniaturas: o seletor deste Plasma não tem", p, "- fica o nativo")
                return
            }
        }
        delegado = d
        console.info(categoria, "serraos-miniaturas: seletor encontrado")
    }
    Loader {
        id: mediador      // e não "midia": dentro de Seletor, esse nome é o da propriedade dele
        active: raiz.delegado !== null
        source: "Midia.qml"
        onStatusChanged: if (status === Loader.Error) console.warn("serraos-miniaturas: sem os módulos de mídia deste Plasma: as miniaturas ficam sem comandos")
        Binding { target: mediador.item; property: "gerente"; value: raiz.delegado && raiz.delegado.parentTask ? raiz.delegado.parentTask.tasksRoot : raiz.gerenteDaDock; when: mediador.item !== null }
    }
    readonly property var gerenteDaDock: { for (const t of tarefas) if (t && t.tasksRoot) return t.tasksRoot; return null }
    readonly property string situacao: mediador.item && mediador.item.pronto && delegado ? mediador.item.situacao(delegado) : "nenhuma"
    onSituacaoChanged: console.info(categoria, "serraos-miniaturas: mídia:", situacao)

    Binding {
        target: raiz.delegado
        property: "sourceComponent"
        value: seletor
        when: raiz.valendo
        restoreMode: Binding.RestoreBinding
    }
    Binding {
        target: raiz.delegado
        property: "asynchronous"                // pronto antes do primeiro quadro da janela
        value: false
        when: raiz.valendo
        restoreMode: Binding.RestoreBindingOrValue
    }
    readonly property var conteudo: delegado && valendo ? delegado.item : null
    Moldura {
        id: moldura
        alvo: raiz.delegado
        ativa: raiz.valendo
        raio: 20 * raiz.escala
        vidro: raiz.comVidro
        lado: raiz.conteudo && raiz.conteudo.lado !== undefined ? raiz.conteudo.lado : sobraLado
        onCliqueNaDock: depoisDoClique.restart()
        cartao: raiz.conteudo && raiz.conteudo.cartao ? raiz.conteudo.cartao : Qt.rect(0, 0, 0, 0)
    }
    // Clicar no aplicativo fecha as miniaturas que o ponteiro abriu. O Plasma já pede isso, mas nem sempre acontece (na
    // 0.7.2 também não). As que se abriram por clique ou por Enter ficam: essas são para escolher
    Timer {
        id: depoisDoClique
        interval: 40
        onTriggered: {
            const t = raiz.valendo ? raiz.delegado.parentTask : null
            if (t && t.toolTipOpen && t.containsMouse && t.tasksRoot && !t.tasksRoot.toolTipOpenedByClick) t.hideImmediately()
        }
    }
    Cores { id: paleta; escuro: raiz.escuro }
    LoggingCategory { id: categoria; name: "serraos.miniaturas"; defaultLogLevel: LoggingCategory.Warning }
    Espera { tarefas: raiz.tarefas; ms: 350 }   // o mouse parado no ícone, escolhido por Fernando no PC; a animação leva mais uns 150 ms
    Realce { id: olhar }                    // nasce com a Dock: desfaz a espiada que uma queda do Plasma tenha deixado

    Component {
        id: seletor
        Seletor {
            delegado: raiz.delegado
            midia: raiz.situacao === "janela" ? mediador.item : null
            cores: paleta
            realce: olhar                   // ids com outro nome: aqui dentro, "realce" seria a propriedade do Seletor
            diario: categoria
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
            escala: raiz.escala
            sobraBaixo: moldura.sobraBaixo
            sobraLado: moldura.sobraLado
        }
    }

    // ---------------------------------------------------------------- teclado: a Dock em foco, com o seletor aberto por clique ou Enter
    // O clique num grupo traz a última janela usada (é do próprio Plasma: groupedTaskVisualization = 0). Pelo teclado, Enter
    // e Espaço continuam abrindo o seletor, para escolher com Tab: o mesmo que o Plasma faz na opção das miniaturas
    function abrirPeloTeclado() {
        const t = tarefas.find(x => x && x.activeFocus)
        const g = gerenteDaDock
        if (!valendo || !t || !t.model.IsGroupParent || !g || g.toolTipOpenedByClick || !t.updateMainItemBindings
            || !g.plasmoid || g.plasmoid.configuration.groupedTaskVisualization !== 0) return false
        g.toolTipOpenedByClick = t
        t.updateMainItemBindings()
        t.showToolTip()
        return true
    }
    function tecla(k) {
        const c = conteudo
        const t = delegado ? delegado.parentTask : null
        if (!c || !c.mover || !t || !t.toolTipOpen || !t.tasksRoot || t.tasksRoot.toolTipOpenedByClick !== t)
            return [Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space].indexOf(k) >= 0 && abrirPeloTeclado()
        c.conter()                          // do mouse para o teclado: a espiada para
        if (k === Qt.Key_Tab) return c.percorrer(1)
        if (k === Qt.Key_Backtab) return c.percorrer(-1)
        if (c.parte === "vol" && [Qt.Key_Left, Qt.Key_Down].indexOf(k) >= 0) return c.miniatura(c.escolhida).ajustar(-5)
        if (c.parte === "vol" && [Qt.Key_Right, Qt.Key_Up].indexOf(k) >= 0) return c.miniatura(c.escolhida).ajustar(5)
        if (k === Qt.Key_Left || k === Qt.Key_Up) return c.mover(-1)
        if (k === Qt.Key_Right || k === Qt.Key_Down) return c.mover(1)
        if (k === Qt.Key_Home) return c.irPara(0)
        if (k === Qt.Key_End) return c.irPara(c.quantas - 1)
        if (k === Qt.Key_Return || k === Qt.Key_Enter || k === Qt.Key_Space) return c.ativarEscolhida()
        return false
    }
    function recolherVolume() {              // o Esc da Dock passa primeiro por aqui (lançador)
        if (!conteudo || !conteudo.volumeEm) return false
        conteudo.fecharVolume()
        return true
    }
    onConteinerChanged: if (conteiner) moldura.aoTeclar(conteiner, raiz.tecla)
}
