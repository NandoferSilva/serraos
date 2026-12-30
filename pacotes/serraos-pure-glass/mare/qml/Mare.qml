// SerraOS — o progresso de um aplicativo na Dock, com o desenho da Maré. O Plasma continua dono de tudo: do valor, da soma das tarefas, da
// contagem e de quando mostrar. Aqui se encobre só a barra verde dele e se desenha, no mesmo lugar (sobre o fundo e atrás do ícone), a água.
//
// O PONTO DE INTEGRAÇÃO: o Loader de "TaskProgressOverlay.qml", dentro do item da tarefa. Os nomes são conferidos antes; se faltar algum numa
// versão nova do Plasma, ou se a placa de vídeo recusar o desenho, a barra do Plasma aparece como sempre.
import QtQuick
import QtQuick.Window
import org.kde.kirigami as Kirigami

Item {
    id: raiz
    required property Item tarefa
    property Item carregador: null
    property var tarefas: null                // Tarefas.qml, ou null: sem ela não se sabe da pausa
    property bool escuro: false
    readonly property int passo: 33                    // milissegundos entre quadros: 30 por segundo, como na referência, com o reflexo ou o nível em movimento
    readonly property int calmo: 50                    // e 20 por segundo quando só a onda anda: ela avança menos de um ponto por quadro
    readonly property bool sereno: Kirigami.Units.longDuration < 2      // animações desligadas no Plasma

    readonly property QtObject dados: tarefa.smartLauncherItem || null
    readonly property int valor: dados ? dados.progress : -1
    readonly property bool pedida: dados !== null && dados.progressVisible && valor >= 0 && valor <= 100
    readonly property string quem: String(tarefa.appId || "").replace(/\.desktop$/, "")
    readonly property bool serve: carregador !== null && dados !== null && !recusado && GraphicsInfo.api !== GraphicsInfo.Software && GraphicsInfo.api !== GraphicsInfo.Unknown
    property bool recusado: false

    // ---- a barra do Plasma, encoberta só enquanto a nossa serve
    Binding {
        target: raiz.carregador ? raiz.carregador.item : null
        property: "opacity"
        value: 0
        when: !raiz.solta && raiz.serve && raiz.pedida && raiz.carregador.item !== null
        restoreMode: Binding.RestoreBindingOrValue
    }
    // A saída é na hora, e uma vez só: a destruição vem depois, quando outra água já pode estar no lugar. Um Binding destruído não devolve o valor
    property bool solta: false
    function soltar() { if (solta) return; solta = true; relogio.stop(); visible = false; if (carregador && carregador.item) carregador.item.opacity = 1 }
    Component.onDestruction: soltar()

    // ---- o que se vê
    property real nivel: 0
    property real alvo: 0
    property string estado: "nada"            // nada · cheia · saindo
    property string situacao: "?"             // andando · pausada · ? (não se sabe)
    property real onda: 0
    property real volta: volteio              // o relógio do reflexo: 1060 de travessia e 2090 de intervalo; começa pelo intervalo
    property real brilho: 0
    property real sumico: 0
    property double ate: 0                    // até quando o movimento vale, depois do último avanço de verdade
    property bool oculta: false
    property bool coberta: false              // uma janela em tela cheia na frente: o KWin ainda pede quadros, mas ninguém vê
    readonly property bool longe: oculta || coberta
    onCobertaChanged: coberta ? recolher() : acordar()
    readonly property int travessia: 1060
    readonly property int volteio: 3150

    function conferir() {
        situacao = pedida && tarefas ? tarefas.situacao(quem, valor) : "?"
        if (estado === "saindo" && tarefas && tarefas.fim(quem) === "concluída") alvo = 1
        acordar()
    }
    Connections { target: raiz.tarefas; function onMudou() { if (raiz.estado !== "nada") raiz.conferir() } }

    // O Plasma manda o zero e o "não mostrar" na mesma mensagem, um depois do outro: espera-se a mensagem inteira
    onValorChanged: {
        if ((sereno || longe) && estado === "cheia" && pedida) nivel = alvo = valor / 100      // sem movimento, na mesma hora que a do Plasma: um quadro só
        Qt.callLater(ler)
    }
    onPedidaChanged: Qt.callLater(ler)
    onServeChanged: Qt.callLater(ler)
    Component.onCompleted: Qt.callLater(ler)
    function ler() {
        const agora = Date.now()
        if (pedida && serve) {
            const v = valor / 100
            if (estado !== "cheia") { estado = "cheia"; sumico = 0; nivel = v; onda = 0; volta = travessia; ate = agora + 4500 }
            else if (v !== lido) ate = agora + 4500
            lido = v
            alvo = v
            ultimoAvanco = agora
            conferir()
        } else if (estado === "cheia") {
            // o fim: some do ponto em que está. Só vai a 100% se o Plasma disser que acabou sem erro
            if (sereno || longe || !serve || nivel <= 0) { estado = "nada"; brilho = 0; return }
            estado = "saindo"; sumico = 0
            conferir()
        }
    }
    property double ultimoAvanco: 0
    property real lido: 0
    // Com o estado da tarefa conhecido, move-se enquanto ela anda, e repousa se passar meio minuto sem avanço. Sem ele, só por 4,5 s depois de cada avanço
    function movendo(agora) { return !sereno && !longe && estado === "cheia" && situacao !== "pausada" && (agora < ate || (situacao === "andando" && agora - ultimoAvanco < 30000)) }

    // ---- um relógio só. Para quando não há o que mover
    property double antes: 0
    property double quadro: 0                 // quando a janela mostrou o último quadro
    function acordar() {
        if (sereno) {
            nivel = alvo; brilho = 0
            return
        }
        if (longe) nivel = alvo
        else if (!relogio.running && (movendo(Date.now()) || estado === "saindo" || nivel !== alvo || brilho > 0)) { antes = quadro = Date.now(); relogio.start() }
    }
    function recolher() {
        relogio.stop()
        nivel = alvo; brilho = 0; volta = travessia
        if (estado === "saindo") estado = "nada"
    }
    onSerenoChanged: if (estado === "saindo") estado = "nada"; else acordar()
    Timer { id: relogio; interval: raiz.brilho > 0 || raiz.nivel !== raiz.alvo || raiz.estado === "saindo" ? raiz.passo : raiz.calmo; repeat: true; onTriggered: raiz.andar() }
    // Com a Dock escondida ou coberta, o KWin para de pedir quadros: o movimento para junto e volta no primeiro quadro novo
    Connections {
        target: raiz.estado !== "nada" ? raiz.Window.window : null
        ignoreUnknownSignals: true
        function onFrameSwapped() { raiz.quadro = Date.now(); if (raiz.oculta) { raiz.oculta = false; raiz.acordar() } }
    }
    function andar() {
        const agora = Date.now(), dt = Math.min(agora - antes, 90)
        antes = agora
        if (agora - quadro > 1000) {
            oculta = true
            recolher()
            return
        }
        const falta = alvo - nivel
        nivel = Math.abs(falta) < 0.002 ? alvo : nivel + falta * (1 - Math.exp(-dt / 130))
        const anda = movendo(agora)
        if (anda || estado === "saindo") onda = (onda + dt * 0.0028) % 251.32741228718345     // 80 π: as duas ondas fecham juntas
        if (anda) {
            volta = (volta + dt) % volteio
            brilho = volta < travessia ? 0.69 * Math.max(0, Math.min(1, (nivel - 0.16) / 0.09)) : 0
        } else if (brilho > 0) {
            brilho = Math.max(0, brilho - dt / 260)
            if (brilho === 0) volta = travessia
        }
        if (estado === "saindo") { sumico += dt; if (sumico >= 320) { estado = "nada"; brilho = 0 } }
        if (!anda && estado !== "saindo" && nivel === alvo && brilho === 0) relogio.stop()
    }

    // ---- o lugar: 60 x 52 numa Dock de 64, a 3 do alto e com 9 livres embaixo para os indicadores
    readonly property real regua: Math.min(tarefa.height / 64, tarefa.width / 62)
    parent: carregador || tarefa
    anchors.fill: parent
    Loader {
        active: raiz.estado !== "nada"
        x: Math.round((raiz.width - width) / 2)
        y: Math.round(3 * raiz.regua)
        width: Math.round(60 * raiz.regua)
        height: Math.round(52 * raiz.regua)
        opacity: raiz.estado === "saindo" ? Math.max(0, 1 - raiz.sumico / 320) : 1
        sourceComponent: Agua {
            escuro: raiz.escuro
            nivel: raiz.nivel
            onda: raiz.onda
            raio: raiz.volta < raiz.travessia ? raiz.volta / raiz.travessia * 102 - 15 : -30
            brilho: raiz.brilho
            visible: raiz.nivel > 0
            onStatusChanged: if (status === ShaderEffect.Error) { console.warn("serraos-mare: a placa de vídeo recusou o desenho: fica a barra do Plasma", log); raiz.recusado = true }
        }
    }
}
