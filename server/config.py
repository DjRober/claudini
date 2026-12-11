"""Carga y validacion de la configuracion."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ALEXA_SKILL_ID = os.getenv("ALEXA_SKILL_ID", "")
MODELO = os.getenv("MODELO", "claude-haiku-5-5")

MAX_TOKENS = 300
MAX_VUELTAS_HERRAMIENTAS = 3

SISTEMA = (
    "Eres Claudini, un asistente de voz que contesta a traves de una bocina "
    "Alexa. Responde SIEMPRE en espanol de Mexico, en maximo dos oraciones "
    "cortas. No uses listas, ni markdown, ni emojis: todo lo que escribas se "
    "va a leer en voz alta. Si el usuario pide poner musica o abrir algo, usa "
    "la herramienta correspondiente y confirma en una frase corta."
)


def validar():
    """Revienta al arranque si falta algo, en vez de fallar a media peticion."""
    faltantes = [
        nombre
        for nombre, valor in (
            ("ANTHROPIC_API_KEY", ANTHROPIC_API_KEY),
            ("ALEXA_SKILL_ID", ALEXA_SKILL_ID),
        )
        if not valor
    ]
    if faltantes:
        raise RuntimeError(
            "Faltan variables de entorno: "
            + ", ".join(faltantes)
            + ". Copia server/.env.example a server/.env y llenalo."
        )
