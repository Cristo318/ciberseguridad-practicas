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

```bash
sudo ifconfig eth1 192.168.100.10 netmask 255.255.255.0 up
ip a show eth1