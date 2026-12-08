def encriptar():
    texto_encriptado=""
    mensaje= input("Ingresa el mensaje a encriptar: ")
    llave=input("Ingrese la llave de encriptamiento: ")

    for letra in mensaje:
        codigo_letra=ord(letra)
        nuevo_codigo=codigo_letra+int(llave)
        texto_encriptado+=chr(nuevo_codigo)

    print(texto_encriptado)
    
    return texto_encriptado

def desencriptar():
    texto_desencriptado=""
    mensaje= input("Ingresa el mensaje a desencriptar: ")
    llave=input("Ingrese la llave de desencriptamiento: ")

    for letra in mensaje:
        codigo_letra=ord(letra)
        nuevo_codigo=codigo_letra-int(llave)
        texto_desencriptado+=chr(nuevo_codigo)

    print(texto_desencriptado)
    return texto_desencriptado
encriptar()
desencriptar()
