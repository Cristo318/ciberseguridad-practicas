mensaje = input("Ingrese el mensaje a encriptar: ").lower()
llave = input("ingrese la llave de encriptamiento: ")
texto_encrip=" "
texto_desencrip=" "
alfabeto="abcdefghijklmnñopqrstuvwxyz"

for letra in mensaje:
    if letra in alfabeto:
        posicion= alfabeto.index(letra)
        nueva_posicion = (posicion+ int (llave))% len (alfabeto)
        texto_encrip+=alfabeto[nueva_posicion]
print(f"Texto encriptado: {texto_encrip}")

for letra in texto_encrip:
    if letra in alfabeto:
        posicion=alfabeto.index(letra)
        nueva_posicion = (posicion- int(llave))% len (alfabeto)
        texto_desencrip+=alfabeto[nueva_posicion]
print(f"Texto desencriptado: {texto_desencrip}")