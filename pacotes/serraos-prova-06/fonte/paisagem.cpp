#include "paisagem.h"

#include <KConfig>
#include <KConfigWatcher>
#include <KConfigGroup>
#include <KSharedConfig>

#include <QDebug>
#include <QDir>
#include <QFont>
#include <QFileInfo>
#include <QGuiApplication>
#include <QImageReader>
#include <QPainter>
#include <QPalette>
#include <QRegularExpression>
#include <QStandardPaths>
#include <QUrl>

#include <algorithm>
#include <malloc.h>
#include <cmath>

using namespace Qt::StringLiterals;

namespace
{
QString arquivoDoPlasma()
{
    return QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation) + u"/plasma-org.kde.plasma.desktop-appletsrc"_s;
}

double linear(int v)
{
    const double c = v / 255.0;
    return c <= 0.04045 ? c / 12.92 : std::pow((c + 0.055) / 1.055, 2.4);
}

double luminancia(QRgb p)
{
    static double tabela[256] = {-1};
    if (tabela[0] < 0) {
        for (int i = 0; i < 256; ++i) {
            tabela[i] = linear(i);
        }
    }
    return 0.2126 * tabela[qRed(p)] + 0.7152 * tabela[qGreen(p)] + 0.0722 * tabela[qBlue(p)];
}

double luminanciaDe(const QColor &c)
{
    return luminancia(c.rgb());
}

double razao(double a, double b)
{
    return (std::max(a, b) + 0.05) / (std::min(a, b) + 0.05);
}

// as mesmas contas do TransientImage do Plasma 6.8 (wallpapers/image/plugin/transientimage.cpp)
QSizeF cobrir(const QSizeF &limite, const QSizeF &tam)
{
    const qreal ew = limite.width() / tam.width(), eh = limite.height() / tam.height();
    return ew > eh ? QSizeF(limite.width(), ew * tam.height()) : QSizeF(eh * tam.width(), limite.height());
}
QSizeF caber(const QSizeF &limite, const QSizeF &tam)
{
    const qreal ew = limite.width() / tam.width(), eh = limite.height() / tam.height();
    return ew <= eh ? QSizeF(limite.width(), ew * tam.height()) : QSizeF(eh * tam.width(), limite.height());
}
QSizeF recortar(const QSizeF &limite, const QSizeF &tam)
{
    const qreal w = limite.width() * tam.height() / limite.height();
    return w <= tam.width() ? QSizeF(w, tam.height()) : QSizeF(tam.width(), limite.height() * tam.width() / limite.width());
}

struct Celula {
    QString nome;
    double limite = 4.5;
    std::vector<QRgb> px;
    std::vector<double> l;
};

struct Nota {
    double p5 = 0, pior = 0;
};

Nota notar(std::vector<double> &c)
{
    std::sort(c.begin(), c.end());
    Nota n;
    n.pior = c.front();
    n.p5 = c[std::min(c.size() - 1, size_t(c.size() * 0.05))];
    return n;
}

// contraste de um tom liso contra o fundo de cada célula
std::vector<Nota> notasDoTom(const std::vector<Celula> &cs, double lTinta)
{
    std::vector<Nota> r;
    for (const Celula &c : cs) {
        std::vector<double> v;
        v.reserve(c.l.size());
        for (double lb : c.l) {
            v.push_back(razao(lTinta, lb));
        }
        r.push_back(notar(v));
    }
    return r;
}

// Cobertura efetiva da borda desenhada: as 8 cópias deslocadas 1 px são suavizadas nas pontas,
// então o anel em volta do traço recebe, em média, ~65% da opacidade pedida (medido na VM, r7,
// nos padrões "metade" e "faixas": 50% pedidos → ~33% de branco efetivo). A conta usa a
// opacidade efetiva, não a nominal.
constexpr double kCoberturaDaBorda = 0.65;

// borda externa de cor "borda" com opacidade a sobre o fundo (mistura em sRGB, como o Qt desenha),
// contra o texto de luminância lTinta
std::vector<Nota> notasDaBorda(const std::vector<Celula> &cs, double lTinta, const QColor &borda, double aNominal)
{
    const double a = aNominal * kCoberturaDaBorda;
    std::vector<Nota> r;
    for (const Celula &c : cs) {
        std::vector<double> v;
        v.reserve(c.px.size());
        for (QRgb p : c.px) {
            const QRgb m = qRgb(qRound(a * borda.red() + (1 - a) * qRed(p)), qRound(a * borda.green() + (1 - a) * qGreen(p)),
                                qRound(a * borda.blue() + (1 - a) * qBlue(p)));
            v.push_back(razao(lTinta, luminancia(m)));
        }
        r.push_back(notar(v));
    }
    return r;
}

