// SerraOS — o progresso das tarefas na Dock com o desenho da Maré (0.7.12). Num arquivo à parte: se o módulo faltar, só isto deixa de
// carregar, e a Dock segue inteira, com a barra do Plasma.
import QtQuick
import org.serraos.mare

Item {
    id: raiz
    visible: false
    property var tarefas: []
    property bool escuro: false
    Mares {
        tarefas: EscolhaDoProgresso.doPlasma ? [] : raiz.tarefas
        escuro: raiz.escuro
    }
}
