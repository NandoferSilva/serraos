// SerraOS — prova 0.6 r10: desenhos dos símbolos do topo (opção 2 aprovada), viewBox 20,
// traço 1,85 (1,665 px a 18 px). Gerado a partir do pacote da r10; os dois últimos são
// variações do mesmo desenho para estados que o conjunto não trazia (volume médio/baixo e
// Bluetooth com aparelho conectado). "currentColor" vira a cor da região.
.pragma library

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
    'serra-bluetooth-conectado': '<path d="M5 5.5 14.5 14 9.5 18.3V1.7L14.5 6 5 14.5"/><path d="M2 10v.02M17.9 10v.02" stroke-width="2.3"/>',
}

// nome nativo do ícone → desenho. O que não estiver aqui continua com o ícone nativo
// (mudo, volume acima de 100%, rede desconectada, Wi-Fi, Bluetooth desligado, luz noturna…).
var nativos = {
    'klipper': 'serra-clipboard',
    'network-bluetooth': 'serra-bluetooth',
    'network-bluetooth-activated': 'serra-bluetooth-conectado',
    'brightness-high': 'serra-brightness',
    'video-display-brightness': 'serra-brightness',
    'network-wired': 'serra-network-wired',
    'network-wired-activated': 'serra-network-wired',
    'audio-volume-high': 'serra-volume',
    'audio-volume-medium': 'serra-volume-medio',
    'audio-volume-low': 'serra-volume-medio',
    'arrow-down': 'serra-expand',
    'arrow-up': 'serra-expand'
}

function paraNome(nome) {
    const n = String(nome || '').replace(/-symbolic$/, '')
    if (desenhos[n]) return n
    return nativos[n] || ''
}

function svg(id, cor) {
    return '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="' + cor
        + '" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">'
        + desenhos[id].replace(/currentColor/g, cor) + '</svg>'
}
