// SerraOS — Pure Glass: tokens visuais da Central de Aplicativos.
// Valores da direção criativa (0.5.1 e 0.5.2 r3), em px na referência 2560 × 1440 a 100%.
// Cores do vidro, níveis de transparência e apoio de leitura vêm da tabela compartilhada
// (materiais.json, lida pela Central em C++ e entregue aqui pelas entradas abaixo). Todo tamanho,
// cor e duração da Central sai daqui. A escala acompanha o tamanho do texto do sistema
// (10 pt = 1) e encolhe se a área útil não comportar a Central.
import QtQuick
import org.kde.kirigami as Kirigami

QtObject {
    id: t

    // entradas (ligadas pela janela da central): área útil, desfoque do KWin, tema e texto
    property real larguraUtil: 0
    property real alturaUtil: 0
    property bool desfoque: false
    property bool escuro: false
    property real pontosTexto: 10
    property string transparencia: "medium"   // off, low, medium, high
    property color vidroClaro: "#F0F4F7"
    property color vidroEscuro: "#182832"
    property color solidoClaro: "#F5F7F9"
    property color solidoEscuro: "#202B34"
    property real alfaClaro: 1
    property real alfaEscuro: 1
    property real apoioClaro: 0
    property real apoioEscuro: 0

    // ---- escala
    readonly property real fatorTexto: Math.max(0.8, Math.min(1.5, pontosTexto / 10))
    readonly property real fatorCabe: (larguraUtil <= 0 || alturaUtil <= 0) ? 1
        : Math.min(1, larguraUtil * 0.94 / (refLargura * fatorTexto), alturaUtil * 0.94 / (refAltura * fatorTexto))
    readonly property real escala: fatorTexto * fatorCabe
    function px(v) { return Math.round(v * escala) }

    // ---- geometria
    readonly property int refLargura: 1280
    readonly property int refAltura: 768
    readonly property int largura: px(refLargura)
    readonly property int altura: px(refAltura)
    readonly property int raio: px(28)
    readonly property int margem: px(36)
    readonly property int colunas: 6
    readonly property int linhas: 3

    readonly property int buscaAltura: px(56)
    readonly property int buscaRaio: px(28)
    readonly property int buscaFonte: px(22)
    readonly property int buscaLargura: px(1050)
    readonly property int buscaIcone: px(22)
    readonly property int buscaRecuo: px(22)

    readonly property int filtroAltura: px(36)
    readonly property int filtroRaio: px(18)
    readonly property int filtroFonte: px(16)
    readonly property int filtroRecuo: px(22)
    readonly property int filtroEspaco: px(10)

    readonly property int icone: px(96)
    readonly property int nomeFonte: px(18)
    readonly property int nomeEspaco: px(10)
    readonly property int realceRaio: px(20)
    readonly property int selecaoBorda: 1 // contorno de 1 px na cor de destaque (opaca)

    readonly property int espacoBuscaFiltros: px(20)
    readonly property int espacoFiltrosGrade: px(28)
    readonly property int espacoGradePaginas: px(10)
    readonly property int ponto: Math.max(4, px(7))
    readonly property int pontoEspaco: px(10)

    readonly property int gradeLargura: largura - 2 * margem
    readonly property int gradeAltura: altura - 2 * margem - buscaAltura - espacoBuscaFiltros - filtroAltura
                                       - espacoFiltrosGrade - espacoGradePaginas - ponto
    readonly property real celulaLargura: gradeLargura / colunas
    readonly property real celulaAltura: gradeAltura / linhas

    // ---- movimento: 150 ms de referência, com o fator de animação do KDE (zero = sem animação)
    readonly property int duracaoAbertura: Math.round(Kirigami.Units.longDuration * 0.75)

    // ---- cores (claro / escuro seguem o tema do sistema)
    function hex(h, a) {
        const c = Qt.color(h)
        return Qt.rgba(c.r, c.g, c.b, a === undefined ? 1 : a)
    }
    // vidro ligado = nível diferente de Desativada e o KWin com desfoque disponível
    readonly property bool vidroLigado: desfoque && transparencia !== "off"
    readonly property real alfaVidro: escuro ? alfaEscuro : alfaClaro   // opacidade do fundo
    readonly property color vidro: { const c = escuro ? vidroEscuro : vidroClaro; return Qt.rgba(c.r, c.g, c.b, alfaVidro) }
    readonly property color solido: escuro ? solidoEscuro : solidoClaro
    readonly property color fundo: vidroLigado ? vidro : solido   // opacidade só no fundo
    // apoio de leitura (claro suave sob nomes e filtros inativos), só com vidro ligado
    readonly property real apoio: vidroLigado ? (escuro ? apoioEscuro : apoioClaro) : 0
    readonly property color texto: escuro ? hex("#EDF2F6") : hex("#152029")
    readonly property color textoSecundario: escuro ? hex("#AAB9C5") : hex("#586974")
    // texto de apoio (filtros inativos, dica da busca, páginas): com vidro Médio/Alto no claro,
    // o cinza secundário perde contraste sobre fundos escuros, então usa o texto principal
    readonly property color textoApoiado: apoio > 0 ? texto : textoSecundario
    readonly property color destaque: escuro ? hex("#48B8AA") : hex("#147F76")
    readonly property color borda: escuro ? Qt.rgba(1, 1, 1, 0.16) : Qt.rgba(0, 0, 0, 0.10)
    // no claro com vidro Médio/Alto, a busca ganha um fundo branco a 30% para não sumir sobre fundos escuros
    readonly property color buscaFundo: escuro ? Qt.rgba(1, 1, 1, 0.08)
        : (apoio > 0 ? Qt.rgba(1, 1, 1, 0.30) : Qt.rgba(0, 0, 0, 0.05))
    readonly property color filtroAtivo: escuro ? Qt.rgba(1, 1, 1, 0.14) : Qt.rgba(0, 0, 0, 0.08)
    // realce do hover e da seleção pelo teclado (derivados do texto e do destaque)
    readonly property color hover: escuro ? Qt.rgba(1, 1, 1, 0.06) : Qt.rgba(0, 0, 0, 0.04)
    readonly property color selecaoFundo: hex(escuro ? "#48B8AA" : "#147F76", 0.16)
    readonly property int sombraDesfoque: px(40)
    readonly property int sombraDeslocamento: px(10)
    readonly property int realceMargem: px(6)
    readonly property int nomeRecuo: px(20)
    readonly property int buscaIconeEspaco: px(12)
    readonly property color sombra: Qt.rgba(0, 0, 0, vidroLigado ? 0.22 : 0.28)
    readonly property int apoioDesfoque: px(14)        // borda difusa do apoio (sem contorno marcado)
    readonly property int apoioRecuo: px(6)
    // nomes: espaço sempre reservado para duas linhas
    readonly property real nomeAltura: Math.ceil(nomeFonte * 1.3) * 2
}
