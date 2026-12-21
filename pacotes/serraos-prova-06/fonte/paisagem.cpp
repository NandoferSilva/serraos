#include "paisagem.h"

#include <KConfig>
#include <KConfigGroup>
#include <KSharedConfig>

#include <QDir>
#include <QFileInfo>
#include <QGuiApplication>
#include <QImageReader>
#include <QPainter>
#include <QPalette>
#include <QRegularExpression>
#include <QStandardPaths>
#include <QUrl>

#include <algorithm>
#include <cmath>

using namespace Qt::StringLiterals;

namespace
{
QString arquivoDoPlasma()
{
    return QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation) + u"/plasma-org.kde.plasma.desktop-appletsrc"_s;
}
QString arquivoDaPreferencia()
{
    return QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation) + u"/serraos-topo-livrerc"_s;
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
} // namespace

Paisagem::Paisagem(QObject *parent)
    : QObject(parent)
{
    m_espera.setSingleShot(true);
    m_espera.setInterval(350);
    connect(&m_espera, &QTimer::timeout, this, &Paisagem::recarregar);

    const QString cfg = QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation);
    m_vigia.addPath(cfg); // gravação atômica troca o arquivo: o diretório avisa
    for (const QString &f : {arquivoDoPlasma(), arquivoDaPreferencia()}) {
        if (QFileInfo::exists(f)) {
            m_vigia.addPath(f);
        }
    }
    connect(&m_vigia, &QFileSystemWatcher::fileChanged, this, &Paisagem::agendar);
    connect(&m_vigia, &QFileSystemWatcher::directoryChanged, this, [this] {
        for (const QString &f : {arquivoDoPlasma(), arquivoDaPreferencia()}) {
            if (QFileInfo::exists(f) && !m_vigia.files().contains(f)) {
                m_vigia.addPath(f);
                agendar();
            }
        }
    });
    // tema claro/escuro muda a paleta do processo inteiro (e a imagem de dia/noite)
    qGuiApp->installEventFilter(this);
    m_escuro = qGray(qGuiApp->palette().window().color().rgb()) < 192;
    recarregar();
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
    KConfig pref(arquivoDaPreferencia(), KConfig::SimpleConfig);
    const QString modo = KConfigGroup(&pref, u"Topo"_s).readEntry("Cor", u"auto"_s);
    m_modo = (modo == u"branco"_s || modo == u"grafite"_s) ? modo : u"auto"_s;
    m_branco = KConfigGroup(&pref, u"Topo"_s).readEntry("Branco", 2) == 1 ? 1 : 2;

    QString erro;
    int encaixe = 2;
    QColor cor;
    const QString arquivo = resolverImagem(erro, encaixe, cor);
    m_faixa = QImage(); // refeita no tamanho da tela no próximo pedido
    m_arquivo = arquivo;
    m_encaixe = encaixe;
    m_cor = cor;
    m_motivo = arquivo.isEmpty() ? erro : QString();
    ++m_revisao;
    Q_EMIT mudou();
}

bool Paisagem::montarFaixa(const QSize &tela)
{
    if (m_arquivo.isEmpty() || tela.isEmpty()) {
        return false;
    }
    const int alturaFaixa = std::min(tela.height(), 96);
    QImageReader leitor(m_arquivo);
    leitor.setAutoTransform(true);
    const QSize orig = leitor.size();
    if (!orig.isValid()) {
        m_motivo = u"não consegui ler %1"_s.arg(m_arquivo);
        return false;
    }
    const double W = tela.width(), H = tela.height(), iw = orig.width(), ih = orig.height();
    QRectF alvo; // onde a imagem inteira fica na tela
    switch (m_encaixe) {
    case 0: // esticar
        alvo = QRectF(0, 0, W, H);
        break;
    case 1: { // caber inteira
        const double s = std::min(W / iw, H / ih);
        alvo = QRectF((W - iw * s) / 2, (H - ih * s) / 2, iw * s, ih * s);
        break;
    }
    case 6: // centralizada no tamanho original
        alvo = QRectF((W - iw) / 2, (H - ih) / 2, iw, ih);
        break;
    case 2: // cortar para preencher (padrão do Plasma)
    default: {
        if (m_encaixe != 2) {
            m_motivo = u"encaixe do papel de parede não suportado (%1)"_s.arg(m_encaixe);
            return false;
        }
        const double s = std::max(W / iw, H / ih);
        alvo = QRectF((W - iw * s) / 2, (H - ih * s) / 2, iw * s, ih * s);
        break;
    }
    }
    const double s = alvo.width() / iw;
    QImage faixa(tela.width(), alturaFaixa, QImage::Format_RGB32);
    faixa.fill(m_cor.isValid() ? m_cor : QColor(Qt::black));
    // só o pedaço da imagem que cai na faixa de cima, já reduzido ao tamanho da tela
    const QRectF visivel = alvo.intersected(QRectF(0, 0, W, alturaFaixa));
    if (!visivel.isEmpty()) {
        const QRect fonte = QRectF((visivel.x() - alvo.x()) / s, (visivel.y() - alvo.y()) / s, visivel.width() / s, visivel.height() / s)
                                .toAlignedRect()
                                .intersected(QRect(QPoint(0, 0), orig));
        leitor.setClipRect(fonte);
        leitor.setScaledSize(QSize(std::max(1, qRound(fonte.width() * s)), std::max(1, qRound(fonte.height() * s))));
        QImage pedaco;
        if (!leitor.read(&pedaco)) {
            m_motivo = u"não consegui ler %1"_s.arg(m_arquivo);
            return false;
        }
        QPainter p(&faixa);
        p.drawImage(QPointF(alvo.x() + fonte.x() * s, alvo.y() + fonte.y() * s), pedaco);
    }
    m_faixa = faixa;
    m_telaDaFaixa = tela;
    return true;
}

