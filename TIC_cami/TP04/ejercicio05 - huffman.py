from ejercicio01 import cumpleShannon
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



w = .7
probabilidades = [w, 1-w]
alfabeto = ['s1', 's2']
codigo = huffman(probabilidades)
print(codigo)
# Comprobar si las codificaciones cumplen con el Primer Teorema de Shannon
print(cumpleShannon(probabilidades, codigo, 1))
