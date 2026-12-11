#!/usr/bin/env bash
# Crea el entorno virtual e instala las dependencias de Python.
# No necesita sudo.
set -euo pipefail

cd "$(dirname "$0")/../server"

if [ ! -d venv ]; then
    echo "==> Creando entorno virtual"
    python3 -m venv venv
fi

echo "==> Instalando dependencias"
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt

if [ ! -f .env ]; then
    cp .env.example .env
    chmod 600 .env
    echo
    echo "==> Se creo server/.env desde la plantilla."
    echo "    Edítalo y pon tu ANTHROPIC_API_KEY y tu ALEXA_SKILL_ID."
fi

echo "==> Listo. Para arrancar en desarrollo:"
echo "    cd server && source venv/bin/activate"
echo "    uvicorn main:app --host 0.0.0.0 --port 8000 --reload"
