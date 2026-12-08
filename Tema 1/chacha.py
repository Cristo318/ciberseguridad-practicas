import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_chacha = os.urandom(32)
nonce_chacha = os.urandom(16)
data = b"mensaje a encriptar"

cipher_chacha = Cipher(algorithms.ChaCha20(key_chacha, nonce_chacha), None)
encriptador_chacha= cipher_chacha.encryptor()
cifrado_chacha =  encriptador_chacha.update(data)+ encriptador_chacha.finalize()
desencriptador_chacha = cipher_chacha.decryptor()
descifrado_chacha = desencriptador_chacha.update(cifrado_chacha) + desencriptador_chacha.finalize()
print("Llave: ", key_chacha)
print("Cifrado: ",cifrado_chacha)
print("Descifrado: ",descifrado_chacha)
