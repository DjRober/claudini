# Fase 2 — Entorno y multimedia

## Paquetes

Corre `scripts/01-paquetes-base.sh`. Instala:

- `python3`, `python3-venv`, `python3-pip`, `git`, `curl`
- `mpv`, `ffmpeg` — reproducción de audio
- `bluez`, `pipewire`, `pipewire-pulse`, `wireplumber` — Bluetooth A2DP
- `yt-dlp` desde el binario oficial, no desde apt (la versión de apt se queda
  atrás y YouTube cambia seguido)

## Entorno de Python

```bash
cd ~/claudini/server
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Emparejar el Echo por Bluetooth

Pon el Echo en modo emparejamiento: **"Alexa, empareja"**, o desde la app en
Dispositivos → tu Echo → Dispositivos Bluetooth.

```bash
bluetoothctl
power on
agent on
scan on
# anota la MAC del Echo cuando aparezca
pair AA:BB:CC:DD:EE:FF
trust AA:BB:CC:DD:EE:FF
connect AA:BB:CC:DD:EE:FF
scan off
exit
```

El paso de `trust` es el que casi todos se saltan. Sin él hay que volver a
emparejar cada vez que se apague algo.

Ponlo como salida por defecto:

```bash
wpctl status              # busca el ID del Echo bajo Sinks
wpctl set-default <ID>
```

## Comprobación de la fase

```bash
mpv --version
yt-dlp --version
bluetoothctl info AA:BB:CC:DD:EE:FF | grep Connected   # yes
mpv --no-video "ytdl://ytsearch1:bohemian rhapsody"    # debe sonar por el Echo
```

## Notas

- **PipeWire corre por usuario, no como servicio del sistema.** En un servidor
  sin sesión gráfica hay que habilitar *lingering* para que arranque sin que
  nadie inicie sesión: `sudo loginctl enable-linger djrober`.
- Si el audio no sale por el Echo, revisa `wpctl status`: el sink por defecto
  lleva un asterisco.
