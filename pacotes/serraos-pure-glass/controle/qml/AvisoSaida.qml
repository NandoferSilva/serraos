// SerraOS — Central de Controle (0.7): conteúdo do aviso de saída pendente, no lugar das ações de Energia
// (desenho aprovado na prévia r4). Só mostra o estado recebido; quem usa atende os sinais.
import QtQuick
import org.serraos.painel

Column {
    id: raiz
    property Cores cores
    property real escala: 1
    property string fase                 // andamento | pendente | cancelando | cancelada | falha
    property string acao                 // encerrar | reiniciar | desligar; "" = origem desconhecida
    property string aplicativo           // nome real, só quando identificado com segurança
    property bool haAplicativo: false    // há aplicativo com janela aberta
    property bool cancelavel: false      // o sistema aceita o cancelamento agora
    property bool jaOfereceu: false
    readonly property alias titulo: titulo
    readonly property alias principal: botao
    signal cancelarAcionado(bool peloTeclado)
    signal concluirAcionado(bool peloTeclado)
    signal recolherAcionado()

    // desligar e reiniciar têm nome próprio só quando o pedido saiu daqui
    readonly property var nomes: ({
        desligar: ["Desligamento pendente", "O computador pode desligar", "Cancelar desligamento", "Desligamento cancelado"],
        reiniciar: ["Reinicialização pendente", "O computador pode reiniciar", "Cancelar reinicialização", "Reinicialização cancelada"]
    })[acao] || ["Encerramento pendente", "A sessão pode terminar", "Cancelar saída", "Saída cancelada"]
    readonly property bool pronta: fase === "cancelada"
    readonly property string textoTitulo: pronta ? nomes[3] : fase === "falha" ? "Falha ao cancelar"
        : fase === "andamento" ? "Saída em andamento" : nomes[0]
    readonly property string linha: pronta ? "Sua sessão continua aberta."
        : fase === "falha" ? "Não foi possível confirmar o cancelamento."
        : fase === "andamento" ? (jaOfereceu ? "A saída continua em andamento." : "Aguardando resposta dos aplicativos.")
        : aplicativo !== "" ? "O " + aplicativo + " continua aberto." : haAplicativo ? "Um aplicativo continua aberto." : ""
    readonly property string corpo: pronta ? "Salve as alterações antes de sair novamente."
        : fase === "andamento" ? (jaOfereceu ? "O cancelamento não está mais disponível." : "O cancelamento ainda não está disponível.")
        : nomes[1] + " mesmo assim. Alterações não salvas podem ser perdidas."
    readonly property string leitura: [textoTitulo, linha, corpo].filter((x) => x).join(". ").replace(/\.\./g, ".")

    Item {
        width: raiz.width
        height: Math.max(35, titulo.height)
        Rectangle {
            width: 35; height: 35; radius: 17.5
            color: raiz.pronta ? raiz.cores.trilho : raiz.cores.alertaFundo
            // o alerta tem contorno próprio: o destaque do sistema também pode ser âmbar ou vermelho
            border.width: raiz.pronta ? 0 : 1.5
            border.color: raiz.cores.alerta
            Glifo7 {
                anchors.centerIn: parent
                tamanho: 21
                nome: raiz.pronta ? "certo" : raiz.fase === "andamento" ? "espera" : "alerta"
                cor: raiz.pronta ? raiz.cores.destaqueTexto : raiz.cores.alerta
            }
        }
        Text {
            id: titulo
            x: 46
            width: fechar.x - x - 7
            height: Math.max(35, implicitHeight)
            verticalAlignment: Text.AlignVCenter
            wrapMode: Text.WordWrap
            text: raiz.textoTitulo
            textFormat: Text.PlainText
            color: raiz.cores.texto
            font.pixelSize: 17 * raiz.escala
            font.weight: 630
            font.letterSpacing: -0.425
            Accessible.role: Accessible.Heading
            Accessible.name: text
            Accessible.description: [raiz.linha, raiz.corpo].filter((x) => x).join(" ")
            Accessible.focusable: true
            Keys.onPressed: (e) => {
                if (e.key === Qt.Key_Space || e.key === Qt.Key_Return || e.key === Qt.Key_Enter) e.accepted = true
            }
        }
        BotaoIcone {
            id: fechar
            x: parent.width - width
            y: 0.5
            cores: raiz.cores
            glifo: raiz.pronta ? "fechar" : "recolher"
            nome: raiz.pronta ? "Fechar" : "Recolher sem cancelar"
            onAcionado: raiz.recolherAcionado()
        }
    }
    Item { width: 1; height: 13 }
    Text {
        x: 3
        width: raiz.width - 6
        visible: raiz.linha !== ""
        text: raiz.linha
        textFormat: Text.PlainText
        wrapMode: Text.WordWrap
        color: raiz.cores.texto
        font.pixelSize: 14 * raiz.escala
        font.weight: 600
        lineHeightMode: Text.FixedHeight
        lineHeight: 20.44 * raiz.escala
    }
    Item { width: 1; height: 4; visible: raiz.linha !== "" }
    Text {
        x: 3
        width: raiz.width - 6
        text: raiz.corpo
        textFormat: Text.PlainText
        wrapMode: Text.WordWrap
        color: raiz.cores.apoio
        font.pixelSize: 14 * raiz.escala
        lineHeightMode: Text.FixedHeight
        lineHeight: 20.44 * raiz.escala
    }
    Item { width: 1; height: 15 }
    Acionavel {
        id: botao
        visible: raiz.pronta || raiz.fase === "pendente" || raiz.fase === "cancelando" || (raiz.fase === "falha" && raiz.cancelavel)
        readonly property bool espera: raiz.fase === "cancelando"
        width: raiz.width
        height: Math.max(42, texto.implicitHeight + 24)
        cores: raiz.cores
        raio: 12
        nome: texto.text
        opacity: espera ? 0.68 : 1
        onAcionado: (t) => {
            if (espera) return
            if (raiz.pronta) raiz.concluirAcionado(t)
            else raiz.cancelarAcionado(t)
        }
        Rectangle {
            anchors.fill: parent
            radius: 12
            color: parent.sobre && !parent.espera ? Qt.tint(raiz.cores.acao, Qt.rgba(1, 1, 1, 0.12)) : raiz.cores.acao
        }
        Row {
            anchors.centerIn: parent
            spacing: 9
            Glifo7 {
                visible: !raiz.pronta && !botao.espera
                anchors.verticalCenter: parent.verticalCenter
                nome: "desfazer"
                tamanho: 18
                cor: raiz.cores.sobreAcao
            }
            Text {
                id: texto
                anchors.verticalCenter: parent.verticalCenter
                text: raiz.pronta ? "Concluir" : botao.espera ? "Cancelando…" : raiz.fase === "falha" ? "Tentar novamente" : raiz.nomes[2]
                textFormat: Text.PlainText
                color: raiz.cores.sobreAcao
                font.pixelSize: 14 * raiz.escala
                font.weight: 620
            }
        }
    }
}
