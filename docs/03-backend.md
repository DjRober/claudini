# Fase 3 — Backend FastAPI

El código vive en `server/`. Está partido en archivos chicos para que cada
pieza se pueda probar sola.

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Rutas HTTP y traducción del formato de Alexa |
| `claude_client.py` | Llamada a la API de Claude y el ciclo de herramientas |
| `acciones.py` | Lo que se ejecuta en esta máquina |
| `config.py` | Carga de variables de entorno |

## Variables de entorno

Copia `server/.env.example` a `server/.env` y llena los valores. Ese archivo
está en `.gitignore` y **no se sube nunca**.

```
ANTHROPIC_API_KEY=sk-ant-...
ALEXA_SKILL_ID=amzn1.ask.skill.xxxxxxxx-xxxx-xxxx
MODELO=claude-haiku-5-5
```

El `ALEXA_SKILL_ID` sale del Developer Console, pestaña Endpoint.

## Correrlo en desarrollo

```bash
cd ~/claudini/server
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Prueba de vida:

```bash
curl -s http://localhost:8000/salud
# {"ok":true}
```

Prueba simulando a Alexa:

```bash
curl -s -X POST http://localhost:8000/alexa \
  -H 'Content-Type: application/json' \
  -d '{
    "session": {"application": {"applicationId": "PON_AQUI_TU_SKILL_ID"}},
    "request": {
      "type": "IntentRequest",
      "intent": {
        "name": "PreguntaIntent",
        "slots": {"consulta": {"value": "cual es la capital de mongolia"}}
      }
    }
  }'
```

## Las herramientas

Se declaran en `acciones.py`. Para agregar una nueva:

1. Escribe la función. Que devuelva un string corto, porque eso se lee en voz
   alta.
2. Agrégale su descripción al arreglo `HERRAMIENTAS`.
3. Regístrala en el diccionario `EJECUTORES`.

Reglas para las funciones:

- **Nunca bloquees.** Usa `subprocess.Popen`, no `subprocess.run`, para lo que
  tarde. Hay 8 segundos en total.
- **Nunca pases texto del usuario a una shell.** Siempre lista de argumentos,
  nunca `shell=True`. El texto viene de un reconocedor de voz expuesto a
  internet.
- **Devuelve frases, no datos.** "Reproduciendo los Beatles" sirve; un JSON no.

## Como servicio

`systemd/claudini.service` está listo. Se instala con:

```bash
sudo cp systemd/claudini.service /etc/systemd/system/
sudo chmod 600 /etc/systemd/system/claudini.service
sudo systemctl daemon-reload
sudo systemctl enable --now claudini
sudo systemctl status claudini
```

## Comprobación de la fase

```bash
curl -s http://localhost:8000/salud
systemctl is-active claudini      # active
journalctl -u claudini -n 20
```
