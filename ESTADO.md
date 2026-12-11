# Estado del proyecto

Actualiza este archivo al terminar cada paso. Lo más reciente arriba.

## Resumen

| Fase | Descripción | Estado |
|---|---|---|
| 1 | Servidor base (Ubuntu Server + red) | Parcial |
| 2 | Entorno: Python, mpv, yt-dlp, Bluetooth | Pendiente |
| 3 | Backend FastAPI + API de Claude | Pendiente |
| 4 | Túnel de Cloudflare | Pendiente |
| 5 | Skill de Alexa | Pendiente |
| 6 | Endurecimiento de seguridad | Pendiente |

## Bitácora

### 2026-12-10 — Fase 1, parcial
- Ubuntu Server 26.04.1 LTS instalado. Hostname `claudini`, usuario `djrober`.
- OpenSSH instalado desde el instalador.
- Wi-Fi funcionando y levantando solo al arranque, vía
  `wpa_supplicant@wlp3s0.service` con `ieee80211w=0`.
  Netplan solo hace DHCP sobre `wlp3s0` declarado como `ethernets`.
- Red: `Mega-2.4G-9AAD`. No usar la de 5 GHz (ver troubleshooting).

### Pendiente de la Fase 1
- [ ] Reservar la IP en el router (o IP fija)
- [ ] `HandleLidSwitch=ignore` en `/etc/systemd/logind.conf`
- [ ] Enmascarar los targets de suspensión
- [ ] `ssh-copy-id` desde Kali y probar acceso con llave
- [ ] Endurecer SSH (`PasswordAuthentication no`, `PermitRootLogin no`)
- [ ] UFW permitiendo solo OpenSSH
- [ ] Cambiar la contraseña del Wi-Fi (quedó expuesta en una captura)
