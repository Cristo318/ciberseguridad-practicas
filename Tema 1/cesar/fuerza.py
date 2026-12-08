mensaje_encriptadro=input("Dame el mensaje a enripar: ").lower()
alfabeto="abcdefghijklmnñopqrstuvwxyz"
criptoanalisis=""
for posicion in range(len(alfabeto)):
    for letra in mensaje_encriptadro:
        if letra in alfabeto:
            indice=alfabeto.index(letra)
            nueva_posision=(indice-posicion)% len(alfabeto)
            criptoanalisis+=alfabeto[nueva_posision]
    print(f"Posición {posicion}: {criptoanalisis} resultado") 
    criptoanalisis=""