// SerraOS — controles: o cartão de um grupo, atrás dos itens nativos.
import QtQuick
import org.serraos.controle

Traje {
    id: raiz
    z: -1
    Cartao { anchors.fill: parent; cores: raiz.cores }
}