bool passa(const std::vector<Celula> &cs, const std::vector<Nota> &ns)
{
    for (size_t i = 0; i < cs.size(); ++i) {
        if (ns[i].p5 < cs[i].limite) {
            return false;
        }
    }
    return true;
}

// folga do pior caso: p5 / alvo da célula mais apertada
double folga(const std::vector<Celula> &cs, const std::vector<Nota> &ns)
{
    double f = 1e9;
    for (size_t i = 0; i < cs.size(); ++i) {
        f = std::min(f, ns[i].p5 / cs[i].limite);
    }
    return f;
}

} // namespace

Paisagem::Paisagem(QObject *parent)
    : QObject(parent)
{
    m_espera.setSingleShot(true);
    m_espera.setInterval(350);
    connect(&m_espera, &QTimer::timeout, this, &Paisagem::recarregar);

    const QString cfg = QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation);
    m_vigia.addPath(cfg); // gravação atômica troca o arquivo: o diretório avisa
    if (QFileInfo::exists(arquivoDoPlasma())) {
        m_vigia.addPath(arquivoDoPlasma());
    }
    connect(&m_vigia, &QFileSystemWatcher::fileChanged, this, &Paisagem::agendar);
    connect(&m_vigia, &QFileSystemWatcher::directoryChanged, this, [this] {
        if (QFileInfo::exists(arquivoDoPlasma()) && !m_vigia.files().contains(arquivoDoPlasma())) {
            m_vigia.addPath(arquivoDoPlasma());
            agendar();
        }
    });

    // preferências do topo e simulações de teste: aviso do KConfig (kwriteconfig6 --notify)
    m_pref = KSharedConfig::openConfig(u"serraos-topo-livrerc"_s, KConfig::SimpleConfig);
    m_vigiaPref = KConfigWatcher::create(m_pref);
    connect(m_vigiaPref.data(), &KConfigWatcher::configChanged, this, [this] {
        m_pref->reparseConfiguration();
        lerPreferencias();
    });
    // tamanho do texto do sistema: o mesmo aviso que a Central de Aparência e as Configurações enviam
    m_globais = KSharedConfig::openConfig(u"kdeglobals"_s, KConfig::NoGlobals);
    m_vigiaGlobais = KConfigWatcher::create(m_globais);
    connect(m_vigiaGlobais.data(), &KConfigWatcher::configChanged, this, [this](const KConfigGroup &g) {
        if (g.name() == u"General"_s) {
            m_globais->reparseConfiguration();
            lerTexto();
        }
    });

    // tema claro/escuro muda a paleta do processo inteiro (e a imagem de dia/noite)
    qGuiApp->installEventFilter(this);
    m_escuro = qGray(qGuiApp->palette().window().color().rgb()) < 192;
    lerTexto();
    lerPreferencias();
    recarregar();
}

void Paisagem::lerTexto()
{
    QFont f;
    f.fromString(KConfigGroup(m_globais, u"General"_s).readEntry("font", u"Noto Sans,10"_s));
    const qreal t = f.pointSizeF() > 0 ? f.pointSizeF() : 10;
    if (!qFuzzyCompare(t, m_tamanhoTexto)) {
        m_tamanhoTexto = t;
        qWarning().noquote() << "serraos-prova-06: tamanho do texto do sistema" << t << "pt";
        Q_EMIT textoMudou();
    }
}

