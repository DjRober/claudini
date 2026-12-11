# Fase 6 — Seguridad

Este proyecto expone un servidor de tu casa a internet y le da capacidad de
ejecutar cosas en tu máquina. Vale la pena tomárselo en serio.

## El modelo de amenaza, en corto

El endpoint `/alexa` es público. Quien descubra la URL puede mandarle JSON.
Si ese JSON llega hasta Claude y Claude puede ejecutar herramientas, entonces
un desconocido tiene un camino hacia tu computadora.

Tres capas de defensa, de la más barata a la más importante:

### 1. Validar el `applicationId` — ya implementado

`main.py` rechaza cualquier petición cuyo `applicationId` no sea el de tu
skill. Detiene al escaneo automático, pero el ID no es secreto ni va firmado:
quien lo adivine o lo vea en algún lado, pasa.

### 2. Validar la firma de Alexa — pendiente

Amazon firma cada petición. Verificar esa firma es lo único que prueba de
verdad que viene de Alexa. Hay que validar:

- La cabecera `SignatureCertChainUrl` (que apunte a `s3.amazonaws.com/echo.api/`)
- La firma contra el cuerpo crudo de la petición
- Que el `timestamp` no tenga más de 150 segundos

Librería: `pip install asv` o bien implementarlo a mano con `cryptography`.
**Esto es lo primero que hay que agregar antes de dejar el túnel prendido.**

### 3. Usuario sin privilegios — recomendado

La defensa que de verdad importa, porque no depende de que nada esté bien
escrito. Corre el servicio con un usuario que no pueda hacer daño:

```bash
sudo useradd -r -s /usr/sbin/nologin -d /opt/claudini claudini
sudo mkdir -p /opt/claudini
sudo chown -R claudini:claudini /opt/claudini
```

Y en la unidad de systemd, además de `User=claudini`:

```ini
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/opt/claudini
```

## Lista blanca de comandos

Si llegas a agregar una herramienta que ejecute comandos, **nunca** le pases
texto libre a la shell. Define un diccionario de comandos permitidos:

```python
COMANDOS_PERMITIDOS = {
    "estado_disco": ["df", "-h"],
    "uptime": ["uptime"],
}
```

Claude escoge una llave del diccionario; nunca arma el comando.

## Sobre los permisos de Claude Code

`.claude/settings.json` bloquea `sudo`, borrados y comandos destructivos.
Sirve como red de seguridad contra accidentes, **pero no es una frontera de
seguridad**: las reglas de Bash se evalúan sobre el texto del comando, y un
comando compuesto o con una ruta distinta puede esquivarlas.

La protección real es correr Claude Code con un usuario de Linux que no tenga
`sudo`. Las reglas evitan tropiezos; los permisos del sistema operativo evitan
desastres.

## Checklist

- [ ] Validación de firma de Alexa implementada
- [ ] Servicio corriendo con usuario sin privilegios
- [ ] UFW activo, solo SSH entrante
- [ ] SSH solo con llave
- [ ] `fail2ban` instalado
- [ ] Sin secretos en el repositorio (`git log -p | grep -i "sk-ant"` vacío)
- [ ] Contraseña del Wi-Fi rotada
- [ ] Límite de gasto mensual configurado en platform.claude.com

## Ideas para extender (portafolio)

- Poner el servidor en una VLAN aparte
- `fail2ban` con una regla propia para el endpoint de Alexa
- Logging estructurado de cada petición, con alerta si llega una con un
  `applicationId` que no es el tuyo
- Pi-hole o Suricata monitoreando la red
- Atacar tu propio servidor desde la Kali y documentar qué aguantó
