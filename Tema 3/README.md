# Tema 3 — Publicación de Servidor Web en Ubuntu Server mediante DNS Dinámico y HTTPS

## 1. Introducción
El objetivo de esta práctica es publicar un servidor web en **Ubuntu Server**, vincularlo a un nombre de dominio gratuito mediante **DuckDNS** y habilitar el cifrado **HTTPS** con certificados emitidos por Let's Encrypt. De esta manera, el servidor permanece accesible desde internet mediante un nombre de dominio fijo sin depender de recordar una dirección numérica.

## 2. Material y Aplicaciones
* **Sistema operativo y virtualización:** Ubuntu Server 26.04.1 LTS en Oracle VirtualBox (máquina virtual `crisserver`).
* **Configuración de red:** Adaptador en modo puente (*Bridged*) con IP estática `187.141.79.58/28` en la interfaz `enp0s8`.
* **Servicio DNS Dinámico:** Plataforma DuckDNS (`ciberseguridadclf.duckdns.org`).
* **Servicios y herramientas en Linux:** Apache2, Certbot (`python3-certbot-apache`), `netplan` y `nslookup`.

---

## 3. Desarrollo y Evidencias

### 3.1 Registro del subdominio en DuckDNS
Se crea el subdominio gratuito `ciberseguridadclf.duckdns.org` en la plataforma DuckDNS y se vincula manualmente con la dirección IP pública `187.141.79.58` asignada por el instituto, obteniendo además el token de autenticación del servicio.

![Imagen 1. Panel de administración de DuckDNS](evidencias/01_duckdns.png)
*Imagen 1. Registro del dominio `ciberseguridadclf.duckdns.org` apuntando a la IP pública `187.141.79.58`.*

---

### 3.2 Instalación y arranque de Ubuntu Server
Se instala e inicia el servidor virtualizado **Ubuntu Server 26.04.1 LTS (`crisserver`)** en VirtualBox, verificando en la consola de bienvenida que la interfaz de red `enp0s8` tiene asignada la dirección IPv4 `187.141.79.58`.

![Imagen 2. Consola de inicio de Ubuntu Server](evidencias/02_ubuntu_login.png)
*Imagen 2. Inicio de sesión en `crisserver` mostrando la IP `187.141.79.58` en la interfaz `enp0s8`.*

---

### 3.3 Configuración de red estática mediante Netplan
Se revisa el archivo de configuración de red `/etc/netplan/00-installer-config.yaml` para confirmar la asignación estática de la dirección IP pública `187.141.79.58/28`, la puerta de enlace `187.141.79.49` y el servidor DNS `8.8.8.8`.

```bash
sudo cat /etc/netplan/00-installer-config.yaml