void Paisagem::lerPreferencias()
{
    const KConfigGroup topo(m_pref, u"Topo"_s);
    const QString modo = topo.readEntry("Cor", u"auto"_s);
    const QString novoModo = (modo == u"branco"_s || modo == u"grafite"_s) ? modo : u"auto"_s;
    const int novoBranco = topo.readEntry("Branco", 2) == 1 ? 1 : 2;
    if (novoModo != m_modo || novoBranco != m_branco) {
        m_modo = novoModo;
        m_branco = novoBranco;
        ++m_revisao;
        Q_EMIT mudou();
    }
    const bool borda = topo.readEntry("SemLeituraBorda", true);
    const KConfigGroup diag(m_pref, u"Diagnostico"_s);
    const bool se = diag.readEntry("SemEfeitos", false), sc = diag.readEntry("SemClima", false);
    const bool sl = diag.readEntry("SemLeitura", false), dv = diag.readEntry("DevolverMemoria", false);
    if (sl != m_semLeitura || dv != m_devolver || borda != m_semLeituraBorda) {
        m_semLeitura = sl;
        m_devolver = dv;
        m_semLeituraBorda = borda;
        m_faixa = QImage();
        ++m_revisao;
        Q_EMIT mudou();
    }
    const KConfigGroup teste(m_pref, u"Teste"_s);
    const QString h = teste.readEntry("Hora"), t = teste.readEntry("Temperatura");
    if (h != m_horaTeste || t != m_temperaturaTeste || se != m_semEfeitos || sc != m_semClima) {
        m_horaTeste = h;
        m_temperaturaTeste = t;
        m_semEfeitos = se;
        m_semClima = sc;
        Q_EMIT testeMudou();
    }
}

bool Paisagem::eventFilter(QObject *alvo, QEvent *evento)
{
    if (alvo == qGuiApp && evento->type() == QEvent::ApplicationPaletteChange) {
        const bool escuro = qGray(qGuiApp->palette().window().color().rgb()) < 192;
        if (escuro != m_escuro) {
            m_escuro = escuro;
            agendar();
        }
    }
    return QObject::eventFilter(alvo, evento);
}

void Paisagem::agendar()
{
    m_espera.start();
}

QString Paisagem::resolverImagem(QString &erro, int &encaixe, QColor &cor) const
{
    KConfig plasma(arquivoDoPlasma(), KConfig::SimpleConfig);
    const KConfigGroup conts(&plasma, u"Containments"_s);
    QString imagem;
    bool achou = false;
    int melhorTela = 1 << 30;
    for (const QString &id : conts.groupList()) {
        const KConfigGroup c = conts.group(id);
        const QString plugin = c.readEntry("plugin");
        if (plugin != u"org.kde.plasma.folder"_s && plugin != u"org.kde.desktopcontainment"_s) {
            continue;
        }
        const int tela = c.readEntry("lastScreen", 0);
        if (tela > melhorTela) {
            continue;
        }
        if (c.readEntry("wallpaperplugin", u"org.kde.image"_s) != u"org.kde.image"_s) {
            erro = u"o papel de parede não é uma imagem (%1)"_s.arg(c.readEntry("wallpaperplugin"));
            continue;
        }
        const KConfigGroup g = c.group(u"Wallpaper"_s).group(u"org.kde.image"_s).group(u"General"_s);
        imagem = g.readEntry("Image");
        encaixe = g.readEntry("FillMode", 2);
        cor = g.readEntry("Color", QColor(Qt::black));
        melhorTela = tela;
        achou = true;
    }
    if (!achou) {
        if (erro.isEmpty()) {
            erro = u"área de trabalho não encontrada na configuração do Plasma"_s;
        }
        return {};
    }
    if (imagem.isEmpty()) {
        erro = u"papel de parede padrão do tema (caminho não gravado)"_s;
        return {};
    }

    QUrl url(imagem);
    QString fragmento = url.fragment();
    QString caminho = url.isLocalFile() ? url.toLocalFile() : imagem.section(u'#', 0, 0);
    if (!caminho.startsWith(u'/')) {
        // só o nome do pacote: procura nos diretórios de papéis de parede
        const QString achado = QStandardPaths::locate(QStandardPaths::GenericDataLocation, u"wallpapers/"_s + caminho, QStandardPaths::LocateDirectory);
        caminho = achado;
    }
    QFileInfo info(caminho);
    if (info.isFile()) {
        return info.absoluteFilePath();
    }
    if (!info.isDir()) {
        erro = u"imagem não encontrada: %1"_s.arg(imagem);
        return {};
    }
    // pacote de papel de parede: images/ e images_dark/ com vários tamanhos
    const bool escuro = fragmento.contains(u"dark"_s) || (m_escuro && !fragmento.contains(u"light"_s));
    QDir dir(info.absoluteFilePath() + (escuro ? u"/contents/images_dark"_s : u"/contents/images"_s));
    if (!dir.exists()) {
        dir.setPath(info.absoluteFilePath() + u"/contents/images"_s);
    }
    const QSize tela = m_telaDaFaixa.isValid() ? m_telaDaFaixa : QSize(2560, 1440);
    static const QRegularExpression tamanho(u"^(\\d+)x(\\d+)"_s);
    QString melhor;
    double nota = 1e9;
    for (const QFileInfo &f : dir.entryInfoList(QDir::Files)) {
        const auto m = tamanho.match(f.baseName());
        if (!m.hasMatch()) {
            if (melhor.isEmpty()) {
                melhor = f.absoluteFilePath();
            }
            continue;
        }
        const double w = m.captured(1).toDouble(), h = m.captured(2).toDouble();
        const double n = std::abs(std::log((w * h) / (double(tela.width()) * tela.height())))
            + 2 * std::abs(std::log((w / h) / (double(tela.width()) / tela.height())));
        if (n < nota) {
            nota = n;
            melhor = f.absoluteFilePath();
        }
    }
    if (melhor.isEmpty()) {
        erro = u"pacote sem imagens: %1"_s.arg(info.absoluteFilePath());
    }
    return melhor;
}

