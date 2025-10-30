def xor(texto, clave):
    resultado = []
    for i in range(len(texto)):
        xor_val = ord(texto[i]) ^ ord(clave[i % len(clave)])
        resultado.append(xor_val)
    return resultado

def a_bits(lista_bytes):
    return ''.join(format(b, '08b') for b in lista_bytes)

def de_bits(bits):
 
    return ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8))
texto = "hola como vas"
clave = "01"

valores_xor = xor(texto, clave)
cifrado_bits = a_bits(valores_xor)
print("Texto cifrado (bits):", cifrado_bits)
cifrado_texto = de_bits(cifrado_bits)
descifrado = ''.join(
    chr(ord(cifrado_texto[i]) ^ ord(clave[i % len(clave)]))
    for i in range(len(cifrado_texto))
)
print("Texto descifrado:", descifrado)



