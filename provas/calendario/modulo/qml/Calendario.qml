// SerraOS — prova do calendário (Estudo 01, aprovado por Fernando em 26/12/2026). Três níveis: dias, meses e
// anos. A conta de datas é a do próprio Qt (Date e Qt.locale): primeiro dia da semana e nomes vêm das
// preferências regionais. Não consulta agendas. Fechado, não faz nada.
import QtQuick
import QtQuick.Window
import org.serraos.controle

Item {
    id: raiz

    property bool escuro: false
    property bool comVidro: false
    property real transparencia: 0
    property real escala: 1
    property date dataDeHoje: new Date()        // do relógio nativo do Plasma
    property bool peloTeclado: false            // o anel de foco só aparece para quem usa o teclado
    readonly property real raio: 20 * escala
    signal pedirFechar(string motivo)

    readonly property Cores cores: Cores { escuro: raiz.escuro }
    readonly property color corEscolha: escuro ? "#A5D4FF" : "#175E91"
    readonly property color corSobreEscolha: escuro ? "#112337" : "#FFFFFF"
    readonly property color corHoje: escuro ? "#ACD6FF" : "#174970"
    readonly property color corVizinho: escuro ? "#BCC9D6" : "#48535E"
    readonly property color corSemana: escuro ? "#D6DFE8" : "#48535E"

    // ---------------------------------------------------------------- datas (sempre ao meio-dia)
    readonly property var local: Qt.locale()
    readonly property int primeiroDia: local.firstDayOfWeek % 7       // 0 = domingo
    function diaEm(a, m, d) { return new Date(a, m, d, 12) }
    function mesma(a, b) { return a.getTime() === b.getTime() }
    function mais(d, n) { return diaEm(d.getFullYear(), d.getMonth(), d.getDate() + n) }
    function limitar(d) {
        const a = diaEm(1000, 0, 1), b = diaEm(9999, 11, 31)
        return d < a ? a : d > b ? b : d
    }
    // o dia preferido, ou o último do mês quando ele não existe (31 de janeiro → 28 de fevereiro)
    function caber(a, m, d) { return limitar(diaEm(a, m, Math.min(d, diaEm(a, m + 1, 0).getDate()))) }

    property int modo: 0                        // 0 dias, 1 meses, 2 anos
    property date hoje: diaEm(dataDeHoje.getFullYear(), dataDeHoje.getMonth(), dataDeHoje.getDate())
    property date escolhida: hoje
    property date vista: hoje                   // o mês (ou ano) à mostra
    property int preferido: 1                   // dia que as setas do cabeçalho tentam manter
    readonly property int ano: vista.getFullYear()
    readonly property int mes: vista.getMonth()
    readonly property int inicioDosAnos: 12 * Math.floor(ano / 12)
    readonly property int antes: (diaEm(ano, mes, 1).getDay() - primeiroDia + 7) % 7
    readonly property int quantos: Math.max(35, 7 * Math.ceil((antes + diaEm(ano, mes + 1, 0).getDate()) / 7))

    property date hojeAntes
    Component.onCompleted: hojeAntes = hoje
    onHojeChanged: {                            // virada do dia ou mudança de fuso com o calendário aberto
        if (mesma(hoje, hojeAntes)) return
        const acompanha = mesma(hojeAntes, escolhida)
        hojeAntes = hoje
        if (!acompanha) return                  // outra data, escolhida de propósito, fica
        if (modo > 0) { escolhida = hoje; return }
        escolher(hoje)
    }

    function escolher(d, manterPreferido) {
        modo = 0
        escolhida = limitar(d)
        vista = escolhida
        if (!manterPreferido) preferido = escolhida.getDate()
    }
    function irParaHoje() { escolher(hoje) }
    function mover(n) {
        if (modo === 0) escolher(caber(ano, mes + n, preferido), true)
        else vista = caber(ano + n * (modo === 1 ? 1 : 12), mes, preferido)
    }
    function titulo() {
        if (modo === 2) { vista = escolhida; modo = 0 } else modo += 1
    }
    function recuar() {
        if (modo === 0) { pedirFechar("Esc"); return }
        modo -= 1
        if (modo === 0) vista = escolhida
        focarEscolhida()
    }

    // ---------------------------------------------------------------- textos
    function maiuscula(t) { return t.charAt(0).toUpperCase() + t.slice(1) }
    function curto(t) { return maiuscula(t.replace(/\.$/, "")) }
    function nomeDoMes(m) { return maiuscula(local.standaloneMonthName(m, Locale.LongFormat)) }
    // por extenso, no formato da região do perfil; no rodapé, sem o ano (o cabeçalho já o mostra)
    readonly property string formato: local.dateFormat(Locale.LongFormat)
    readonly property string semAno: {
        const f = formato.replace(/y+'?年'?/, "").replace(/(,|\s'(de|del|of)')?\s*y+/, "")
        return /y/.test(f) || f.length < 4 ? formato : f
    }
    function porExtenso(d, comAno) { return d.toLocaleDateString(local, comAno ? formato : semAno) }
    readonly property string cabecalho: modo === 0 ? nomeDoMes(mes) + " " + ano : modo === 1 ? String(ano)
        : Math.max(1000, inicioDosAnos) + " – " + Math.min(9999, inicioDosAnos + 11)

    readonly property string rodape: modo === 2 ? "Escolha o ano" : modo === 1 ? "Escolha o mês"
        : (mesma(hoje, escolhida) ? "Hoje · " : "") + porExtenso(escolhida, false)

    // ---------------------------------------------------------------- foco e teclado
    function nomeDoFoco() {
        const i = raiz.Window.window ? raiz.Window.window.activeFocusItem : null
        return i && i.nome !== undefined ? i.nome : "nenhum"
    }
    function focarEscolhida() { Qt.callLater(focarAgora) }
    function focarAgora() {
        const casas = modo === 0 ? dias : outros
        for (let i = 0; i < casas.count; ++i) {
            const c = casas.itemAt(i)
            if (c && c.visible && c.escolhida) { c.forceActiveFocus(Qt.OtherFocusReason); return }
        }
    }
    function naGrade() {
        for (const casas of [dias, outros])
            for (let i = 0; i < casas.count; ++i) if (casas.itemAt(i) && casas.itemAt(i).activeFocus) return true
        return false
    }
    // com o foco na grade, ele segue a data escolhida mesmo quando o clique foi no cabeçalho
    onVistaChanged: if (naGrade()) focarEscolhida()
    onModoChanged: if (naGrade()) focarEscolhida()
    function abrir(comTeclado) {
        peloTeclado = comTeclado
        irParaHoje()
        focarEscolhida()
    }
    Keys.onPressed: (ev) => {
        peloTeclado = true
        if (ev.key === Qt.Key_Escape) { ev.accepted = true; recuar(); return }
        if (!naGrade()) return
        const passo = ({ [Qt.Key_Left]: -1, [Qt.Key_Right]: 1, [Qt.Key_Up]: modo ? -3 : -7, [Qt.Key_Down]: modo ? 3 : 7 })[ev.key]
        if (ev.key === Qt.Key_Space || ev.key === Qt.Key_Return || ev.key === Qt.Key_Enter) {
            ev.accepted = true
            if (!ev.isAutoRepeat && modo > 0) acionarOutro(modo === 1 ? mes : ano - inicioDosAnos)
        } else if (passo !== undefined) {
            ev.accepted = true
            if (modo === 0) escolher(mais(escolhida, passo))
            else vista = caber(ano + (modo === 2 ? passo : 0), mes + (modo === 1 ? passo : 0), preferido)
        } else if (ev.key === Qt.Key_PageUp || ev.key === Qt.Key_PageDown) {
            ev.accepted = true
            mover((ev.key === Qt.Key_PageUp ? -1 : 1) * ((ev.modifiers & Qt.ShiftModifier) && modo === 0 ? 12 : 1))
        } else if (modo === 0 && (ev.key === Qt.Key_Home || ev.key === Qt.Key_End)) {
            ev.accepted = true
            const n = (escolhida.getDay() - primeiroDia + 7) % 7
            escolher(mais(escolhida, ev.key === Qt.Key_Home ? -n : 6 - n))
        } else {
            return
        }
        focarEscolhida()
    }
    function acionarOutro(i) {
        if (modo === 1) escolher(caber(ano, i, preferido), true)
        else { vista = caber(inicioDosAnos + i, mes, preferido); modo = 1 }
        focarEscolhida()
    }

    // ---------------------------------------------------------------- medidas do estudo, a 100%
    readonly property real lateral: 18 * escala
    readonly property real alturaDaGrade: modo === 0 ? 26 * escala + quantos / 7 * 37 * escala : 210 * escala
    implicitWidth: 352 * escala
    implicitHeight: grade.y + alturaDaGrade + 14 * escala + 32 * escala + 15 * escala
    readonly property real alturaMaxima: (18 - 2 + 31 + 14 + 26 + 6 * 37 + 14 + 32 + 15) * escala

    Accessible.role: Accessible.Pane
    Accessible.name: "Calendário"

    MaterialCalendario {
        anchors.fill: parent
        raio: raiz.raio
        cores: raiz.cores
        comVidro: raiz.comVidro
        transparencia: raiz.transparencia
    }
    // cliques no vão entre os botões não chegam ao que está atrás
    MouseArea { anchors.fill: parent; onPressed: raiz.peloTeclado = false }

    Item {
        id: cima
        x: raiz.lateral - 5 * raiz.escala
        y: 16 * raiz.escala
        width: raiz.width - x - raiz.lateral
        height: 31 * raiz.escala
        BotaoCalendario {
            id: periodo
            painel: raiz
            texto: raiz.cabecalho
            nome: raiz.cabecalho + ". " + ["Escolher mês", "Escolher ano", "Voltar aos dias"][raiz.modo]
            desenho: "M5 8 L10 13 L15 8"
            caixa: 20
            tamanhoDesenho: 13
            opacidadeDesenho: 0.8
            girar: raiz.modo === 2 ? 180 : 0
            recuo: 6
            tamanhoTexto: 17
            peso: 635
            entreletras: -0.45
            onAcionado: (t) => { raiz.titulo(); if (t) raiz.focarEscolhida() }
        }
        Row {
            anchors.right: parent.right
            spacing: 3 * raiz.escala
            BotaoCalendario {
                painel: raiz
                texto: "Hoje"
                nome: "Hoje, " + raiz.porExtenso(raiz.hoje, true)
                recuo: 10
                fundo: raiz.cores.sobre
                onAcionado: raiz.irParaHoje()
            }
            Item { width: 0.001; height: 1 }    // o estudo dá 3 px a mais depois de "Hoje"
            BotaoCalendario {
                painel: raiz
                nome: ["Mês anterior", "Ano anterior", "12 anos anteriores"][raiz.modo]
                desenho: "M15 6 L9 12 L15 18"
                onAcionado: raiz.mover(-1)
            }
            BotaoCalendario {
                painel: raiz
                nome: ["Próximo mês", "Próximo ano", "12 anos seguintes"][raiz.modo]
                desenho: "M9 6 L15 12 L9 18"
                onAcionado: raiz.mover(1)
            }
        }
    }

    Item {
        id: grade
        x: raiz.lateral
        y: cima.y + cima.height + (raiz.modo === 0 ? 14 : 18) * raiz.escala
        width: raiz.width - 2 * raiz.lateral
        height: raiz.alturaDaGrade
        readonly property real coluna: width / 7

        Repeater {
            model: 7
            Text {
                required property int index
                visible: raiz.modo === 0
                x: index * grade.coluna
                y: 4 * raiz.escala
                width: grade.coluna
                horizontalAlignment: Text.AlignHCenter
                text: raiz.curto(raiz.local.standaloneDayName((raiz.primeiroDia + index) % 7, Locale.ShortFormat))
                color: raiz.corSemana
                font.pixelSize: Math.round(12 * raiz.escala)
                font.weight: 620
                Accessible.ignored: true
            }
        }
        Repeater {
            id: dias
            model: 42
            CasaCalendario {
                id: dia
                required property int index
                readonly property date quando: raiz.diaEm(raiz.ano, raiz.mes, 1 + index - raiz.antes)
                painel: raiz
                visible: raiz.modo === 0 && index < raiz.quantos
                width: 35 * raiz.escala
                height: 34 * raiz.escala
                x: (index % 7 + 0.5) * grade.coluna - width / 2
                y: 26 * raiz.escala + 3 * raiz.escala + Math.floor(index / 7) * 37 * raiz.escala
                texto: String(quando.getDate())
                nome: raiz.porExtenso(quando, true)
                escolhida: raiz.modo === 0 && raiz.mesma(quando, raiz.escolhida)
                atual: raiz.mesma(quando, raiz.hoje)
                apagada: quando.getMonth() !== raiz.mes
                fora: quando.getFullYear() < 1000 || quando.getFullYear() > 9999
                onAcionada: { raiz.escolher(quando); raiz.focarEscolhida() }
            }
        }
        Repeater {
            id: outros
            model: 12
            CasaCalendario {
                required property int index
                readonly property int valor: raiz.modo === 2 ? raiz.inicioDosAnos + index : index
                painel: raiz
                visible: raiz.modo > 0
                width: (grade.width - 16 * raiz.escala) / 3
                height: (210 - 24) / 4 * raiz.escala
                x: index % 3 * (width + 8 * raiz.escala)
                y: Math.floor(index / 3) * (height + 8 * raiz.escala)
                texto: raiz.modo === 2 ? String(valor) : raiz.curto(raiz.local.standaloneMonthName(index, Locale.ShortFormat))
                nome: raiz.modo === 2 ? String(valor) : raiz.nomeDoMes(index) + " de " + raiz.ano
                escolhida: raiz.modo === 2 ? valor === raiz.ano : raiz.modo === 1 && index === raiz.mes
                atual: raiz.modo === 2 ? valor === raiz.hoje.getFullYear() : raiz.ano === raiz.hoje.getFullYear() && index === raiz.hoje.getMonth()
                fora: raiz.modo === 2 && (valor < 1000 || valor > 9999)
                onAcionada: raiz.acionarOutro(index)
            }
        }
    }

    Rectangle {
        x: raiz.lateral + 3 * raiz.escala
        y: grade.y + grade.height + 14 * raiz.escala
        width: raiz.width - 2 * x
        height: 1
        color: raiz.cores.linha
    }
    Text {
        x: raiz.lateral + 3 * raiz.escala
        y: grade.y + grade.height + 28 * raiz.escala
        width: raiz.width - 2 * x
        horizontalAlignment: Text.AlignHCenter
        elide: Text.ElideRight
        text: raiz.rodape
        color: raiz.cores.apoio
        font.pixelSize: Math.round(13 * raiz.escala)
        Accessible.role: Accessible.StaticText
        Accessible.name: text
    }
}
