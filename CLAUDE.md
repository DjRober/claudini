# Instrucciones para Claude Code — Proyecto Claudini

Eres el asistente de ingeniería de este proyecto. Corres **dentro del propio
servidor Ubuntu** donde Claudini va a vivir, así que lo que ejecutas aquí
afecta a la máquina real.

## Qué estamos construyendo

Una skill personalizada de Alexa llamada **Claudini** que convierte un Echo Dot
de 4ta generación en la entrada y salida de voz de Claude, y que además deja
controlar este servidor Linux por voz.

Lee `docs/00-arquitectura.md` para el detalle y `ESTADO.md` para saber dónde
nos quedamos.

## Reglas de trabajo — no las rompas

1. **Nunca ejecutes `sudo`.** Está bloqueado en `.claude/settings.json`.
   Cuando un paso lo necesite, escribe el comando exacto en un bloque de
   código, explica qué hace y por qué, y espera a que Roberto lo corra.
   Después verifica el resultado.

2. **Un paso a la vez.** Este servidor está en producción para su dueño: si lo
   dejas sin red o sin SSH, hay que ir físicamente a la laptop. Antes de tocar
   red, SSH, firewall o systemd, di qué puede romperse y cómo revertirlo.

3. **Nada de secretos en el repositorio.** La llave de la API, la contraseña
   del Wi-Fi y el ID de la skill van en `server/.env`, que está en
   `.gitignore`. Si necesitas un valor, pídelo; no lo inventes ni lo escribas
   en un archivo versionado.

4. **Actualiza `ESTADO.md`** al terminar cada paso, con fecha y qué quedó
   funcionando. Es la memoria entre sesiones.

5. **Documenta lo que se rompa** en `docs/99-troubleshooting.md`: síntoma,
   causa real y solución. Roberto va hacia ciberseguridad y este archivo es
   parte de su portafolio.

6. **Prueba antes de declarar terminado.** Cada fase trae su comprobación al
   final. Córrela y pega la salida.

7. **Español de México**, directo y sin adornos. Prefiere respuestas cortas.

## Convenciones del repositorio

- Código del servidor en `server/`, un entorno virtual en `server/venv/`.
- Scripts de instalación en `scripts/`, siempre idempotentes (se pueden correr
  dos veces sin romper nada) y con `set -euo pipefail`.
- Unidades de systemd en `systemd/`, se copian a `/etc/systemd/system/` con
  sudo (lo hace Roberto).
- Commits en español, en imperativo: `agrega el endpoint de salud`.

## Restricciones técnicas que no se pueden cambiar

- La palabra de activación sigue siendo **"Alexa"**. No es configurable.
- Alexa corta a los **~8 segundos**. Las respuestas tienen que ser rápidas:
  modelo `claude-haiku-5-5`, `max_tokens` bajo, y las tareas largas se lanzan
  en segundo plano contestando de inmediato.
- El slot `AMAZON.SearchQuery` **exige una palabra antes**. Por eso todas las
  frases empiezan con un verbo: pregunta, pon, haz, busca, quiero, necesito.
- Este servidor **no tiene entorno gráfico**. El audio se reproduce con `mpv` +
  `yt-dlp`, no con un navegador.

## Estado del hardware

- Laptop con Ubuntu Server 26.04.1 LTS, hostname `claudini`, usuario `djrober`.
- Wi-Fi en `wlp3s0`, gestionado por `wpa_supplicant@wlp3s0.service` con
  `ieee80211w=0`. **No lo muevas a netplan**, se rompe (ver troubleshooting).
- Se administra por SSH desde una máquina Kali.
