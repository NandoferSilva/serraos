// SerraOS — controles: o cartão de um grupo, atrás dos itens nativos. O véu fica por baixo dele, e só onde a leitura precisa.
import QtQuick
import org.serraos.controle

Traje {
    id: raiz
    z: -1
    Rectangle { anchors.fill: parent; radius: 14; color: raiz.cores.veu; visible: raiz.cores.lidas.veu > 0 }
    Cartao { anchors.fill: parent; cores: raiz.cores }
}
