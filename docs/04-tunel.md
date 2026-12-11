# Fase 4 — Túnel de Cloudflare

Alexa exige un endpoint HTTPS público con certificado válido. El servidor está
detrás del módem de casa, así que hace falta un túnel. Cloudflare lo da gratis
y trae el certificado incluido.

**No abras puertos en el router.** El túnel sale desde adentro, así que el
servidor nunca queda expuesto directamente a internet. Esa es justo la gracia.

## Instalar

```bash
curl -L https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb -o /tmp/cloudflared.deb
sudo dpkg -i /tmp/cloudflared.deb
cloudflared --version
```

## Prueba rápida (URL temporal)

```bash
cloudflared tunnel --url http://localhost:8000
```

Imprime algo como `https://algo-random.trycloudflare.com`. Sirve para probar,
pero cambia en cada reinicio.

## Túnel con nombre (URL fija)

Requiere un dominio en Cloudflare.

```bash
cloudflared tunnel login
cloudflared tunnel create claudini
cloudflared tunnel route dns claudini claudini.tudominio.com
```

`~/.cloudflared/config.yml`:

```yaml
tunnel: claudini
credentials-file: /home/djrober/.cloudflared/<UUID>.json

ingress:
  - hostname: claudini.tudominio.com
    service: http://localhost:8000
  - service: http_status:404
```

```bash
cloudflared tunnel run claudini
sudo cloudflared service install    # para que arranque solo
```

## Comprobación de la fase

Desde cualquier máquina fuera de la red:

```bash
curl -s https://claudini.tudominio.com/salud
# {"ok":true}
```

## Nota de seguridad

El endpoint queda accesible desde internet. Lo que lo protege es:

1. La validación del `applicationId` de la skill en `main.py`.
2. La validación de firma de Alexa (pendiente, ver `docs/06-seguridad.md`).

Sin ambas, cualquiera que descubra la URL puede mandarle comandos al servidor.
