# Arquitectura

## Flujo completo

1. Dices **"Alexa, abre Claudini"**. El Echo despierta con su palabra de
   activación de siempre y abre la skill.
2. Dices **"pregunta qué hora es en Tokio"**. El Echo manda el audio a la nube
   de Amazon, que lo convierte a texto.
3. Amazon hace un **POST HTTPS** a nuestro endpoint con un JSON que incluye el
   texto en el slot `consulta`.
4. `cloudflared` recibe esa petición desde internet y la pasa a
   `http://localhost:8000` dentro del servidor.
5. **FastAPI** valida que la petición venga de nuestra skill, y le manda el
   texto a la **API de Claude** junto con la lista de herramientas.
6. Claude contesta con texto, o pide usar una herramienta. Si pide una, el
   servidor la ejecuta localmente (`mpv`, `yt-dlp`, un script) y le devuelve el
   resultado.
7. FastAPI responde a Amazon con el texto final. **Alexa lo lee en voz alta.**
8. Si se pidió música, el audio sale por `mpv` hacia el Echo emparejado por
   **Bluetooth**.

## Piezas

| Pieza | Qué hace | Dónde vive |
|---|---|---|
| Skill de Alexa | Captura la voz, define las frases | Alexa Developer Console |
| cloudflared | Túnel HTTPS sin abrir puertos del router | Este servidor |
| FastAPI | Orquesta todo | `server/main.py` |
| API de Claude | Decide qué responder y qué herramienta usar | Nube de Anthropic |
| mpv + yt-dlp | Reproduce audio de YouTube | Este servidor |
| Bluetooth A2DP | Manda el audio al Echo | Este servidor |

## Límites conocidos

| Límite | Detalle | Cómo se maneja |
|---|---|---|
| Palabra de activación | Siempre "Alexa". Está en el firmware | No se puede cambiar |
| Timeout | ~8 s para responder | Haiku 5.5, respuestas cortas, tareas en segundo plano |
| `AMAZON.SearchQuery` | Exige una palabra antes del slot | Verbos: pregunta, pon, haz, busca, quiero, necesito |
| Sesión | Se cierra si te quedas callado | Hay que volver a decir "Alexa, abre Claudini" |
| Sin entorno gráfico | Es Ubuntu Server | Audio con mpv, no con navegador |
| Voz | La TTS es de Amazon | Se puede cambiar de voz, pero sigue siendo de Amazon |

## Modelo de la API

Se usa `claude-haiku-5-5`: es el más rápido y el más barato, que es lo que
importa con un presupuesto de 8 segundos. Si la calidad no alcanza para algún
caso, se puede subir a `claude-sonnet-5-5` para ese caso específico.

> La suscripción de Claude Pro **no** incluye la API. Son créditos aparte, que
> se cargan en platform.claude.com. Conviene fijar un límite de gasto mensual.
