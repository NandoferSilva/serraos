// SerraOS — Tempo: a janela do painel, a mesma do calendário e da Central de Controle, sob o símbolo do canto esquerdo. Num arquivo à
// parte: se faltar uma peça, só isto deixa de carregar, e o topo usa o painel simples.
import QtQuick
import QtQuick.Window
import org.serraos.topo
import org.serraos.painel

Item {
    id: raiz
    property var clima: null
    property string lugar
    property string unidade
    property bool escuro: false
    readonly property bool aberta: janela.aberta
    signal escolheu(string lugar, string nome)

    // o vidro da Central de Controle
    readonly property var tabela: ({ claro: { off: 0, low: 24, medium: 38, high: 44 }, escuro: { off: 0, low: 24, medium: 32, high: 40 } })
    readonly property real transparencia: (tabela[escuro ? "escuro" : "claro"][Vidro.nivel] || 0) / 100
    readonly property bool comVidro: Vidro.desfoque && transparencia > 0
    onComVidroChanged: pedirDesfoque()
    function pedirDesfoque() { if (janela.aberta) Ajustes.desfoque(painel, janela.cartao, painel.raio, comVidro) }

    function alternar(botao, peloTeclado) {
        if (janela.aberta) janela.fechar("botão")
        else if (botao && (peloTeclado || !janela.acabouDeFechar())) { janela.medir(botao); painel.abrir(peloTeclado); janela.abrir(botao) }
    }
    JanelaPainel {
        id: janela
        nome: "tempo"
        title: "Tempo"
        folga: 12
        readonly property int sobraL: 40     // em volta do cartão, só para a sombra (fora da área de clique)
        readonly property int sobraC: 20
        readonly property int sobraB: 52
        property real larguraDaTela: 1920
        property real alturaDaTela: 1080
        function medir(b) {
            const j = b.Window.window, p = b.mapToItem(null, b.width / 2, 0)
            larguraDaTela = b.Screen.width
            alturaDaTela = b.Screen.height
            centro = j.x - b.Screen.virtualX + p.x           // no canto: a folga é que decide
            topo = Math.round(j.y - b.Screen.virtualY + j.height + 4)
        }
        width: painel.width + 2 * sobraL
        height: painel.height + sobraC + sobraB
        cartao: Qt.rect(sobraL, sobraC, painel.width, painel.height)
        Tempo {
            id: painel
            x: janela.sobraL
            y: janela.sobraC
            width: Math.ceil(implicitWidth)
            height: Math.ceil(implicitHeight)
            focus: true
            clima: raiz.clima
            lugar: raiz.lugar
            unidade: raiz.unidade
            escuro: raiz.escuro
            comVidro: raiz.comVidro
            transparencia: raiz.transparencia
            // a do texto do sistema, sem passar da área útil da tela
            escala: Math.min(Math.max(1, Paisagem.tamanhoTexto / 10), (janela.larguraDaTela - 2 * janela.folga) / 368, (janela.alturaDaTela - janela.topo - 14) / 420)
            onPedirFechar: (m) => janela.fechar(m)
            onEscolheu: (l, n) => raiz.escolheu(l, n)
        }
        onAbriu: raiz.pedirDesfoque()
        onCartaoChanged: raiz.pedirDesfoque()
        onFechou: painel.aVista = false
    }
}
