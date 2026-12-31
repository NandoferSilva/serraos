// SerraOS — controles dos painéis da bandeja (0.7.14): o desenho da Central de Controle em Volume, Bluetooth, Redes e Brilho e cor, e o cabeçalho
// comum da janela. Num arquivo à parte: se o módulo faltar, só isto deixa de carregar, e os painéis seguem como o Plasma os desenha.
import QtQuick
import org.serraos.controles as Serra

Item {
    id: raiz
    visible: false
    property Item bandeja: null
    property Item moldura: null
    readonly property bool quer: bandeja !== null && moldura !== null && moldura.pronta && !Serra.Preferencia.doPlasma
    onQuerChanged: if (quer) carga.active = true; else sair()
    // quem desliga avisa antes de soltar: as ligações precisam estar vivas para devolver cada peça nativa ao que era
    function sair() { if (carga.item) carga.item.sair(); carga.active = false }
    Loader {
        id: carga
        active: false
        sourceComponent: Component { Serra.Controles { bandeja: raiz.bandeja; moldura: raiz.moldura } }
    }
}
