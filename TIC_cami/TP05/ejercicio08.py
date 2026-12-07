def tasa_compresion_bytearray(mensaje, codigo:bytearray):
    return len(mensaje) / len(codigo)

def tasa_compresion(mensaje, codigo):
    return (len(mensaje) * 8) / len(codigo)


