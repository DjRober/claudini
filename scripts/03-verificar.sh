#!/usr/bin/env bash
# Revisa que todo este en su lugar. No modifica nada.
set -uo pipefail

ok()   { printf '  \033[32mOK\033[0m    %s\n' "$1"; }
fail() { printf '  \033[31mFALTA\033[0m %s\n' "$1"; }

chk() { if eval "$2" >/dev/null 2>&1; then ok "$1"; else fail "$1"; fi; }

echo "Sistema"
chk "Ubuntu 26.04"            "lsb_release -r | grep -q 26.04"
chk "Red con salida"          "ping -c1 -W2 1.1.1.1"
chk "SSH activo"              "systemctl is-active --quiet ssh"
chk "UFW activo"              "sudo -n ufw status 2>/dev/null | grep -q active"

echo
echo "Multimedia"
chk "mpv"                     "command -v mpv"
chk "yt-dlp"                  "command -v yt-dlp"
chk "bluetoothd"              "systemctl is-active --quiet bluetooth"

echo
echo "Proyecto"
cd "$(dirname "$0")/.."
chk "entorno virtual"         "test -d server/venv"
chk "server/.env"             "test -f server/.env"
chk "ANTHROPIC_API_KEY"       "grep -q '^ANTHROPIC_API_KEY=sk-ant-' server/.env"
chk "ALEXA_SKILL_ID"          "grep -q '^ALEXA_SKILL_ID=amzn1' server/.env"
chk "servidor responde"       "curl -sf http://localhost:8000/salud"
chk "servicio claudini"       "systemctl is-active --quiet claudini"
chk "cloudflared"             "command -v cloudflared"

echo
echo "Seguridad"
chk "sin secretos en git"     "! git log -p 2>/dev/null | grep -q 'sk-ant-api'"
chk ".env ignorado"           "git check-ignore -q server/.env"
