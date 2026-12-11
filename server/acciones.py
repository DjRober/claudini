"""Lo que Claudini puede hacer en esta maquina.

Reglas para agregar una herramienta:
  1. Nunca bloquear: usa Popen, no run. Hay 8 segundos en total.
  2. Nunca shell=True ni interpolar texto del usuario en una shell.
     El texto viene de un reconocedor de voz expuesto a internet.
  3. Devuelve una frase corta: se va a leer en voz alta.
"""
import logging
import subprocess

log = logging.getLogger("claudini.acciones")

NULL = subprocess.DEVNULL


def _lanzar(argv):
    """Arranca un proceso y se olvida de el."""
    subprocess.Popen(argv, stdout=NULL, stderr=NULL, start_new_session=True)


def reproducir_youtube(busqueda: str) -> str:
    detener_audio()
    _lanzar(["mpv", "--no-video", "--really-quiet",
             "ytdl://ytsearch1:" + busqueda])
    log.info("reproduciendo: %s", busqueda)
    return f"Reproduciendo {busqueda}"


def detener_audio() -> str:
    subprocess.run(["pkill", "-f", "mpv"], check=False,
                   stdout=NULL, stderr=NULL)
    return "Audio detenido"


def estado_sistema() -> str:
    carga = open("/proc/loadavg").read().split()[0]
    with open("/proc/uptime") as f:
        horas = float(f.read().split()[0]) / 3600
    return f"Carga {carga}, encendido {horas:.0f} horas"


HERRAMIENTAS = [
    {
        "name": "reproducir_youtube",
        "description": (
            "Busca en YouTube y reproduce el audio del primer resultado en la "
            "bocina. Usala cuando el usuario pida musica, una cancion, un "
            "artista o un video."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "busqueda": {
                    "type": "string",
                    "description": "Que buscar, por ejemplo 'Pearl Jam Black'",
                }
            },
            "required": ["busqueda"],
        },
    },
    {
        "name": "detener_audio",
        "description": "Detiene cualquier audio que se este reproduciendo.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "estado_sistema",
        "description": "Carga y tiempo encendido del servidor.",
        "input_schema": {"type": "object", "properties": {}},
    },
]

EJECUTORES = {
    "reproducir_youtube": reproducir_youtube,
    "detener_audio": detener_audio,
    "estado_sistema": estado_sistema,
}
