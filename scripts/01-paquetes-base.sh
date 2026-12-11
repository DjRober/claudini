#!/usr/bin/env bash
# Instala todo lo que necesita Claudini. Idempotente: se puede correr de nuevo.
# Pide sudo. Revisalo antes de ejecutarlo.
set -euo pipefail

echo "==> Actualizando indices de apt"
sudo apt update

echo "==> Paquetes base"
sudo apt install -y \
    python3 python3-pip python3-venv \
    git curl ca-certificates \
    mpv ffmpeg \
    bluez pipewire pipewire-pulse wireplumber

echo "==> yt-dlp (binario oficial; el de apt se queda atras)"
sudo curl -fsSL \
    https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp \
    -o /usr/local/bin/yt-dlp
sudo chmod a+rx /usr/local/bin/yt-dlp

echo "==> Lingering, para que PipeWire corra sin sesion iniciada"
sudo loginctl enable-linger "$USER"

echo "==> Versiones instaladas"
python3 --version
mpv --version | head -1
yt-dlp --version

echo "==> Listo. Sigue con scripts/02-entorno-python.sh"
