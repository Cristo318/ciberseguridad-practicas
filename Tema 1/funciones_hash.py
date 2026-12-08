import hashlib

texto = "prueba de hash"
hash_fijo= hashlib.sha1(texto.encode('UTF-8')).hexdigest()
print("Texto original: " + texto)
print("Hash fijo: " + hash_fijo)
hash_fijo2= hashlib.sha256(texto.encode('UTF-8')).hexdigest()
print("Hash fijo 2: " + hash_fijo2)

with open("puca.png", "rb") as file:
    puca = file.read()
    hash_puca = hashlib.sha256(puca).hexdigest()
    file.close()
    print("Hash de puca.png: " + hash_puca)

with open("puca2.png", "rb") as file:
    puca = file.read()
    hash_puca = hashlib.sha256(puca).hexdigest()
    file.close()
    print("Hash de puca2.png: " + hash_puca)