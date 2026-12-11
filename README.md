# Claudini

Asistente de voz que usa un **Amazon Echo Dot 4ta gen** como micrófono y bocina,
pero responde con **Claude** en lugar de Alexa, y además controla una
computadora con Linux (reproducir música, abrir páginas, lanzar tareas).

No requiere jailbreak. Todo se hace con una skill personalizada de Alexa
apuntando a un servidor propio.

## Arquitectura

```
Tu voz → Echo Dot → nube de Alexa → (HTTPS) → cloudflared → FastAPI
                                                              ├→ API de Claude
                                                              └→ acciones locales (mpv, yt-dlp, navegador)
Audio ← Echo Dot ←──────────── Bluetooth ────────────────────┘
```

## Documentación

| Archivo | Contenido |
|---|---|
| `CLAUDE.md` | Contexto e instrucciones para Claude Code. **Léelo primero.** |
| `ESTADO.md` | Qué está hecho y qué falta. Se actualiza conforme avanza. |
| `docs/00-arquitectura.md` | Cómo encajan las piezas y los límites del sistema |
| `docs/01-servidor-base.md` | Fase 1 — instalación de Ubuntu Server (ya completada) |
| `docs/02-entorno.md` | Fase 2 — Python, mpv, yt-dlp, Bluetooth |
| `docs/03-backend.md` | Fase 3 — el servidor FastAPI |
| `docs/04-tunel.md` | Fase 4 — Cloudflare Tunnel |
| `docs/05-skill-alexa.md` | Fase 5 — la skill en el Developer Console |
| `docs/06-seguridad.md` | Endurecimiento del servidor y de Claude Code |
| `docs/99-troubleshooting.md` | Problemas ya resueltos y cómo se resolvieron |

## Arranque rápido

```bash
git clone https://github.com/DjRober/claudini.git
cd claudini
claude
```

Y dentro de Claude Code:

```
Lee CLAUDE.md y ESTADO.md, dime en qué fase vamos y propón el siguiente paso.
```

## Autor

Roberto Pérez Rosales — [@DjRober](https://github.com/DjRober)
