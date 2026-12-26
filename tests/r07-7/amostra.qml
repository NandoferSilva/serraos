// Ensaio da 0.7 r7: AMOSTRA SIMULADA. O componente é o do topo (SimboloTopo), mas o item da bandeja é de
// mentira: nome do ícone e estado escritos aqui. Não prova que o Plasma chegou a esses estados.
import QtQuick
import QtQuick.Window
import org.kde.kirigami as Kirigami
import org.serraos.topo

Window {
    id: janela
    title: "Amostra simulada"
    width: 1500; height: 560; visible: true; color: "#808080"
    readonly property real e: Number(Qt.application.arguments[Qt.application.arguments.length - 1]) || 1
    // [item, ícone, estado do item, desenho previsto ("" = nativo), rótulo]
    readonly property var casos: [
        ["vault", "plasmavault", { s: 2 }, "serra-vault-open", "Cofre aberto"],
        ["vault", "plasmavault", { s: 1 }, "", "Cofre sem nenhum aberto"],
        ["vault", "plasmavault_error", { s: 1 }, "serra-vault-error", "Cofre com erro"],
        ["cameraindicator", "camera-ready", { s: 2 }, "serra-camera-ready", "Câmera pronta"],
        ["cameraindicator", "camera-on", { s: 2 }, "serra-camera-in-use", "Câmera em uso"],
        ["cameraindicator", "camera-off", { s: 1 }, "serra-camera-off", "Câmera desligada"],
        ["cameraindicator", "network-disconnect", { s: 1 }, "", "Câmera sem detecção"],
        ["manage-inputmethod", "input-keyboard-virtual-show", { s: 2, e: "unsupported" }, "serra-virtual-keyboard-show", "Teclado: mostrar"],
        ["manage-inputmethod", "input-keyboard-virtual-hide", { s: 2, e: "visible" }, "serra-virtual-keyboard-hide", "Teclado: ocultar"],
        ["manage-inputmethod", "input-keyboard-virtual-off", { s: 1, e: "disabled" }, "serra-virtual-keyboard-off", "Teclado: desligado"],
        ["manage-inputmethod", "input-keyboard-virtual-off", { s: 1, e: "touchOnly" }, "", "Teclado: só por toque"],
        ["networkmanagement", "network-wired-disconnected", { s: 2 }, "serra-network-wired-disconnected", "Cabo sem conexão"],
        ["networkmanagement", "network-wireless-0", { s: 2 }, "", "Wi-Fi sem leitura"],
        ["networkmanagement", "network-wireless-20", { s: 2 }, "serra-wifi-0", "Wi-Fi até 19%"],
        ["networkmanagement", "network-wireless-40", { s: 2 }, "serra-wifi-1", "Wi-Fi 20 a 39%"],
        ["networkmanagement", "network-wireless-60", { s: 2 }, "serra-wifi-2", "Wi-Fi 40 a 59%"],
        ["networkmanagement", "network-wireless-80", { s: 2 }, "serra-wifi-3", "Wi-Fi 60 a 79%"],
        ["networkmanagement", "network-wireless-100", { s: 2 }, "serra-wifi-4", "Wi-Fi 80% ou mais"],
        ["networkmanagement", "network-wireless-60", { s: 2, b: true }, "", "Wi-Fi conectando"],
        ["networkmanagement", "network-wireless-80-limited", { s: 2 }, "", "Wi-Fi limitado"],
        ["networkmanagement", "network-wireless-80-locked", { s: 2 }, "", "Wi-Fi com VPN"],
        ["networkmanagement", "network-wireless-disconnected", { s: 2 }, "", "Wi-Fi desconectado"]
    ]
    Column {
        Repeater {
            model: [{ fundo: "#1f3550", cor: "#FFFFFF" }, { fundo: "#dfe8ef", cor: "#1C1D20" }]
            delegate: Rectangle {
                id: faixa
                required property var modelData
                width: janela.width; height: janela.height / 2; color: modelData.fundo
                Grid {
                    x: 16; y: 16; columns: 8; rowSpacing: 14
                    Repeater {
                        model: janela.casos
                        delegate: Item {
                            id: caso
                            required property var modelData
                            width: 183; height: 68
                            Kirigami.Icon {
                                id: nativo
                                x: (183 - width) / 2; width: Math.round(22 * janela.e); height: width
                                source: caso.modelData[1] + "-symbolic"; color: faixa.modelData.cor
                            }
                            SimboloTopo {
                                icone: nativo; cor: faixa.modelData.cor; escala: janela.e
                                entrega: ({ itemId: "org.kde.plasma." + caso.modelData[0], model: { IconName: caso.modelData[1] + "-symbolic" },
                                            applet: { state: caso.modelData[2].e || "", plasmoid: { status: caso.modelData[2].s, busy: caso.modelData[2].b === true } } })
                                Component.onCompleted: console.warn("AMOSTRA", caso.modelData[4], "·", desenho || "(nativo)", "·", desenho === caso.modelData[3] ? "certo" : "ERRADO")
                            }
                            Text {
                                anchors.horizontalCenter: parent.horizontalCenter
                                y: 38; text: caso.modelData[4]; color: faixa.modelData.cor; font.pixelSize: 13
                            }
                        }
                    }
                }
            }
        }
    }
}
