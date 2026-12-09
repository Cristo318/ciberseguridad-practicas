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

    sudo cat /etc/netplan/00-installer-config.yaml
    sudo netplan apply

![Imagen 3. Configuración de red con Netplan](evidencias/03_netplan.png)
*Imagen 3. Archivo `00-installer-config.yaml` con el direccionamiento IPv4 estático y puerta de enlace configurados.*

---

### 3.4 Instalación de Certbot y emisión del certificado SSL/TLS
Se instala **Certbot** junto con su complemento para Apache y se solicita el certificado digital de **Let's Encrypt** para el dominio `ciberseguridadclf.duckdns.org`, habilitando automáticamente la redirección segura hacia HTTPS.

    sudo apt update
    sudo apt install certbot python3-certbot-apache -y
    sudo certbot --apache -d ciberseguridadclf.duckdns.org

![Imagen 4. Instalación de Certbot](evidencias/04_instalar_certbot.png)
*Imagen 4. Instalación del cliente Certbot y el módulo `python3-certbot-apache` en Ubuntu Server.*

![Imagen 5. Emisión del certificado SSL con Certbot](evidencias/05_certbot_apache.png)
*Imagen 5. Configuración exitosa del certificado digital emitido por Let's Encrypt para `ciberseguridadclf.duckdns.org`.*

---

### 3.5 Validación del certificado y acceso seguro por HTTPS
Finalmente, se accede desde el navegador web a `https://ciberseguridadclf.duckdns.org`, verificando la validez del certificado digital (entidad emisora Let's Encrypt, vigencia y huella digital SHA-256) y la carga correcta del sitio web alojado en Ubuntu Server.

![Imagen 6. Visor de seguridad del certificado](evidencias/06_visor_certificado.png)
*Imagen 6. Detalles del certificado digital verificando la emisión por Let's Encrypt y la cadena de confianza.*

![Imagen 7. Sitio web publicado por HTTPS](evidencias/07_sitio_https.png)
*Imagen 7. Carga exitosa del sitio web en el navegador a través de `https://ciberseguridadclf.duckdns.org`.*