// SerraOS — Pure Glass 0.6 · r10: desenhos dos símbolos do topo (opção 2 aprovada), viewBox 20,
// traço 1,85 (1,665 px a 18 px). Gerado a partir do pacote da r10; os dois últimos são
// variações do mesmo desenho para estados que o conjunto não trazia (volume médio/baixo e
// Bluetooth com aparelho conectado). "currentColor" vira a cor da região.
.pragma library

// r13: o grafite usa traço 2,15 (1,935 px a 18 px), para o peso da hora; o branco segue em 1,85.
// Alguns desenhos têm detalhe próprio no grafite, para os espaços não fecharem.
var grafite = {
    'serra-volume-medio': '<path d="M2 7h3l4.6-4v14L5 13H2Z"/><path d="M13.4 6.7a4.5 4.5 0 0 1 0 6.6"/>',
    'serra-clipboard': '<rect x="3.5" y="3.4" width="13" height="14.8" rx="2.2"/><rect x="7" y="1.7" width="6" height="3.1" rx="1.3" fill="currentColor"/><path stroke-width="1.85" d="M7.2 9h5.6m-5.6 4h3.7"/>',
    'serra-notifications': '<path d="M4 14.7c-.7 0-.9-.7-.5-1.2C5 11.7 5 10.2 5 8a5 5 0 1 1 10 0c0 2.2 0 3.7 1.5 5.5.4.5.2 1.2-.5 1.2Z"/><path stroke-width="1.85" d="M8.3 17.55q1.7 1.5 3.4 0"/>',
    'serra-notifications-active': '<path d="M4 14.7c-.7 0-.9-.7-.5-1.2C5 11.7 5 10.2 5 8a5 5 0 1 1 10 0c0 2.2 0 3.7 1.5 5.5.4.5.2 1.2-.5 1.2Z"/><path stroke-width="1.85" d="M8.3 17.55q1.7 1.5 3.4 0"/><path d="M3 3.5Q1.4 5.25 1.4 7.8M17 3.5q1.6 1.75 1.6 4.3" stroke-width="1.55"/>',
}

