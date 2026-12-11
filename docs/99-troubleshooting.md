# Problemas resueltos

Formato: síntoma, diagnóstico, causa raíz, solución.

---

## Wi-Fi: asocia pero nunca obtiene IP (PMF / IGTK)

**Fecha:** 2026-12-09
**Afecta:** Ubuntu Server 26.04.1, tarjeta en `wlp3s0`, módem Megacable

### Síntoma

`netplan apply` no daba error, pero `ping` respondía `Network is unreachable`.
`ip link` mostraba `state DOWN mode DORMANT`.

### Diagnóstico

```bash
sudo journalctl -u netplan-wpa-wlp3s0 -n 40 --no-pager
```

```
wlp3s0: Associated with 2a:41:ec:83:cf:58
nl80211: kernel reports: key setting validation failed
WPA: Failed to configure IGTK to the driver
RSN: Failed to configure IGTK
wlp3s0: CTRL-EVENT-DISCONNECTED reason=1 locally_generated=1
wlp3s0: CTRL-EVENT-SSID-TEMP-DISABLED auth_failures=2 reason=CONN_FAILED
```

Lo revelador: **sí se asocia** y luego se cae. `locally_generated=1` significa
que quien cortó fue el cliente, no el AP. Los `auth_failures` que suben no son
contraseñas malas, son handshakes abortados.

El escaneo confirmó el tipo de seguridad:

```bash
sudo wpa_cli -i wlp3s0 scan
sudo wpa_cli -i wlp3s0 scan_results
```

```
2a:41:ec:83:cf:58  5260  -66  [WPA2-PSK+SAE-CCMP] [WPS] [ESS]  Mega-5G-9AAD
2a:41:ec:83:cf:54  2447  -62  [WPA2-PSK+SAE-CCMP] [WPS] [ESS]  Mega-2.4G-9AAD
```

### Causa raíz

Las dos redes están en **modo transición WPA2/WPA3** (`WPA2-PSK+SAE`).
wpa_supplicant negocia PMF (Protected Management Frames, 802.11w) porque el AP
lo anuncia, y el driver de la tarjeta no puede instalar la IGTK, la llave de
grupo para tramas de administración. El cliente aborta y reintenta en bucle.

Como agravante, la red de 5 GHz estaba en el canal 52, que es DFS, y el
dominio regulatorio brincaba entre `MX` y `WORLD`.

### Lo que NO funcionó

- Reescribir la contraseña: nunca fue el problema.
- `key-management: sae` en netplan: es lo contrario de lo que se necesita.
  Fuerza WPA3, que **obliga** PMF, que es justo lo que falla.
- Netplan en general: no expone ninguna opción para `ieee80211w`.

### Solución

Sacar la asociación de netplan y manejarla con wpa_supplicant directo,
forzando WPA2 puro con PMF apagado, sobre la red de 2.4 GHz.

`/etc/wpa_supplicant/wpa_supplicant-wlp3s0.conf`:

```
ctrl_interface=/run/wpa_supplicant
country=MX

network={
    ssid="Mega-2.4G-9AAD"
    psk="REDACTADO"
    key_mgmt=WPA-PSK
    ieee80211w=0
    proto=RSN
    pairwise=CCMP
    group=CCMP
}
```

Netplan se queda solo con el DHCP, declarando la interfaz como `ethernets`
(netplan no revisa si es inalámbrica, solo genera la config de red):

```yaml
network:
  version: 2
  ethernets:
    wlp3s0:
      dhcp4: true
```

```bash
sudo systemctl enable --now wpa_supplicant@wlp3s0.service
sudo netplan apply
```

Confirmado tras reiniciar: levanta solo.

### Lecciones

- `locally_generated=1` apunta al cliente, no al AP. Cambia por completo
  dónde buscar.
- `auth_failures` que sube no implica contraseña incorrecta.
- El modo transición WPA2/WPA3 rompe drivers viejos de formas poco obvias.
- Netplan es cómodo hasta que necesitas una opción que no expone; ahí toca
  bajar a wpa_supplicant.

---

## Error de parseo en wpa_supplicant.conf

**Síntoma:** `unknown global field 'networks={'` en todas las líneas.

**Causa:** el bloque es `network={`, en singular. Con `s` final, wpa_supplicant
no reconoce ninguna línea del bloque.

**Verificación:** `sudo cat -A archivo.conf` muestra caracteres invisibles por
si algo se coló al pegar.

---

## `rfkill: command not found`

No viene en la instalación mínima de Ubuntu Server. Alternativa sin instalar
nada:

```bash
cat /sys/class/rfkill/*/type /sys/class/rfkill/*/soft
```

Donde diga `wlan`, el valor debe ser `0`.
