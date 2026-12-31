// SerraOS — controles: um item da grade Notificações e status: ícones do mesmo tamanho e na mesma coluna, e o nome inteiro na dica quando ele não coube.
import QtQuick
import QtQuick.Layouts

Traje {
    id: raiz
    readonly property Item caixa: alvo.iconContainer
    readonly property Item linha: caixa ? caixa.parent : null
    readonly property Item rotulo: { if (linha) for (const f of linha.children) if (("elide" in f) && ("truncated" in f)) return f; return null }
    readonly property int lado: escala >= 1.4 ? 32 : 22      // tamanhos em que os ícones do Plasma são desenhados
    Troca { de: raiz; target: raiz.caixa ? raiz.caixa.Layout : null; property: "preferredWidth"; value: raiz.lado }
    Troca { de: raiz; target: raiz.caixa ? raiz.caixa.Layout : null; property: "preferredHeight"; value: raiz.lado }
    Troca { de: raiz; target: raiz.caixa ? raiz.caixa.Layout : null; property: "leftMargin"; value: 8 }
    Troca { de: raiz; target: raiz.rotulo ? raiz.rotulo.Layout : null; property: "rightMargin"; value: 4 }
    Troca { de: raiz; target: raiz.linha; property: "spacing"; value: 10 }

    // O Plasma põe na dica só o que o nome não diz. Com o nome cortado, ele entra na frente, e a descrição continua embaixo
    readonly property bool cortado: alvo.inHiddenLayout && rotulo !== null && rotulo.truncated
    readonly property var dono: ("applet" in alvo) ? alvo.applet : null
    readonly property string titulo: String((dono ? dono.toolTipMainText : alvo.model ? alvo.model.ToolTipTitle : "") || "")
    readonly property string descricao: String((dono ? dono.toolTipSubText : alvo.model ? alvo.model.ToolTipSubTitle : "") || "")
    Troca { de: raiz; target: raiz.cortado ? raiz.alvo : null; property: "mainText"; value: raiz.alvo.text }
    Troca { de: raiz; target: raiz.cortado ? raiz.alvo : null; property: "subText"; value: [raiz.titulo !== raiz.alvo.text ? raiz.titulo : "", raiz.descricao].filter((x) => x !== "").join("\n") }
    Troca { de: raiz; target: raiz.cortado ? raiz.alvo : null; property: "active"; value: true }
}