var desenhos = {
    'serra-onedrive-error': '<path d="M5.3 16.1a3.95 3.95 0 0 1-.68-7.84A5.48 5.48 0 0 1 15.38 8.26a3.95 3.95 0 0 1-.68 7.84Z"/><path d="M10 7.55v2.9m0 2.55v.02" stroke-width="1.9"/>',
    'serra-onedrive-offline': '<path d="M10.5 16.1H5.3A3.95 3.95 0 0 1 4.35 8.32M7.85 4.37A5.48 5.48 0 0 1 15.38 8.26a3.95 3.95 0 0 1 .35 7.76"/><path d="M3.1 2.4 16.95 18.1" stroke-width="1.9"/>',
    'serra-onedrive-paused': '<path d="M5.3 16.1a3.95 3.95 0 0 1-.68-7.84A5.48 5.48 0 0 1 15.38 8.26a3.95 3.95 0 0 1-.68 7.84Z"/><path d="M8.15 8.45v4m3.7-4v4" stroke-width="1.9"/>',
    'serra-onedrive-synced': '<path d="M5.3 16.1a3.95 3.95 0 0 1-.68-7.84A5.48 5.48 0 0 1 15.38 8.26a3.95 3.95 0 0 1-.68 7.84Z"/><path d="M7.05 10.8l1.95 2 4.05-4.2" stroke-width="1.9"/>',
    'serra-onedrive-syncing': '<path d="M5.3 16.1a3.95 3.95 0 0 1-.68-7.84A5.48 5.48 0 0 1 15.38 8.26a3.95 3.95 0 0 1-.68 7.84Z"/><path d="M7.5 12.6V8.4L5.95 10m1.55-1.6L9.05 10M12.5 8.4v4.2L10.95 11m1.55 1.6 1.55-1.6" stroke-width="1.62"/>',
    'serra-onedrive-unknown': '<path d="M5.3 16.1a3.95 3.95 0 0 1-.68-7.84A5.48 5.48 0 0 1 15.38 8.26a3.95 3.95 0 0 1-.68 7.84Z"/>',
    'serra-bluetooth': '<path d="M5 5.5 14.5 14 9.5 18.3V1.7L14.5 6 5 14.5"/>',
    'serra-brightness': '<circle cx="10" cy="10" r="3.55"/><path d="M10 1.6v2m0 12.8v2M1.6 10h2m12.8 0h2M4 4l1.4 1.4m9.2 9.2L16 16M4 16l1.4-1.4m9.2-9.2L16 4"/>',
    'serra-clipboard': '<rect x="3.5" y="3.4" width="13" height="14.8" rx="2.2"/><rect x="7" y="1.7" width="6" height="3.1" rx="1.3" fill="currentColor"/><path d="M7 9h6m-6 4h4"/>',
    'serra-expand': '<path d="m3 7 7 7 7-7"/>',
    'serra-network-wired': '<rect x="1.7" y="3.3" width="16.6" height="11.4" rx="2"/><path d="M7 17.7h6M10 15v2.5"/>',
    'serra-volume': '<path d="M2 7h3l4.6-4v14L5 13H2Z"/><path d="M12.9 6.8a4.4 4.4 0 0 1 0 6.4M15.5 4a8.2 8.2 0 0 1 0 12"/>',
    'serra-volume-medio': '<path d="M2 7h3l4.6-4v14L5 13H2Z"/><path d="M12.9 6.8a4.4 4.4 0 0 1 0 6.4"/>',
    // r11: desenhos do pacote, sem alteração
    'serra-bluetooth-connected': '<path d="M5 5.5 14.5 14 9.5 18.3V1.7L14.5 6 5 14.5"/><g fill="currentColor" stroke="none"><circle cx="3.45" cy="10" r="1.23"/><circle cx="16.55" cy="10" r="1.23"/></g>',
    'serra-user': '<circle cx="10" cy="6" r="3.5"/><path d="M2.95 17.7a7.29 7.29 0 0 1 14.1 0"/>',
    'serra-notifications': '<path d="M4 14.7c-.7 0-.9-.7-.5-1.2C5 11.7 5 10.2 5 8a5 5 0 1 1 10 0c0 2.2 0 3.7 1.5 5.5.4.5.2 1.2-.5 1.2Z"/><path d="M8.3 17.25q1.7 1.85 3.4 0"/>',
    'serra-notifications-active': '<path d="M4 14.7c-.7 0-.9-.7-.5-1.2C5 11.7 5 10.2 5 8a5 5 0 1 1 10 0c0 2.2 0 3.7 1.5 5.5.4.5.2 1.2-.5 1.2Z"/><path d="M8.3 17.25q1.7 1.85 3.4 0"/><path d="M3 3.5Q1.4 5.25 1.4 7.8M17 3.5q1.6 1.75 1.6 4.3" stroke-width="1.55"/>',
    'serra-volume-muted': '<path d="M2 7h3l4.6-4v14L5 13H2Z"/><path d="m13.2 7.55 4.9 4.9m0-4.9-4.9 4.9"/>',
    // 0.7 r6: indicadores temporários, desenhos do pacote sem alteração (só entram pela associação por item)
    'serra-media-play': '<title>Reproduzir</title><circle cx="10" cy="10" r="7.82"/><path d="M8.05 6.65q0-.62.56-.28l5.2 3.18q.72.45 0 .9l-5.2 3.18q-.56.34-.56-.28Z" stroke="none" fill="currentColor"/>',
    'serra-media-pause': '<title>Pausa</title><circle cx="10" cy="10" r="7.82"/><path d="M7.75 7.7v4.6m4.5-4.6v4.6"/>',
    'serra-media-stop': '<title>Parar</title><circle cx="10" cy="10" r="7.82"/><rect x="7.05" y="7.05" width="5.9" height="5.9" rx="1.15" stroke="none" fill="currentColor"/>',
    'serra-drive-usb': '<title>Dispositivo USB</title><path d="M6.7 7V2.2h6.6V7M4.5 7h11v6.4q0 4.4-5.5 4.4t-5.5-4.4Z"/><path d="M8.5 10.8h3"/>',
    'serra-printer': '<title>Impressora</title><path d="M5.3 7V2.7h9.4V7M5 15H3.5q-1.5 0-1.5-1.5v-5Q2 7 3.5 7h13Q18 7 18 8.5v5q0 1.5-1.5 1.5H15"/><rect x="5.4" y="12.2" width="9.2" height="5.2" rx=".7"/><path d="M14.85 9.6h.1"/>',
    'serra-caps-lock': '<title>Caps Lock</title><path d="M2.6 10.4 10 2.3l7.4 8.1h-4.2v3H6.8v-3ZM6.8 17.3h6.4"/>',
    'serra-dwell-click': '<title>Clique por permanência</title><rect x="4.1" y="1.85" width="11.8" height="16.3" rx="5.9"/><path d="M10 5v3"/>',
    'serra-display-settings': '<title>Configurações da tela</title><rect x="1.6" y="3.2" width="16.8" height="12.2" rx="2.2"/><path d="M5 11.5 9.4 7.1M5.4 7.1h4v4M6.5 18h7"/>',
    // 0.7 r7: complemento, desenhos do pacote sem alteração (também só pela associação por item)
    'serra-vault-open': '<title>Cofre aberto</title><path d="M7 16.8H3.8q-1.8 0-1.8-1.8V4.7q0-1.7 1.8-1.7h9.5q1.7 0 1.7 1.7v.9M5.2 7v5.8M8.8 6.3l8.6-2v13.9l-8.6-2.1Z"/><circle cx="12.25" cy="11.25" r="1.18" stroke="none" fill="currentColor"/>',
    'serra-vault-error': '<title>Erro no cofre</title><path d="M17.7 7V4.6q0-2.1-2.1-2.1H4.2Q2 2.5 2 4.7v10.7q0 2.1 2.2 2.1H12"/><circle cx="8.45" cy="9.8" r="2.85"/><path d="M16.5 10.2v3.5"/><circle cx="16.5" cy="17.25" r="1.18" stroke="none" fill="currentColor"/>',
    'serra-camera-ready': '<title>Câmera pronta</title><rect x="1.5" y="4.9" width="11.2" height="10.2" rx="2.5"/><path d="m12.7 8.5 5.6-3v9l-5.6-3"/>',
    'serra-camera-in-use': '<title>Câmera em uso</title><path d="M8.1 4.9H4q-2.5 0-2.5 2.5v5.2q0 2.5 2.5 2.5h6.2q2.5 0 2.5-2.5V11M12.7 11l5.4-1.5v5.6l-5.4-2.7"/><circle cx="14.75" cy="4.6" r="3.17" fill="#F53346" stroke="currentColor" stroke-width="1.25"/>',
    'serra-camera-off': '<title>Câmera desligada</title><path d="M7.9 4.9h2.3q2.5 0 2.5 2.5v1.1l5.6-3v8.6M12 14.5q-.7.6-1.8.6H4q-2.5 0-2.5-2.5V7.4q0-1.4 1.2-2M2.2 2.1l15.6 15.8"/>',
    'serra-virtual-keyboard-show': '<title>Mostrar teclado virtual</title><rect x="1.6" y="1.9" width="16.8" height="10.4" rx="2.1"/><path d="M5.1 5.8h.1m3.1 0h.1m3.1 0h.1m3.1 0h.1M7 9.1h6"/><path d="m6.6 18.1 3.4-2.7 3.4 2.7"/>',
    'serra-virtual-keyboard-hide': '<title>Ocultar teclado virtual</title><rect x="1.6" y="1.9" width="16.8" height="10.4" rx="2.1"/><path d="M5.1 5.8h.1m3.1 0h.1m3.1 0h.1m3.1 0h.1M7 9.1h6"/><path d="m6.6 15.4 3.4 2.7 3.4-2.7"/>',
    'serra-virtual-keyboard-off': '<title>Teclado virtual desligado</title><path d="M8.4 4.1h7.9q2.2 0 2.2 2.2v6.4M12.5 15.9H3.7q-2.2 0-2.2-2.2V6.3Q1.5 4.1 3.7 4.1H4M5.1 8h.1M12 8h.1M15 8h.1M6 12h2M2 2l16 16"/>',
    'serra-network-wired-disconnected': '<title>Cabo de rede desconectado</title><path d="M18.2 8V5.4q0-2.1-2.1-2.1H3.8q-2.1 0-2.1 2.1v7.2q0 2.1 2.1 2.1h6.8M6 17.8h4.4M8.2 15v2.6M13.45 11.85l4.9 4.9m0-4.9-4.9 4.9"/>',
    'serra-wifi-0': '<title>Wi-Fi conectado · sinal mínimo</title><path d="M8.1 13.1q1.9-1.65 3.8 0" opacity=".32"/><path d="M5.95 10.44q4.05-3.75 8.1 0" opacity=".32"/><path d="M3.85 7.69q6.15-5.45 12.3 0" opacity=".32"/><path d="M1.76 4.94Q10-2.25 18.24 4.94" opacity=".32"/><circle cx="10" cy="16.6" r="1.42" stroke="none" fill="currentColor"/>',
    'serra-wifi-1': '<title>Wi-Fi conectado · sinal fraco</title><path d="M8.1 13.1q1.9-1.65 3.8 0"/><path d="M5.95 10.44q4.05-3.75 8.1 0" opacity=".32"/><path d="M3.85 7.69q6.15-5.45 12.3 0" opacity=".32"/><path d="M1.76 4.94Q10-2.25 18.24 4.94" opacity=".32"/><circle cx="10" cy="16.6" r="1.42" stroke="none" fill="currentColor"/>',
    'serra-wifi-2': '<title>Wi-Fi conectado · sinal médio</title><path d="M8.1 13.1q1.9-1.65 3.8 0"/><path d="M5.95 10.44q4.05-3.75 8.1 0"/><path d="M3.85 7.69q6.15-5.45 12.3 0" opacity=".32"/><path d="M1.76 4.94Q10-2.25 18.24 4.94" opacity=".32"/><circle cx="10" cy="16.6" r="1.42" stroke="none" fill="currentColor"/>',
    'serra-wifi-3': '<title>Wi-Fi conectado · sinal forte</title><path d="M8.1 13.1q1.9-1.65 3.8 0"/><path d="M5.95 10.44q4.05-3.75 8.1 0"/><path d="M3.85 7.69q6.15-5.45 12.3 0"/><path d="M1.76 4.94Q10-2.25 18.24 4.94" opacity=".32"/><circle cx="10" cy="16.6" r="1.42" stroke="none" fill="currentColor"/>',
    'serra-wifi-4': '<title>Wi-Fi conectado · sinal máximo</title><path d="M8.1 13.1q1.9-1.65 3.8 0"/><path d="M5.95 10.44q4.05-3.75 8.1 0"/><path d="M3.85 7.69q6.15-5.45 12.3 0"/><path d="M1.76 4.94Q10-2.25 18.24 4.94"/><circle cx="10" cy="16.6" r="1.42" stroke="none" fill="currentColor"/>',
}

