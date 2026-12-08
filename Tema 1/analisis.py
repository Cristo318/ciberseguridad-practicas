import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
    
    contenido_limpio = contenido.lower()
    contenido_limpio = contenido_limpio.replace(" ", "")
    contenido_limpio = contenido_limpio.replace("\n", "")
    contenido_limpio = contenido_limpio.replace("\t", "")
    contenido_limpio = contenido_limpio.replace("é", "e")
    contenido_limpio = contenido_limpio.replace("á", "a")
    contenido_limpio = contenido_limpio.replace("í", "i")
    contenido_limpio = contenido_limpio.replace("ó", "o")
    contenido_limpio = contenido_limpio.replace("ú", "u")
    contenido_limpio = contenido_limpio.replace("&", "")
    return contenido_limpio

def contar_letras(contenido_limpio):
    diccionarioo = {}
    if not contenido_limpio:
        return None
    for letra in contenido_limpio:
        if letra in diccionarioo:
            diccionarioo[letra] += 1
        else:
            diccionarioo[letra] = 1
    return diccionarioo

def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        return
    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())
    plt.bar(caracteres, valores)
    plt.xlabel("Caracteres")
    plt.ylabel("Frecuencia")
    plt.title("Frecuencia de caracteres en el archivo")
    plt.show()

def identifica_moda(frecuencias):
    max_frecuencia = max(frecuencias.values())
    moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
    return moda[0] 
def calcular_llave(letra_moda):
  
    ascii_e = ord('e')
    ascii_moda = ord(letra_moda)
    
    llave = (ascii_moda - ascii_e) % 26
    return llave

def desencriptar(contenido_limpio, llave):
    texto_desencriptado = []
    for letra in contenido_limpio:
        
        if 'a' <= letra <= 'z' or letra in ['{', '|', '}', '~', 'å', 'ä']:
            posicion_original = (ord(letra) - ord('a') - llave) % 26
            letra_descifrada = chr(posicion_original + ord('a'))
            texto_desencriptado.append(letra_descifrada)
        else:
            texto_desencriptado.append(letra)
            
    return "".join(texto_desencriptado)

if __name__ == "__main__":
    nombre_archivo = input("Ingresa el nombre del archivo: ")
    archivo = leer_archivo(nombre_archivo)
    frecuencias = contar_letras(archivo)
    
    print("Frecuencias de letras:", frecuencias)
    graficar_frecuencias(frecuencias)
    
    moda = identifica_moda(frecuencias)
    print("La moda de las letras es:", moda)
    
    llave = calcular_llave(moda)
    print("La llave calculada es:", llave)
    
    mensaje_descifrado = desencriptar(archivo, llave)
    print("\nMensaje desencriptado:")
    print(mensaje_descifrado)