from math import log
def getAlfabetoProbabilidades(fuente):
    alfabeto = sorted(set(fuente))
    probabilidades = [0 for _ in range(len(alfabeto))]
    for s in fuente: #cuenta las apariciones de un simbolo
        probabilidades[alfabeto.index(s)] += 1
    n = len(fuente)
    probabilidades = [p/n for p in probabilidades]
    return alfabeto, probabilidades


def cantidad_informacion(probabilidades:list, base=2) -> list:
    return [log(1/p, base) for p in probabilidades]

def entropia_fuente(probabilidades: list, base=2) -> float:
    info = cantidad_informacion(probabilidades, base)
    res = 0.0
    for i in range(len(probabilidades)):
        res += probabilidades[i] * info[i]
    return res

def reduccion(probabilidades):
    # probabilidades viene ordenada de forma decreciente
    fusion = probabilidades[-2] + probabilidades[-1]
    reducida = probabilidades[:-2]
    # se inserta el estado fusionado manteniendo el orden decreciente
    pos = 0
    while pos < len(reducida) and reducida[pos] > fusion:
        pos += 1
    reducida.insert(pos, fusion)
    return reducida, pos

def huffman_ordenado(probabilidades):
    # Reducir hasta obtener solo dos estados
    if len(probabilidades) == 2:
        return ['0', '1']
    reducida, pos = reduccion(probabilidades)
    codigos = huffman_ordenado(reducida)
    # A la vuelta, los fusionados heredan el código de la raíz
    raiz = codigos.pop(pos)
    return codigos + [raiz + '0', raiz + '1']

def huffman(probabilidades):
    if len(probabilidades) == 1:
        return ['0']
    # se ordena de forma decreciente con el índice original de cada símbolo
    orden = sorted(range(len(probabilidades)), key=lambda i: probabilidades[i], reverse=True)
    codigos_ordenados = huffman_ordenado([probabilidades[i] for i in orden])
    codigos = [''] * len(probabilidades)
    for i, c in zip(orden, codigos_ordenados):
        codigos[i] = c
    return codigos

def codificar(alfabeto, codigo, mensaje, n=1):
    bits = ""
    i=0
    while i < len(mensaje):
        simbolo = mensaje[i:i+n]
        if simbolo in alfabeto:
            bits += codigo[alfabeto.index(simbolo)]
        i += n

    # se completa con ceros hasta llegar a un multiplo de 8
    relleno = (8 - len(bits) % 8) % 8
    bits += "0" * relleno

    # el primer byte guarda cuantos ceros de relleno se agregaron
    resultado = bytearray([relleno])
    for i in range(0, len(bits), 8):
        resultado.append(int(bits[i:i+8], 2))
    return resultado

def list_to_bytearray(bits:str) -> bytearray:
    # agrupa los bits de a 8 en cada byte (el último se completa con ceros)
    codigo = bytearray()
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8].ljust(8, '0')
        codigo.append(int(byte, 2))
    return codigo

def tasa_compresion(mensaje):
    # bits sin comprimir: cada caracter ocupa 8 bits
    sin_comprimir = len(mensaje) * 8

    # código de Huffman del mensaje, como diccionario simbolo -> palabra código
    alfabeto, probabilidades = getAlfabetoProbabilidades(mensaje)
    codigos = dict(zip(alfabeto, huffman(probabilidades)))

    # bits comprimidos: suma de las longitudes de los códigos de cada caracter
    comprimido = 0
    for char in mensaje:
        comprimido += len(codigos[char])
    return sin_comprimir / comprimido

def extension(alfabeto:list, probabilidades:list,  n:int):
    extension_a = alfabeto
    extension_p = probabilidades
    aux_a = []
    aux_p = []
    
    for i in range(n-1):
        for j in range(len(alfabeto)):
            for k in range(len(extension_a)):
                aux_a.append(alfabeto[j]+extension_a[k])
                aux_p.append(probabilidades[j] * extension_p[k])
        extension_a = aux_a
        extension_p = aux_p
        aux_a = []
        aux_p = []
    
    return extension_a, extension_p
def getAlfabetoCodigo(codigo):
    return sorted(set("".join(codigo)))

def getLongitudMedia(codigo, probabilidades):
    return sum([prob*len(cod) for cod,prob in zip(codigo, probabilidades)])

def eficiencia(codigo, probabilidades, entropia=None):
    l = getLongitudMedia(codigo, probabilidades)
    if entropia != None:
        return entropia / l
    r = len(getAlfabetoCodigo(codigo))
    return entropia_fuente(probabilidades, r) /l

def redundancia(probabilidades, codigo):
    return 1-eficiencia(codigo,probabilidades)

def cumpleShannon(probabilidades, extension_cod, n)->bool:
        
    # probabilidades de la extension de orden n (los simbolos no importan, solo las probabilidades)
    simbolos = [str(i) for i in range(len(probabilidades))]
    _, prob_ext = extension(simbolos, probabilidades, n)

    lm=getLongitudMedia(extension_cod, prob_ext)
    r=len(getAlfabetoCodigo(extension_cod))

    H=entropia_fuente(probabilidades,r)
    # Primer Teorema de Shannon: Hr(S) <= Ln/n < Hr(S) + 1/n
    return H <= lm / n < H +1/n 

mensaje = "LJMMJLMJLJJMLMMLLKJL"
alfabeto, probabilidades = getAlfabetoProbabilidades(mensaje)
codigo = huffman(probabilidades)
bits = codificar(alfabeto, codigo, mensaje)
codigo_bytearray = list_to_bytearray("".join(codigo))

print(f"Mensaje: {mensaje}")
print(f"Probabilidades: {probabilidades}")
print(f"Entropia: {entropia_fuente(probabilidades)}")
print(f"Codigo: {codigo}")
print(f"Codigo (bytearray):")
print(" ".join(f"{b:08b}" for b in codigo_bytearray))

print(f"Mensaje codificado:") 
print("".join(f"{b:08b}" for b in bits))

print(f"Tasa de compresion: {tasa_compresion(mensaje)}:1")
print(f"Longitud media (L): {getLongitudMedia(codigo, probabilidades)}")
print(f"Rendimiento: {eficiencia(codigo, probabilidades)}")
print(f"Redundancia: {redundancia(probabilidades, codigo)}")

print(f"Cumple el primer teorema de Shannon? {cumpleShannon(probabilidades, codigo, 1)}")

extension_alf, extension_p = extension(alfabeto, probabilidades, 4)

print(f"Extension de orden 3: {extension_alf}")
print(f"Extension de orden 3: {extension_p}")


codigo_extension = huffman(extension_p)

print(f"Codigo extension: {codigo_extension}")
print(f"Longitud media (L): {getLongitudMedia(codigo_extension, extension_p)}")
print(f"Rendimiento: {eficiencia(codigo_extension, extension_p)}")
print(f"Redundancia: {redundancia(extension_p, codigo_extension)}")
print(f"Cumple el primer teorema de Shannon? {cumpleShannon(probabilidades, codigo_extension, 4)}")