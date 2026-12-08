import rsa

def llave_publica():
    with open("public_key.pem", "rb") as file:
        public_key = rsa.PublicKey.load_pkcs1(file.read())
    return public_key

def llave_privada():
    with open("private_key.pem", "rb") as file:
        private_key = rsa.PrivateKey.load_pkcs1(file.read())
    return private_key

def firmar_documento(documento_path, llave_privada):
    with open(documento_path, "rb") as file:
        document_data = file.read()
        
    firma = rsa.sign(document_data, llave_privada, 'SHA-256')
    
    with open("firma_documento.bin", "wb") as file:
        file.write(firma)
    print("Documento firmado exitosamente")

def verificar_firma(documento_path, firma_path, llave_publica):
    try:
        with open(documento_path, "rb") as file:
            document_data = file.read()
            
        with open(firma_path, "rb") as file:
            firma = file.read()
        rsa.verify(document_data, firma, llave_publica)
        print("La firma es válida, el documento es seguro")
        
    except rsa.VerificationError:
        print("La firma no es válida, el documento ha sido alterado")
    except Exception as e:
        print("Error al verificar la firma:", str(e))

if __name__ == "__main__":
    documento_path = "archivo.pdf"
    firma_path = "firma_documento.bin"
    mi_llave_privada = llave_privada()
    mi_llave_publica = llave_publica()
    while True:
        print("-------------------------------------------------------")
        print("Seleccione una opción:")
        print("1.- Firmar documento")
        print("2.- Verificar Documento")
        print("3.- Salir")
        print("-------------------------------------------------------")
        opcion = input("Ingrese el número de la opción: ")
        if opcion == "1":
            documento_path = input("Ingrese el nombre del documento a firmar: ")
            firmar_documento(documento_path, mi_llave_privada)
        elif opcion == "2":
            documento_path = input("Ingrese el nombre del documento a verificar: ")
            verificar_firma(documento_path, firma_path, mi_llave_publica)
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Por favor, intente de nuevo.")