// nome nativo do ícone → desenho. O que não estiver aqui continua com o ícone nativo
// (Não Perturbe, notificação com progresso, microfone, sem dispositivo de áudio, volume acima de
// 100%, rede desconectada, Wi-Fi, Bluetooth desligado, luz noturna…).
var nativos = {
    'klipper': 'serra-clipboard',
    'network-bluetooth': 'serra-bluetooth',
    'network-bluetooth-activated': 'serra-bluetooth-connected',   // o KDE só usa este nome com aparelho conectado
    'brightness-high': 'serra-brightness',
    'video-display-brightness': 'serra-brightness',
    'network-wired': 'serra-network-wired',
    'network-wired-activated': 'serra-network-wired',
    'audio-volume-high': 'serra-volume',
    'audio-volume-medium': 'serra-volume-medio',
    'audio-volume-low': 'serra-volume-medio',
    'audio-volume-muted': 'serra-volume-muted',   // ver SimboloTopo: sem dispositivo, fica o nativo
    'notification-inactive': 'serra-notifications',
    'notification-active': 'serra-notifications-active',
    // seletor de usuário do Plasma. A pessoa que aparece hoje na bandeja é outra coisa (im-user, a
    // lista de contatos do Merkuro) e fica com o ícone nativo.
    'system-switch-user': 'serra-user',
    'arrow-down': 'serra-expand',
    'arrow-up': 'serra-expand'
}

