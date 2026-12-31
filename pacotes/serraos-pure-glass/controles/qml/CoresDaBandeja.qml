// SerraOS — controles: a paleta da Central de Controle, sem mudança, mais o ajuste local de leitura destes painéis: aqui há textos pequenos em
// cartões, e eles precisam de 4,5:1 também com uma janela clara ou escura atrás do vidro. As contas estão em derivar.js (leitura).
import QtQuick
import org.serraos.painel

Cores {
    id: raiz
    readonly property var lidas: raiz.leitura()
    readonly property color apoioLido: de(lidas.apoio)                // títulos de grupo
    readonly property color acaoLida: de(lidas.acao)                  // ações escritas, no cartão
    readonly property color acaoNoBotao: de(lidas.acaoNoBotao)        // e num botão com fundo próprio
    readonly property color acaoNoVidro: de(lidas.acaoNoVidro)        // e fora dos cartões
    readonly property color veu: escuro ? rgba(8, 18, 28, 255 * lidas.veu) : rgba(255, 255, 255, 255 * lidas.veu)
    readonly property color fundoDoBotao: lidas.escurecer ? rgba(2, 12, 22, 255 * 0.24) : escuro ? rgba(255, 255, 255, 255 * 0.055) : sobre
    readonly property color fundoDoCampo: lidas.escurecer ? rgba(2, 12, 22, 255 * 0.24) : trilhoBarra
    // o aviso âmbar (prévia SerraOS-Piloto-04-Volume, R2). Quase sem transparência: lê-se com qualquer coisa atrás
    readonly property color avisoFundo: escuro ? rgba(76, 60, 44, 0xe8) : rgba(255, 244, 220, 0xe8)
    readonly property color avisoBorda: rgba(214, 147, 58, 0x80)
    readonly property color avisoTexto: escuro ? "#FFF3DE" : "#412F1C"
    readonly property color avisoSinal: escuro ? "#FFBF60" : "#934800"
}
