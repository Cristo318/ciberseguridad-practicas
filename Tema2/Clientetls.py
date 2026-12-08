import socket
import ssl

HOST = '127.0.0.1'
PUERTO = 5000

contexto = ssl.create_default_context(
    ssl.Purpose.SERVER_AUTH,
    cafile='certificado.crt'
)
contexto.check_hostname = False

try:
    with socket.create_connection((HOST, PUERTO)) as conexion:
        with contexto.wrap_socket(conexion, server_hostname="seguridad.com") as cliente:
            print('Conexión realizada con servidor TLS')
            mensaje = "conexion segura\n"
            cliente.sendall(mensaje.encode('utf-8'))
            print("Mensaje enviado al servidor TLS")
except Exception as e:
    print(f"Error al conectar con el servidor TLS: {e}")