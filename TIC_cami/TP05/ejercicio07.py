# Implementar funciones en Python que reciban como parámetros: una cadena de
# caracteres que contenga un alfabeto fuente y una lista de cadenas de caracteres que
# almacena una codificación en el alfabeto binario, y resuelvan lo siguiente:
# a. Dada una cadena de caracteres con un mensaje escrito en el alfabeto fuente,
# devolver una secuencia de bytes (bytearray) que contenga el mensaje codificado.
# b. Dada una secuencia de bytes, decodificar y retornar el mensaje original.
# Sugerencia: manipular el mensaje codificado como una cadena de caracteres de unos y
# ceros, tanto para codificar como para decodificar, y realizar las conversiones entre binarios
# y enteros con las funciones de casteo correspondientes


def codificar(alfabeto, codigo, mensaje):
    bits = ""
    for simbolo in mensaje:
        bits += codigo[alfabeto.index(simbolo)]

    # se completa con ceros hasta llegar a un multiplo de 8
    relleno = (8 - len(bits) % 8) % 8
    bits += "0" * relleno

    # el primer byte guarda cuantos ceros de relleno se agregaron
    resultado = bytearray([relleno])
    for i in range(0, len(bits), 8):
        resultado.append(int(bits[i:i+8], 2))
    return resultado


def decodificar(alfabeto, codigo, datos):
    relleno = datos[0]
    bits = ""
    for byte in datos[1:]:
        bits += format(byte, "08b")
    bits = bits[:len(bits) - relleno]

    # se van juntando bits hasta formar una palabra del codigo (codigo instantaneo)
    mensaje = ""
    actual = ""
    for bit in bits:
        actual += bit
        if actual in codigo:
            mensaje += alfabeto[codigo.index(actual)]
            actual = ""
    return mensaje


alfabeto = "ABCD"
codigo = ["0", "10", "110", "111"]
mensaje = "ABACADDCBA"

codificado = codificar(alfabeto, codigo, mensaje)
print("Codificado:", codificado)
print("Decodificado:", decodificar(alfabeto, codigo, codificado))
