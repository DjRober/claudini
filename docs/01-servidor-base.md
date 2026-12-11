# Fase 1 — Servidor base

**Estado: parcial.** Lo marcado con [x] ya está hecho.

## Hecho

- [x] Ubuntu Server 26.04.1 LTS instalado
- [x] Hostname `claudini`, usuario `djrober`
- [x] OpenSSH instalado
- [x] Wi-Fi funcionando y levantando solo al arranque

### Cómo quedó configurado el Wi-Fi

Netplan **no** maneja la asociación, porque el driver de la tarjeta no soporta
el PMF que exige el modo transición WPA2/WPA3 del módem. Ver
`docs/99-troubleshooting.md`.

`/etc/netplan/50-cloud-init.yaml` — solo DHCP:

```yaml
network:
  version: 2
  ethernets:
    wlp3s0:
      dhcp4: true
```

`/etc/wpa_supplicant/wpa_supplicant-wlp3s0.conf` — la asociación:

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

Levantado por `wpa_supplicant@wlp3s0.service`.

## Pendiente

### 1. IP fija

Lo más limpio es reservarla en el router por MAC (`ip link show wlp3s0`).
La alternativa es en netplan:

```yaml
network:
  version: 2
  ethernets:
    wlp3s0:
      dhcp4: no
      addresses: [192.168.1.50/24]
      routes:
        - to: default
          via: 192.168.1.1
      nameservers:
        addresses: [1.1.1.1, 8.8.8.8]
```

### 2. Que sobreviva la tapa cerrada

En `/etc/systemd/logind.conf`:

```
HandleLidSwitch=ignore
HandleLidSwitchExternalPower=ignore
HandleLidSwitchDocked=ignore
```

```bash
sudo systemctl restart systemd-logind
sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target
```

### 3. SSH con llave desde Kali

Desde la máquina Kali:

```bash
ssh-keygen -t ed25519 -C "roberto@kali"
ssh-copy-id djrober@<IP-DEL-SERVIDOR>
ssh djrober@<IP-DEL-SERVIDOR>
```

Atajo en `~/.ssh/config` de Kali:

```
Host claudini
    HostName 192.168.1.50
    User djrober
    IdentityFile ~/.ssh/id_ed25519
```

### 4. Endurecer SSH

**Solo después de confirmar que entras con llave.** Si lo haces antes, te
quedas fuera y hay que ir a la laptop con monitor y teclado.

`/etc/ssh/sshd_config.d/99-seguridad.conf`:

```
PasswordAuthentication no
PermitRootLogin no
KbdInteractiveAuthentication no
MaxAuthTries 3
```

```bash
sudo sshd -t && sudo systemctl restart ssh
```

Prueba desde **otra terminal** sin cerrar la que ya tienes abierta.

### 5. Firewall

```bash
sudo ufw allow OpenSSH
sudo ufw enable
sudo ufw status verbose
```

## Comprobación de la fase

```bash
lsb_release -a                 # 26.04
ip -4 addr show wlp3s0         # IP asignada
ping -c3 1.1.1.1               # responde
sudo ufw status                # active
```

Y desde Kali: `ssh claudini` entra sin pedir contraseña.
