import socket
import ssl

HOST = '0.0.0.0'
PUERTO = 5000

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain(certfile='certificado.pem', keyfile='private.pem')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PUERTO))
    servidor.listen(1)
    print(f"Servidor TLS escuchando en el puerto {PUERTO}...")

    conexion, direccion = servidor.accept()
    print(f"Conexión entrante desde: {direccion}")

    with conexion:
        with contexto.wrap_socket(conexion, server_side=True) as cliente:
            print('Conexión TLS establecida con éxito. Versión:', cliente.version())
            datos = cliente.recv(1024)
            mensaje = datos.decode('utf-8').strip()
            print("Mensaje recibido del cliente:", mensaje)