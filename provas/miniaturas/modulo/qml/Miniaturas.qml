// SerraOS — prova das miniaturas da Dock. O gerenciador de tarefas é o do Plasma, sem cópia e sem alteração de
// arquivo: ele continua decidindo quando abrir e fechar, e é dono do modelo, das imagens e das ações.
//
// O PONTO DE INTEGRAÇÃO: o Plasma mostra as miniaturas num Loader (ToolTipDelegate.qml, um só para todas as
// tarefas com janela). Aqui se troca o "sourceComponent" desse Loader pelo nosso desenho, com um Binding que
// devolve o original quando sai. São nomes internos do applet, conferidos antes de usar: se algum faltar numa
// versão nova do Plasma, nada é trocado e o seletor nativo continua.
//
// Rodada 2: quando dá para ter certeza de que janela toca o quê (Midia.qml), os controles vão embaixo de cada uma;
// quando não dá, o conteúdo do Plasma, com os controles dele, dentro da moldura.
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
    readonly property string modo: moldura.modo()
    readonly property bool valendo: delegado !== null && modo !== "nativo" && !moldura.incompativel

    // ---------------------------------------------------------------- o Loader nativo
    property Item delegado: null
    property Component grupoNativo: null
    property Component unicaNativa: null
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
                         "appName", "icon", "isMinimized", "isReadyForPainting", "playerData", "blockingUpdates"]) {
            if (!(p in d) || p === moldura.faltando()) {
                console.warn("serraos-miniaturas: o seletor deste Plasma não tem", p, "- fica o nativo")
                return
            }
        }
        // os dois desenhos nativos, para os casos em que o conteúdo continua sendo o do Plasma (tocador, som). Só
        // antes do primeiro uso, enquanto "isGroup" ainda não foi ligado ao modelo
        if (!d.parentTask) {
            unicaNativa = d.sourceComponent
            d.isGroup = true
            grupoNativo = d.sourceComponent
            d.isGroup = false
        }
        delegado = d
        console.info("serraos-miniaturas: seletor encontrado · modo", modo, "· desenhos nativos", unicaNativa !== null, grupoNativo !== null && grupoNativo !== unicaNativa)
    }
    Loader {
        id: mediador      // e não "midia": dentro de Seletor, esse nome é o da propriedade dele
        active: raiz.delegado !== null
        source: moldura.faltando() === "midia" ? "NaoExiste.qml" : "Midia.qml"
        onStatusChanged: if (status === Loader.Error) console.warn("serraos-miniaturas: sem os módulos de mídia deste Plasma: com som, ficam os controles dele")
        Binding { target: mediador.item; property: "gerente"; value: raiz.delegado && raiz.delegado.parentTask ? raiz.delegado.parentTask.tasksRoot : raiz.gerenteDaDock; when: mediador.item !== null }
    }
    readonly property var gerenteDaDock: { for (const t of tarefas) if (t && t.tasksRoot) return t.tasksRoot; return null }
    readonly property string situacao: {
        const t = delegado ? delegado.parentTask : null
        if (!t) return "nenhuma"
        if (mediador.item && mediador.item.pronto) return mediador.item.situacao(delegado)
        return t.tooltipControlsEnabled === true && (!!delegado.playerData || t.hasAudioStream === true) ? "plasma" : "nenhuma"
    }
    onSituacaoChanged: console.info("serraos-miniaturas: mídia:", situacao)
    readonly property bool conteudoNativo: modo === "moldura" || situacao === "plasma"
    readonly property bool temNativos: unicaNativa !== null && grupoNativo !== null
    readonly property bool trocando: valendo && (!conteudoNativo || temNativos)

    Binding {
        target: raiz.delegado
        property: "sourceComponent"
        value: raiz.conteudoNativo ? embrulho : seletor
        when: raiz.trocando
        restoreMode: Binding.RestoreBinding
    }
    Binding {
        target: raiz.delegado
        property: "asynchronous"                // pronto antes do primeiro quadro da janela
        value: false
        when: raiz.trocando
        restoreMode: Binding.RestoreBindingOrValue
    }
    readonly property var conteudo: delegado && trocando ? delegado.item : null
    Moldura {
        id: moldura
        alvo: raiz.delegado
        ativa: raiz.trocando
        raio: 20 * raiz.escala
        vidro: raiz.comVidro
        lado: raiz.conteudo && raiz.conteudo.lado !== undefined ? raiz.conteudo.lado : sobraLado
        cartao: raiz.conteudo && raiz.conteudo.cartao ? raiz.conteudo.cartao : Qt.rect(0, 0, 0, 0)
    }
    Cores { id: paleta; escuro: raiz.escuro }

    Component {
        id: seletor
        Seletor {
            delegado: raiz.delegado
            midia: raiz.situacao === "janela" ? mediador.item : null
            cores: paleta
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
            escala: raiz.escala
            sobraBaixo: moldura.sobraBaixo
            sobraLado: moldura.sobraLado
        }
    }
    Component {
        id: embrulho
        Embrulho {
            nativo: raiz.delegado && raiz.delegado.isGroup ? raiz.grupoNativo : raiz.unicaNativa
            cores: paleta
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
            escala: raiz.escala
            sobraBaixo: moldura.sobraBaixo
            sobraLado: moldura.sobraLado
        }
    }

    // ---------------------------------------------------------------- teclado: a Dock em foco, com o seletor aberto por clique ou Enter
    function tecla(k) {
        const c = conteudo
        const t = delegado ? delegado.parentTask : null
        if (!c || !c.mover || !t || !t.toolTipOpen || !t.tasksRoot || t.tasksRoot.toolTipOpenedByClick !== t) return false
        if (k === Qt.Key_Tab && c.midia) return c.percorrer(1)
        if (k === Qt.Key_Backtab && c.midia) return c.percorrer(-1)
        if (c.parte === "vol" && [Qt.Key_Left, Qt.Key_Down].indexOf(k) >= 0) return c.miniatura(c.escolhida).ajustar(-5)
        if (c.parte === "vol" && [Qt.Key_Right, Qt.Key_Up].indexOf(k) >= 0) return c.miniatura(c.escolhida).ajustar(5)
        if (k === Qt.Key_Left || k === Qt.Key_Up) return c.mover(-1)
        if (k === Qt.Key_Right || k === Qt.Key_Down) return c.mover(1)
        if (k === Qt.Key_Home) return c.irPara(0)
        if (k === Qt.Key_End) return c.irPara(c.quantas - 1)
        if (k === Qt.Key_Return || k === Qt.Key_Enter || k === Qt.Key_Space) return c.ativarEscolhida()
        return false
    }
    onConteinerChanged: if (conteiner) moldura.aoTeclar(conteiner, raiz.tecla)
}