QVariantMap Paisagem::analisar(qreal x, qreal y, qreal largura, qreal altura, qreal larguraTela, qreal alturaTela, qreal limite)
{
    QVariantMap r;
    static const double lBranco = 1.0;
    static const double lGrafite = luminanciaDe(QColor(u"#1C1D20"_s));
    static const double lGrafiteFundo = luminanciaDe(QColor(u"#061422"_s));
    const QSize tela(qRound(larguraTela), qRound(alturaTela));
    if (m_faixa.isNull() || m_telaDaFaixa != tela) {
        if (!montarFaixa(tela)) {
            r[u"disponivel"_s] = false;
            r[u"motivo"_s] = m_motivo;
            r[u"tinta"_s] = m_modo == u"grafite"_s ? u"grafite"_s : u"branco"_s;
            r[u"guarda"_s] = u"normal"_s;
            return r;
        }
    }
    const QRect area = QRectF(x, y, largura, altura).toAlignedRect().intersected(m_faixa.rect());
    if (area.isEmpty()) {
        r[u"disponivel"_s] = false;
        r[u"motivo"_s] = u"área fora da faixa lida"_s;
        return r;
    }
    std::vector<double> ls;
    ls.reserve(area.width() * area.height());
    for (int j = area.top(); j <= area.bottom(); ++j) {
        const QRgb *linha = reinterpret_cast<const QRgb *>(m_faixa.constScanLine(j));
        for (int i = area.left(); i <= area.right(); ++i) {
            ls.push_back(luminancia(linha[i]));
        }
    }
    std::sort(ls.begin(), ls.end());
    const double lo = ls[size_t(ls.size() * 0.05)], hi = ls[std::min(ls.size() - 1, size_t(ls.size() * 0.95))], med = ls[ls.size() / 2];
    const double minimo = ls.front(), maximo = ls.back();
    const double cBranco = (lBranco + 0.05) / (hi + 0.05);
    const double cGrafite = (lo + 0.05) / (lGrafite + 0.05);
    QString tinta;
    if (m_modo != u"auto"_s) {
        tinta = m_modo;
    } else if (std::abs(cBranco - cGrafite) > 0.16) {
        tinta = cBranco > cGrafite ? u"branco"_s : u"grafite"_s;
    } else {
        tinta = med < 0.19 ? u"branco"_s : u"grafite"_s;
    }
    const bool branco = tinta == u"branco"_s;
    // mesmas regras da prévia: "borda" quando nem a melhor tinta chega ao limite; "funda" quando
    // o fundo tem partes claras (o grafite passa a #061422)
    QString guarda = u"normal"_s;
    if ((branco ? cBranco : cGrafite) < limite) {
        guarda = u"borda"_s;
    } else if (lo < 0.25) {
        guarda = u"funda"_s;
    }
    const double lTinta = branco ? lBranco : (guarda == u"funda"_s ? lGrafiteFundo : lGrafite);
    r[u"disponivel"_s] = true;
    r[u"tinta"_s] = tinta;
    r[u"guarda"_s] = guarda;
    r[u"lo"_s] = lo;
    r[u"mediana"_s] = med;
    r[u"hi"_s] = hi;
    r[u"minimo"_s] = minimo;
    r[u"maximo"_s] = maximo;
    r[u"contrasteBranco"_s] = cBranco;
    r[u"contrasteGrafite"_s] = cGrafite;
    // pior pixel da área para a tinta escolhida (não só o percentil)
    r[u"piorPixel"_s] = branco ? (lTinta + 0.05) / (maximo + 0.05) : (minimo + 0.05) / (lTinta + 0.05);
    r[u"arquivo"_s] = m_arquivo;
    return r;
}
