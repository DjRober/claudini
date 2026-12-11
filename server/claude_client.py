"""Conversacion con la API de Claude, incluyendo el ciclo de herramientas."""
import logging

from anthropic import Anthropic

import config
from acciones import EJECUTORES, HERRAMIENTAS

log = logging.getLogger("claudini.claude")

_cliente = Anthropic(api_key=config.ANTHROPIC_API_KEY)


def _solo_texto(bloques) -> str:
    return "".join(b.text for b in bloques if b.type == "text").strip()


def preguntar(texto: str) -> str:
    """Manda el texto a Claude y devuelve lo que Alexa debe decir."""
    mensajes = [{"role": "user", "content": texto}]

    for _ in range(config.MAX_VUELTAS_HERRAMIENTAS):
        respuesta = _cliente.messages.create(
            model=config.MODELO,
            max_tokens=config.MAX_TOKENS,
            system=config.SISTEMA,
            tools=HERRAMIENTAS,
            messages=mensajes,
        )

        if respuesta.stop_reason != "tool_use":
            return _solo_texto(respuesta.content) or "Listo."

        mensajes.append({"role": "assistant", "content": respuesta.content})

        resultados = []
        for bloque in respuesta.content:
            if bloque.type != "tool_use":
                continue
            ejecutor = EJECUTORES.get(bloque.name)
            if ejecutor is None:
                salida = f"No existe la herramienta {bloque.name}"
            else:
                try:
                    salida = ejecutor(**bloque.input)
                except Exception as e:          # noqa: BLE001
                    log.exception("fallo la herramienta %s", bloque.name)
                    salida = f"Error al ejecutar: {e}"
            resultados.append({
                "type": "tool_result",
                "tool_use_id": bloque.id,
                "content": str(salida),
            })

        mensajes.append({"role": "user", "content": resultados})

    return "Ya quedo."