void Paisagem::recarregar()
{
    QString erro;
    Origem o;
    o.arquivo = resolverImagem(erro, o.encaixe, o.cor);
    o.escuro = m_escuro;
    // Só relê a imagem quando muda o que o Plasma mostra. O Plasma não recarrega um arquivo
    // regravado com o mesmo nome enquanto a configuração não muda; aqui também não: a cor
    // segue a imagem que está na tela. Trocar de papel (ou reiniciar a sessão) relê os dois.
    if (o == m_origem && !m_faixa.isNull()) {
        return;
    }
    m_origem = o;
    m_faixa = QImage();
    m_arquivo = o.arquivo;
    m_motivo = o.arquivo.isEmpty() ? erro : QString();
    ++m_revisao;
    Q_EMIT mudou();
}

bool Paisagem::montarFaixa(const QSize &tela)
{
    if (m_arquivo.isEmpty() || tela.isEmpty()) {
        return false;
    }
    m_motivoFaixa.clear();
    const int alturaFaixa = std::min(tela.height(), 128);
    QImageReader leitor(m_arquivo);
    leitor.setAutoTransform(true);
    const QSize orig = leitor.size();
    if (!orig.isValid()) {
        m_motivoFaixa = u"não consegui ler %1"_s.arg(m_arquivo);
        return false;
    }
    const QSizeF W = tela;
    QSize preferido;
    switch (m_origem.encaixe) {
    case 3: case 4: case 5:
        m_motivoFaixa = u"papel em ladrilho: não suportado na prova (use a cor manual)"_s;
        return false;
    case 6: // centralizado, tamanho original
        preferido = orig;
        break;
    case 0: // esticar
        preferido = tela;
        break;
    case 1: // caber inteira
        preferido = (orig.width() < tela.width() || orig.height() < tela.height()) ? orig : caber(W, orig).toSize();
        break;
    case 2: // cortar para preencher (padrão do Plasma)
    default:
        preferido = (orig.width() < tela.width() || orig.height() < tela.height()) ? orig : cobrir(W, orig).toSize();
        break;
    }
    leitor.setScaledSize(preferido);
    QImage tex;
    if (!leitor.read(&tex)) {
        m_motivoFaixa = u"não consegui ler %1"_s.arg(m_arquivo);
        return false;
    }
    const QSizeF T = tex.size();
    QRectF origemR, destinoR;
    switch (m_origem.encaixe) {
    case 6: {
        const qreal tw = std::min(W.width(), T.width()), th = std::min(W.height(), T.height());
        destinoR = QRectF(0.5 * (W.width() - tw), 0.5 * (W.height() - th), tw, th);
        const int sw = std::round(tw), sh = std::round(th);
        origemR = QRectF(std::floor(0.5 * (T.width() - sw)), std::floor(0.5 * (T.height() - sh)), sw, sh);
        break;
    }
    case 1: {
        const QSizeF t = caber(W, T);
        destinoR = QRectF((W.width() - t.width()) * 0.5, (W.height() - t.height()) * 0.5, t.width(), t.height());
        origemR = QRectF(QPointF(0, 0), T);
        break;
    }
    case 0:
        destinoR = QRectF(QPointF(0, 0), W);
        origemR = QRectF(QPointF(0, 0), T);
        break;
    case 2:
    default: {
        const QSize s = recortar(W, T).toSize();
        origemR = QRectF(std::floor((T.width() - s.width()) * 0.5), std::floor((T.height() - s.height()) * 0.5), s.width(), s.height());
        destinoR = QRectF(QPointF(0, 0), W);
        break;
    }
    }
    QImage faixa(tela.width(), alturaFaixa, QImage::Format_RGB32);
    faixa.fill(m_origem.cor.isValid() ? m_origem.cor : QColor(Qt::black));
    QPainter p(&faixa);
    p.setRenderHint(QPainter::SmoothPixmapTransform); // filtro linear, como o do Plasma
    p.drawImage(destinoR, tex, origemR);
    p.end();
    m_faixa = faixa;
    m_telaDaFaixa = tela;
    tex = QImage();
    if (m_devolver) {
        // diagnóstico r8: devolve ao sistema a memória livre da leitura (a imagem inteira na
        // resolução da tela só existe durante a leitura)
        malloc_trim(0);
    }
    return true;
}

