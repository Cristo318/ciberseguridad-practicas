# Tema 1 — Fundamentos de Criptografía, Esteganografía y Firma Digital

Prácticas desarrolladas en Python enfocadas en confidencialidad, integridad y autenticidad mediante cifrado clásico, simétrico, asimétrico, funciones hash, esteganografía y firma digital de documentos.

## Contenido de la Carpeta

| Archivo / Carpeta | Descripción |
| :--- | :--- |
| `cesar/` y `analisis.py` | Implementación del cifrado César por desplazamiento y análisis de frecuencias para criptoanálisis básico. |
| `polialfabetico.py` | Cifrado por sustitución polialfabética (tipo Vigenère). |
| `simetrico.py` y `llave.py` | Cifrado y descifrado simétrico con generación y uso de llave compartida (`texto_encriptado.txt`). |
| `chacha.py` | Cifrado simétrico de flujo mediante el algoritmo ChaCha20. |
| `Llaves_Asimetricas.py` y `encriptamientoAsimetrico.py` | Generación de par de llaves RSA (`public_key.pem` y `private_key.pem`) y cifrado asimétrico. |
| `funciones_hash.py` | Cálculo de resúmenes criptográficos (SHA-256) y firma digital de documentos (`archivo.pdf`, `firma_documento.bin`). |
| `app.py` y `templates/` | Aplicación web en Flask que integra los módulos de criptografía en interfaz gráfica. |
| `puca.png` y `puca2.png` | Archivos de prueba utilizados en ejercicios de esteganografía / integridad de imágenes. |

---

## Requisitos y Ejecución

1. **Instalar dependencias:**
   ```bash
   pip install cryptography pycryptodome flask