// 0.7: nomes que outros programas também usam ("pausa" é botão em todo lugar). Só valem no item da
// bandeja que os publica, para o estado que o desenho representa. Ficam nativos, de propósito: layout do
// teclado (sigla do idioma), dispositivos que não são USB e, na rede, tudo o que o desenho não distingue:
// conexão em curso, VPN, acesso limitado, modo avião, sinal sem leitura (0) e Wi-Fi desconectado, que o
// Plasma mostra igual com o rádio desligado.
var porItem = {
    // o que o clique do meio vai fazer, como o botão de um tocador (pedido do Fernando no PC, 26/12): o
    // ícone do Plasma publica o estado, por isso os desenhos aparecem trocados aqui
    'org.kde.plasma.mediacontroller': {
        'media-playback-playing': 'serra-media-pause',
        'media-playback-paused': 'serra-media-play',
        'media-playback-stopped': 'serra-media-play'
    },
    'org.kde.plasma.devicenotifier': {
        'drive-removable-media-usb': 'serra-drive-usb',
        'drive-removable-media-usb-pendrive': 'serra-drive-usb'
    },
    'org.kde.plasma.printmanager': { 'printer': 'serra-printer' },
    'org.kde.plasma.keyboardindicator': { 'input-caps-on': 'serra-caps-lock' },   // ver SimboloTopo: só Caps Lock
    'org.kde.plasma.dwellclicker': { 'input-mouse-click-left': 'serra-dwell-click' },
    'org.kde.kscreen': { 'preferences-desktop-display-randr': 'serra-display-settings' },
    'org.kde.plasma.vault': { 'plasmavault': 'serra-vault-open', 'plasmavault_error': 'serra-vault-error' },   // ver SimboloTopo
    'org.kde.plasma.cameraindicator': {          // sem detecção, o Plasma usa outro ícone, que fica nativo
        'camera-ready': 'serra-camera-ready',
        'camera-on': 'serra-camera-in-use',
        'camera-off': 'serra-camera-off'
    },
    'org.kde.plasma.manage-inputmethod': {       // aqui o desenho é a ação do clique, como o nativo
        'input-keyboard-virtual-show': 'serra-virtual-keyboard-show',
        'input-keyboard-virtual-hide': 'serra-virtual-keyboard-hide',
        'input-keyboard-virtual-off': 'serra-virtual-keyboard-off'   // ver SimboloTopo: só quando desligado
    },
    'org.kde.plasma.networkmanagement': {        // os cinco níveis com sinal do próprio Plasma, um a um
        'network-wired-disconnected': 'serra-network-wired-disconnected',
        'network-wireless-20': 'serra-wifi-0',
        'network-wireless-40': 'serra-wifi-1',
        'network-wireless-60': 'serra-wifi-2',
        'network-wireless-80': 'serra-wifi-3',
        'network-wireless-100': 'serra-wifi-4'
    }
}

function paraNome(nome, origem) {
    const n = String(nome || '').replace(/-symbolic$/, '')
    const item = porItem[origem || '']
    if (item && item[n]) return item[n]
    if (n.indexOf('serra-onedrive-') === 0 && desenhos[n]) return n
    return nativos[n] || ''
}

function svg(id, cor, escuro) {
    return '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="' + cor
        + '" stroke-width="' + (escuro ? '2.15' : '1.85') + '" stroke-linecap="round" stroke-linejoin="round">'
        + (escuro && grafite[id] ? grafite[id] : desenhos[id]).replace(/currentColor/g, cor) + '</svg>'
}
