"""Endpoint HTTP que habla el formato de Alexa."""
import logging

from fastapi import FastAPI, Request

import claude_client
import config

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(name)s %(levelname)s %(message)s")
log = logging.getLogger("claudini")

config.validar()

app = FastAPI(title="Claudini")


def habla(texto: str, cerrar: bool = False) -> dict:
    """Respuesta en el formato que espera Alexa.

    cerrar=False deja la sesion abierta, para poder seguir preguntando sin
    repetir la invocacion.
    """
    return {
        "version": "1.0",
        "response": {
            "outputSpeech": {"type": "PlainText", "text": texto},
            "shouldEndSession": cerrar,
        },
    }


@app.get("/salud")
def salud() -> dict:
    return {"ok": True}


@app.post("/alexa")
async def alexa(request: Request) -> dict:
    cuerpo = await request.json()

    # Capa 1 de seguridad: solo peticiones de NUESTRA skill.
    # Ver docs/06-seguridad.md: falta la validacion de firma, que es la buena.
    recibido = (
        cuerpo.get("session", {})
        .get("application", {})
        .get("applicationId")
    )
    if recibido != config.ALEXA_SKILL_ID:
        log.warning("peticion rechazada, applicationId=%s", recibido)
        return habla("No autorizado.", cerrar=True)

    peticion = cuerpo.get("request", {})
    tipo = peticion.get("type")

    if tipo == "LaunchRequest":
        return habla("Listo, dime que necesitas.")

    if tipo == "SessionEndedRequest":
        return habla("", cerrar=True)

    if tipo == "IntentRequest":
        intent = peticion.get("intent", {})
        nombre = intent.get("name")

        if nombre in ("AMAZON.StopIntent", "AMAZON.CancelIntent"):
            return habla("Va, hasta luego.", cerrar=True)

        if nombre == "AMAZON.HelpIntent":
            return habla(
                "Dime pregunta, pon, haz o busca, y luego lo que quieras."
            )

        if nombre == "PreguntaIntent":
            texto = (
                intent.get("slots", {})
                .get("consulta", {})
                .get("value")
            )
            if not texto:
                return habla("No te entendi, intenta otra vez.")

            log.info("consulta: %s", texto)
            try:
                return habla(claude_client.preguntar(texto))
            except Exception:                   # noqa: BLE001
                log.exception("fallo la consulta")
                return habla("Hubo un error, intenta de nuevo.")

    log.warning("peticion no manejada: %s", tipo)
    return habla("No supe que hacer con eso.")