QVariantMap Paisagem::avaliar(const QString &grupo, const QVariantList &celulas, qreal larguraTela, qreal alturaTela, qreal escalaTela)
{
    static const QColor corBranco(u"#FFFFFF"_s);
    // grafite aprovado e os passos até o preto puro
    static const QList<QColor> grafites{QColor(u"#1C1D20"_s), QColor(u"#141518"_s), QColor(u"#0E0F11"_s), QColor(u"#08090A"_s), QColor(u"#000000"_s)};
    static const QColor bordaEscura(u"#020E1C"_s); // a mesma família da sombra do branco
    static const QList<double> opacidades{0.5, 0.65, 0.8, 0.9, 1.0};

    QVariantMap r;
    const qreal e = escalaTela > 0 ? escalaTela : 1;
    const QSize tela(qRound(larguraTela * e), qRound(alturaTela * e));
    auto semLeitura = [&](const QString &motivo) {
        // origem inacessível ou dinâmica: comportamento previsível. Automático: branco 2 · Nítido
        // com uma borda escura discreta (o branco puro some numa cena clara). Escolha manual: a
        // cor escolhida, sem borda.
        const bool manual = m_modo != u"auto"_s;
        const bool comBorda = !manual && m_semLeituraBorda;
        r[u"disponivel"_s] = false;
        r[u"motivo"_s] = motivo;
        r[u"tinta"_s] = m_modo == u"grafite"_s ? u"grafite"_s : u"branco"_s;
        r[u"cor"_s] = m_modo == u"grafite"_s ? u"#1C1D20"_s : u"#FFFFFF"_s;
        r[u"acabamento"_s] = comBorda ? u"borda"_s : u"normal"_s;
        r[u"corBorda"_s] = comBorda ? u"#020E1C"_s : QString();
        r[u"opacidadeBorda"_s] = comBorda ? 0.65 : 0.0;
        r[u"aprovado"_s] = false;
        const QString linha = u"%1: sem leitura (%2): %3%4"_s.arg(grupo, motivo, r[u"tinta"_s].toString(),
                                                                  comBorda ? u" + borda #020E1C a 65%"_s : (manual ? u" (manual)"_s : QString()));
        if (m_ultimoRegistro.value(grupo) != linha) {
            m_ultimoRegistro[grupo] = linha;
            qWarning().noquote() << "serraos-prova-06:" << linha;
        }
        return r;
    };
    if (m_semLeitura) {
        return semLeitura(u"diagnóstico: leitura desligada"_s);
    }
    if (m_arquivo.isEmpty()) {
        return semLeitura(m_motivo);
    }
    if (m_faixa.isNull() || m_telaDaFaixa != tela) {
        if (!montarFaixa(tela)) {
            return semLeitura(m_motivoFaixa);
        }
    }

    std::vector<Celula> cs;
    for (const QVariant &v : celulas) {
        const QVariantMap m = v.toMap();
        const QRect area = QRectF(m.value(u"x"_s).toReal() * e, m.value(u"y"_s).toReal() * e, m.value(u"w"_s).toReal() * e, m.value(u"h"_s).toReal() * e)
                               .toAlignedRect()
                               .intersected(m_faixa.rect());
        if (area.isEmpty()) {
            continue;
        }
        Celula c;
        c.nome = m.value(u"nome"_s).toString();
        c.limite = m.value(u"limite"_s, 4.5).toDouble();
        for (int j = area.top(); j <= area.bottom(); ++j) {
            const QRgb *linha = reinterpret_cast<const QRgb *>(m_faixa.constScanLine(j));
            for (int i = area.left(); i <= area.right(); ++i) {
                c.px.push_back(linha[i]);
                c.l.push_back(luminancia(linha[i]));
            }
        }
        cs.push_back(std::move(c));
    }
    if (cs.empty()) {
        return semLeitura(u"grupo fora da faixa lida"_s);
    }

    QColor cor = corBranco;
    QString tinta = u"branco"_s, acabamento = u"normal"_s;
    QColor corBorda;
    double opacidade = 0;
    bool aprovado = false;
    std::vector<Nota> notas;

    const auto nBranco = notasDoTom(cs, 1.0);
    const auto nGrafite = notasDoTom(cs, luminanciaDe(grafites[0]));
    if (m_modo != u"auto"_s) {
        const bool b = m_modo == u"branco"_s;
        tinta = m_modo;
        cor = b ? corBranco : grafites[0];
        notas = b ? nBranco : nGrafite;
        aprovado = passa(cs, notas);
    } else {
        const bool pb = passa(cs, nBranco), pg = passa(cs, nGrafite);
        if (pb || pg) {
            // uma das cores habituais atende: acabamento aprovado (se as duas, a de mais folga)
            const bool b = pb && (!pg || folga(cs, nBranco) >= folga(cs, nGrafite));
            tinta = b ? u"branco"_s : u"grafite"_s;
            cor = b ? corBranco : grafites[0];
            notas = b ? nBranco : nGrafite;
            aprovado = true;
        } else {
            // grafite mais escuro, passo a passo, até o preto puro
            for (int i = 1; i < grafites.size() && !aprovado; ++i) {
                const auto n = notasDoTom(cs, luminanciaDe(grafites[i]));
                if (passa(cs, n)) {
                    tinta = u"grafite"_s;
                    cor = grafites[i];
                    notas = n;
                    acabamento = u"escurecido"_s;
                    aprovado = true;
                }
            }
            if (!aprovado) {
                // nenhum tom único: o melhor tom com uma borda externa fina da cor oposta
                double melhor = folga(cs, nBranco);
                cor = corBranco;
                for (const QColor &g : grafites) {
                    const double f = folga(cs, notasDoTom(cs, luminanciaDe(g)));
                    if (f > melhor) {
                        melhor = f;
                        cor = g;
                    }
                }
                const bool b = cor == corBranco;
                tinta = b ? u"branco"_s : u"grafite"_s;
                corBorda = b ? bordaEscura : corBranco;
                acabamento = u"borda"_s;
                const double lt = luminanciaDe(cor);
                for (double a : opacidades) {
                    const auto n = notasDaBorda(cs, lt, corBorda, a);
                    opacidade = a;
                    notas = n;
                    if (passa(cs, n)) {
                        aprovado = true;
                        break;
                    }
                }
            }
        }
    }

    QVariantList detalhes;
    QStringList partes;
    for (size_t i = 0; i < cs.size(); ++i) {
        detalhes.append(QVariantMap{{u"nome"_s, cs[i].nome}, {u"p5"_s, notas[i].p5}, {u"pior"_s, notas[i].pior}, {u"limite"_s, cs[i].limite}});
        partes << u"%1 p5 %2 pior %3%4"_s.arg(cs[i].nome)
                      .arg(notas[i].p5, 0, 'f', 2)
                      .arg(notas[i].pior, 0, 'f', 2)
                      .arg(notas[i].p5 < cs[i].limite ? u" (abaixo de %1)"_s.arg(cs[i].limite, 0, 'f', 1) : QString());
    }
    r[u"disponivel"_s] = true;
    r[u"tinta"_s] = tinta;
    r[u"cor"_s] = cor.name(QColor::HexRgb).toUpper();
    r[u"acabamento"_s] = acabamento;
    r[u"corBorda"_s] = corBorda.isValid() ? corBorda.name(QColor::HexRgb).toUpper() : QString();
    r[u"opacidadeBorda"_s] = opacidade;
    r[u"aprovado"_s] = aprovado;
    r[u"celulas"_s] = detalhes;
    r[u"arquivo"_s] = m_arquivo;

    const QString linha = u"%1: %2 %3 %4%5 · %6 · %7 · %8"_s.arg(grupo, tinta, cor.name().toUpper(), acabamento,
                                                                acabamento == u"borda"_s ? u" %1 a %2%"_s.arg(corBorda.name().toUpper()).arg(qRound(opacidade * 100)) : QString(),
                                                                aprovado ? u"atende"_s : u"NÃO atende"_s, partes.join(u"; "_s), QFileInfo(m_arquivo).fileName());
    if (m_ultimoRegistro.value(grupo) != linha) {
        m_ultimoRegistro[grupo] = linha;
        qWarning().noquote() << "serraos-prova-06:" << linha;
    }
    return r;
}
