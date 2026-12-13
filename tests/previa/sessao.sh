#!/usr/bin/env bash
# Abre uma sessão Plasma numa tela virtual 2560×1440 (sem placa de vídeo) e tira prints.
#   previa-sessao PASTA_SAIDA
saida=$1
mkdir -p "$saida"
export XDG_RUNTIME_DIR="/tmp/xdg-$(id -u)"
mkdir -p -m700 "$XDG_RUNTIME_DIR"
export XDG_SESSION_TYPE=wayland XDG_CURRENT_DESKTOP=KDE KDE_FULL_SESSION=true
export LIBGL_ALWAYS_SOFTWARE=1 LANG=pt_BR.UTF-8
# o mesmo ajuste de fontes que a sessão de verdade recebe por environment.d
set -a; for f in /etc/environment.d/*.conf; do [ -f "$f" ] && . "$f"; done; set +a

dbus-run-session -- bash -c '
  saida="$1"
  export KWIN_FORCE_SW_CURSOR=1 KDE_DEBUG=1 QT_LOGGING_RULES="kwin_*.debug=true"
  iniciar_kwin() {
    kwin_wayland --virtual --no-lockscreen --width 2560 --height 1440 --socket wayland-9 \
      >> "$saida/kwin.log" 2>&1 &
    kwin_pid=$!
    for _ in $(seq 1 50); do [ -S "$XDG_RUNTIME_DIR/wayland-9" ] && break; sleep 0.2; done
    sleep 5
    kill -0 "$kwin_pid" 2>/dev/null
  }
  # OpenGL por software (llvmpipe) primeiro, com blur; se o kwin cair, desenho simples
  if ! iniciar_kwin; then
    echo "== kwin caiu com OpenGL; tentando QPainter" >> "$saida/kwin.log"
    rm -f "$XDG_RUNTIME_DIR"/wayland-9*
    export KWIN_COMPOSE=Q
    iniciar_kwin || echo "== kwin caiu também com QPainter" >> "$saida/kwin.log"
  fi
  export WAYLAND_DISPLAY=wayland-9 QT_QPA_PLATFORM=wayland
  plasmashell > "$saida/plasmashell.log" 2>&1 &
  sleep 60
  spectacle --background --nonotify --fullscreen --output "$saida/area-de-trabalho.png" \
    > "$saida/spectacle.log" 2>&1
  konsole > /dev/null 2>&1 &
  sleep 12
  spectacle --background --nonotify --fullscreen --output "$saida/terminal.png" >> "$saida/spectacle.log" 2>&1
  dolphin > /dev/null 2>&1 &
  sleep 12
  spectacle --background --nonotify --fullscreen --output "$saida/arquivos.png" >> "$saida/spectacle.log" 2>&1
' _ "$saida"
