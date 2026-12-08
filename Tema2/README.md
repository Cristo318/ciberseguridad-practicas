# Tema 2 — Sockets TCP y Comunicación Segura con TLS

Prácticas enfocadas en la comunicación cliente-servidor mediante sockets en red local y el aseguramiento del canal de transmisión utilizando certificados digitales X.509 y protocolo TLS.

## Contenido de la Carpeta

| Práctica | Archivo(s) | Descripción |
| :--- | :--- | :--- |
| **Práctica 1** | `servidor.py`, `cliente.py` | Establecimiento de conexión cliente-servidor mediante sockets TCP en texto plano sin cifrar. |
| **Práctica 2** | `certificadoX509.py` | Generación de par de llaves (`llave.key`, `private.pem`, `public.pem`) y emisión de certificado digital autofirmado (`certificado.crt`, `certificado.pem`) bajo el estándar X.509. |
| **Práctica 3** | `Servidortls.py`, `Clientetls.py` | Comunicación cifrada cliente-servidor envolviendo el socket TCP con el protocolo TLS (`ssl`). |

---

## Ejecución de las Prácticas

1. **Instalar dependencias:**
   ```bash
   pip install cryptography