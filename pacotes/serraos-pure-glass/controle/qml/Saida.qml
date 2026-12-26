// SerraOS — Central de Controle (0.7): os estados de uma saída da sessão (encerrar, reiniciar ou desligar) em
// andamento. Só reage a sinais do sistema: nenhuma contagem habilita botão, estima prazo ou supõe
// sucesso. Quem usa liga as entradas e atende os sinais.
//
//   ""          nenhuma saída pedida
//   andamento   o Plasma está saindo e ainda não oferece (ou não oferece mais) o cancelamento
//   pendente    o KWin publicou o aviso com o cancelamento: algum aplicativo não fechou
//   cancelando  o cancelamento foi pedido; falta a confirmação
//   cancelada   o pedido terminou e o gerenciador da sessão confirmou que não está saindo
//   falha       não veio confirmação
import QtQml

QtObject {
    id: raiz

    // ---- entradas
    property bool saindo: false          // plasma-shutdown está no ar
    property bool cancelavel: false      // o aviso do KWin existe e aceita o cancelamento
    property bool naoPerturbe: false     // estado efetivo
    property bool impedida: false        // tela bloqueada ou aplicativo ativo em tela cheia: não aparecer

    // ---- estado
    property string fase: ""
    property string acao: ""             // encerrar | reiniciar | desligar; "" = pedido por outro caminho
    property bool jaOfereceu: false      // o cancelamento já esteve disponível neste pedido
    property bool oculto: false          // o Não perturbe escondeu o aviso do Plasma, que não volta sozinho
    property bool apresentada: false
    property int pedido: 0               // respostas de um pedido anterior não valem
    property string acaoPedida: ""

    signal apresentar()                  // uma vez por pedido
    signal cancelar()                    // fechar o aviso do KWin
    signal verificar(int pedido)         // perguntar ao gerenciador da sessão se ainda está saindo
    signal resolvida()                   // acabou sem passar por aqui: o painel some antes de voltar ao normal

    function pedida(id) { acaoPedida = id }

    onSaindoChanged: {
        if (saindo) {
            ++pedido
            espera.stop()
            acao = acaoPedida
            acaoPedida = ""
            jaOfereceu = false
            oculto = false
            apresentada = false
            fase = "andamento"
            rever()
        } else if (fase === "cancelando" || fase === "falha") {
            verificar(pedido)
        } else if (fase !== "" && fase !== "cancelada") {
            resolvida()
            fase = ""
        }
    }
    onCancelavelChanged: rever()
    onNaoPerturbeChanged: rever()
    function rever() {
        if (!saindo) return
        if (cancelavel) {
            jaOfereceu = true
            if (naoPerturbe) oculto = true
            if (fase === "andamento") fase = "pendente"
        } else if (fase === "pendente") {
            fase = "andamento"
        }
    }

    readonly property bool deveApresentar: fase === "pendente" && oculto && !impedida
    onDeveApresentarChanged: if (deveApresentar && !apresentada) {
        apresentada = true
        apresentar()
    }

    function pedirCancelamento() {
        if (!cancelavel || (fase !== "pendente" && fase !== "falha")) return
        fase = "cancelando"
        espera.restart()
        cancelar()
    }
    // só o limite de espera pela confirmação; não supõe resultado
    property Timer espera: Timer { interval: 5000; onTriggered: if (raiz.fase === "cancelando") raiz.fase = "falha" }

    // resposta: "nao" (não está saindo), "sim" ou "" (sem resposta)
    function respondida(numero, resposta) {
        if (numero !== pedido || saindo || (fase !== "cancelando" && fase !== "falha")) return
        espera.stop()
        fase = resposta === "nao" ? "cancelada" : "falha"
    }
    // o painel foi fechado: um resultado final já foi visto
    function vista() {
        if (fase === "cancelada" || (fase === "falha" && !saindo)) fase = ""
    }
}
