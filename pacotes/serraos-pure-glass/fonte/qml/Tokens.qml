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
    property var material: ({})                // tabela "central-aplicativos" de materiais.json
    property bool apoioLigado: true            // só os testes desligam
    property bool semTexto: false              // testes: textos invisíveis, para medir o fundo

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

    // ---- cores: tudo por tema, nível e componente, vindo da tabela de materiais
    function hex(h, a) {
        const c = Qt.color(h)
        return Qt.rgba(c.r, c.g, c.b, a === undefined ? 1 : a)
    }
    function ler(caminho) {
        let o = material
        for (const k of caminho) {
            if (o === undefined || o === null) return undefined
            o = o[k]
        }
        return o
    }
    function cor(caminho, reserva) { const v = ler(caminho); return Qt.color(v !== undefined ? v : reserva) }
    function txt(c) { return semTexto ? "transparent" : c }   // só os textos somem no modo de teste

    readonly property string tema: escuro ? "escuro" : "claro"
    // vidro ligado = nível diferente de Desativada e o KWin com desfoque disponível
    readonly property bool vidroLigado: desfoque && transparencia !== "off"
    // coluna efetiva da tabela: sem vidro vale sempre a de Desativada (fundo sólido limpo)
    readonly property string coluna: vidroLigado ? transparencia : "off"
    readonly property real alfaVidro: {
        const p = ler(["transparencia", transparencia, tema])
        return p === undefined ? 1 : 1 - p / 100   // opacidade só do preenchimento do fundo
    }
    readonly property color vidro: { const c = cor(["vidro", tema], "#808080"); return Qt.rgba(c.r, c.g, c.b, alfaVidro) }
    readonly property color solido: cor(["solido", tema], "#808080")
    readonly property color fundo: vidroLigado ? vidro : solido

    readonly property color textoBase: cor(["texto", tema], escuro ? "#EDF2F6" : "#152029")
    readonly property color texto: txt(textoBase)                       // nomes, busca digitada, mensagens
    readonly property color buscaFundo: cor(["busca", "fundo", tema, coluna], "#10808080")
    readonly property color dicaBase: cor(["busca", "dica", tema, coluna], textoBase)
    readonly property color dica: txt(dicaBase)                         // "Buscar aplicativos"
    readonly property color lupa: dicaBase                              // ícone (não é texto)
    readonly property color filtroAtivoFundo: cor(["filtros", "ativo", tema, "fundo"], textoBase)
    readonly property color filtroAtivoTexto: txt(cor(["filtros", "ativo", tema, "texto"], solido))
    readonly property color filtroInativoBase: cor(["filtros", "inativo", tema, coluna], textoBase)
    readonly property color filtroInativoTexto: txt(filtroInativoBase)
    readonly property color paginaAtual: textoBase
    readonly property color paginaOutra: filtroInativoBase

    // apoios de leitura (faixas difusas fixas): nomes, fileira de filtros, páginas
    function apoioDe(componente) {
        if (!vidroLigado || !apoioLigado) return 0
        const v = ler(["apoio", componente, tema, transparencia])
        return v === undefined ? 0 : v
    }
    readonly property real apoioNomes: apoioDe("nomes")
    readonly property real apoioFiltros: apoioDe("filtros")
    readonly property real apoioPaginas: apoioDe("paginas")

    readonly property color destaque: escuro ? hex("#48B8AA") : hex("#147F76")
    readonly property color borda: escuro ? Qt.rgba(1, 1, 1, 0.16) : Qt.rgba(0, 0, 0, 0.10)
    // realce do hover e da seleção pelo teclado (derivados do texto e do destaque)
    readonly property color hover: escuro ? Qt.rgba(1, 1, 1, 0.06) : Qt.rgba(0, 0, 0, 0.04)
    readonly property color selecaoFundo: hex(escuro ? "#48B8AA" : "#147F76", 0.16)
    readonly property int sombraDesfoque: px(40)
    readonly property int sombraDeslocamento: px(10)
    readonly property int realceMargem: px(6)
    readonly property int nomeRecuo: px(20)
    readonly property int buscaIconeEspaco: px(12)
    readonly property color sombra: Qt.rgba(0, 0, 0, vidroLigado ? 0.22 : 0.28)
    readonly property int apoioDesfoque: px(22)        // borda difusa das faixas (sem contorno marcado)
    readonly property int apoioRecuo: px(8)
    readonly property int focoEspaco: px(3)            // anel de foco do teclado, fora da pílula
    readonly property int focoBorda: Math.max(2, px(2))

    // nomes: espaço sempre reservado para duas linhas; posição do nome dentro da célula
    readonly property real nomeAltura: Math.ceil(nomeFonte * 1.3) * 2
    readonly property real iconeGrade: Math.min(icone, celulaAltura * 0.55)
    readonly property real iconeTopo: Math.max(0, (celulaAltura - (iconeGrade + nomeEspaco + nomeAltura)) / 2)
    readonly property real nomeTopo: iconeTopo + iconeGrade + nomeEspaco
}
