# Tema 4 — Auditoría de Accesos SSH, Fuerza Bruta con Hydra y Monitoreo en Tiempo Real

## 1. Introducción
El objetivo de esta práctica es realizar un ejercicio controlado de auditoría ofensiva y defensiva entre dos máquinas virtuales en red local: un servidor objetivo (**Metasploitable 2**) configurado con interfaces de red segmentadas, un directorio web con pistas de recuperación de contraseñas (`pistas.html`) y un panel de monitoreo en PHP (`monitor.php`) que audita `/var/log/auth.log` en tiempo real; y una máquina auditora (**Kali Linux**) encargada del reconocimiento con Nmap, ataque de diccionario sobre SSH con Hydra y validación de acceso remoto.

## 2. Material y Aplicaciones
* **Máquina objetivo:** Metasploitable 2 en Oracle VirtualBox (interfaz `eth0` en `192.168.56.20` para monitoreo web e interfaz `eth1` en `192.168.100.10` para la subred de auditoría).
* **Máquina auditora:** Kali Linux en Oracle VirtualBox (`192.168.100.30`).
* **Herramientas ofensivas:** `ping`, `nmap`, `hydra` y cliente `ssh`.
* **Herramientas defensivas y web:** Servidor Apache, PHP (`/var/www/monitor.php`), HTML (`/var/www/pistas.html`) y bitácora del sistema (`/var/log/auth.log`).

---

## 3. Desarrollo y Evidencias

### Fase 1: Conexión física de dispositivos para el ataque
Se establece el enlace físico mediante cable Ethernet y las interfaces virtuales configuradas en red local para ejecutar la auditoría entre el equipo atacante y el servidor objetivo.

![Imagen 1. Conexión física de dispositivos](evidencias/11_conexion_fisica.jpeg)
*Imagen 1. Conexión física de equipos mediante cable Ethernet y máquinas virtuales.*

---

### Fase 2: Configuración de red, usuarios y aplicaciones web en Metasploitable
Se configura la interfaz `eth1` del servidor objetivo con la dirección IP `192.168.100.10/24`, se crean las cuentas locales `carlos` y `ana`, y se despliegan en `/var/www/` tanto el directorio web `pistas.html` como el panel de auditoría `monitor.php`.

    sudo ifconfig eth1 192.168.100.10 netmask 255.255.255.0 up
    ip a show eth1

![Imagen 2. Configuración de red en Metasploitable](evidencias/01_red_metasploitable.jpeg)
*Imagen 2. Asignación y verificación de la dirección IP `192.168.100.10/24` en la interfaz `eth1` de Metasploitable.*

![Imagen 3. Código fuente de pistas.html](evidencias/02_codigo_pistas.jpeg)
*Imagen 3. Edición de `/var/www/pistas.html` con las pistas de recuperación para los usuarios del sistema.*

![Imagen 4. Código fuente de monitor.php](evidencias/04_codigo_monitor.jpeg)
*Imagen 4. Implementación en PHP de `/var/www/monitor.php` para auditar `/var/log/auth.log` y gestionar usuarios.*

---

### Fase 3: Verificación de red y escaneo de puertos desde Kali Linux
Desde Kali Linux (`192.168.100.30`) se comprueba la conectividad ICMP hacia `192.168.100.10` y se ejecuta un escaneo de puertos con **Nmap**, detectando abiertos los servicios `21/ftp`, `22/ssh`, `23/telnet` y `80/http`.

    ping -c 3 192.168.100.10
    nmap -p 21,22,23,80 192.168.100.10

![Imagen 5. Prueba de conectividad con ping](evidencias/05_ping_kali.jpeg)
*Imagen 5. Respuesta ICMP exitosa desde Kali Linux hacia `192.168.100.10` con 0% de pérdida de paquetes.*

![Imagen 6. Escaneo de puertos con Nmap](evidencias/06_escaneo_nmap.jpeg)
*Imagen 6. Escaneo de Nmap confirmando abiertos los puertos 21 (FTP), 22 (SSH), 23 (Telnet) y 80 (HTTP).*

---

### Fase 4: Enumeración web y obtención de pistas de contraseñas (`pistas.html`)
Al inspeccionar el servicio HTTP publicado en `http://192.168.56.20/pistas.html`, se localiza el directorio de personal con indicios sobre el formato de las contraseñas de `carlos` y `ana`, permitiendo construir un diccionario dirigido (`Carlos12345` y `Ana12345`).

![Imagen 7. Directorio web de pistas en el navegador](evidencias/03_web_pistas.jpeg)
*Imagen 7. Vista web de `http://192.168.56.20/pistas.html` exponiendo los indicios de contraseñas para `carlos` y `ana`.*

---

### Fase 5: Penetración por fuerza bruta sobre SSH con Hydra y acceso remoto
Empleando las listas de usuarios y contraseñas derivadas de la enumeración web, se ejecuta **Hydra** contra el puerto `22/ssh` de `192.168.100.10`, descubriendo las credenciales válidas `carlos : Carlos12345` y `ana : Ana12345`, con las cuales se establece una sesión remota por SSH.

    hydra -L usuarios.txt -P contrasenias.txt ssh://192.168.100.10
    ssh carlos@192.168.100.10

![Imagen 8. Detección de credenciales del usuario carlos](evidencias/07_hydra_carlos.jpeg)
*Imagen 8. Hydra identificando la contraseña válida `Carlos12345` para el usuario `carlos`.*

![Imagen 9. Detección de credenciales del usuario ana](evidencias/08_hydra_ana.jpeg)
*Imagen 9. Hydra identificando la contraseña válida `Ana12345` para el usuario `ana`.*

![Imagen 10. Acceso remoto por SSH confirmado](evidencias/09_acceso_ssh.jpeg)
*Imagen 10. Finalización del ataque con 2 credenciales encontradas e inicio de sesión SSH como `carlos@metasploitable`.*

---

### Fase 6: Monitoreo y detección de intrusiones en tiempo real (`monitor.php`)
Finalmente, al consultar `http://192.168.56.20/monitor.php`, el tablero lee en tiempo real `/var/log/auth.log` y refleja los **502 intentos fallidos** provenientes de la IP atacante `192.168.100.30` (774 fallos totales en el servidor) junto con el acceso exitoso del usuario `carlos`.

![Imagen 11. Panel de monitoreo en tiempo real](evidencias/10_panel_monitor.jpeg)
*Imagen 11. Panel `monitor.php` mostrando el resumen de intentos por IP y la actividad en vivo de `/var/log/auth.log`.*