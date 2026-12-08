def encriptar(mensaje, clave):
    resultado = ""
    clave_repetida= (clave * ((len(mensaje))//len(clave)+1))[:len(mensaje)]
    for i in range (len(mensaje)):
        if mensaje[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if mensaje[i].isupper():
                resultado +=chr((ord(mensaje[i]) - ord('A')+desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(mensaje[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += mensaje[i]
    return resultado

def desencriptar(mensaje1, clave1):
    resultado = ""
    clave_repetida = (clave1 * ((len(mensaje1)) // len(clave1) + 1))[:len(mensaje1)]
    for i in range(len(mensaje1)):
        if mensaje1[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if mensaje1[i].isupper():
                resultado += chr((ord(mensaje1[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(mensaje1[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += mensaje1[i]
    return resultado

if __name__ == "__main__":
    while True:
        print("Seleccione una opción:")
        print("1.- Encriptar")
        print("2.- Desencriptar")
        print("3.- Salir")
        opcion = input("Ingrese el número de la opción: ")

        if opcion == "1":
            mensaje = input("Dame el mensaje a encriptar: ")
            clave = input("Ingrese la clave: ")
            mensaje_encriptado = encriptar(mensaje, clave)
            print("Mensaje encriptado:", mensaje_encriptado)
        elif opcion == "2":
            mensaje1 = input("Dame el mensaje a desencriptar: ")
            clave1 = input("Ingresa la clave: ")
            mensaje_desencriptado = desencriptar(mensaje1, clave1)
            print("Mensaje desencriptado:", mensaje_desencriptado)
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Por favor, intente de nuevo.")
    #agregar un menu para que el usuario pueda elegir entre encriptar o desencriptar un mensaje
    #1.- Encriptar
    #2.- Desencriptar
    #3.- Salir