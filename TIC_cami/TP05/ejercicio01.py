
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
def punto_corte(probabilidades):
    # probabilidades viene ordenada de forma decreciente
    # se busca k que minimice |suma(p[0..k-1]) - suma(p[k..n-1])|
    total = sum(probabilidades)
    acumulada = 0
    mejor_k = 1
    mejor_dif = float('inf')
    for k in range(1, len(probabilidades)):
        acumulada += probabilidades[k - 1]
        dif = abs(acumulada - (total - acumulada))
        if dif < mejor_dif:
            mejor_dif = dif
            mejor_k = k
    return mejor_k

def shannon_fano_ordenado(probabilidades):
    # Un solo símbolo: no hay más particiones posibles
    if len(probabilidades) == 1:
        return ['']
    k = punto_corte(probabilidades)
    # subconjunto superior -> '1', subconjunto inferior -> '0'
    superior = shannon_fano_ordenado(probabilidades[:k])
    inferior = shannon_fano_ordenado(probabilidades[k:])
    return ['1' + c for c in superior] + ['0' + c for c in inferior]

def shannon_fano(probabilidades):
    if len(probabilidades) == 1:
        return ['0']
    # se ordena de forma decreciente recordando el índice original de cada símbolo
    orden = sorted(range(len(probabilidades)), key=lambda i: probabilidades[i], reverse=True)
    codigos_ordenados = shannon_fano_ordenado([probabilidades[i] for i in orden])
    codigos = [''] * len(probabilidades)
    for i, c in zip(orden, codigos_ordenados):
        codigos[i] = c
    return codigos

# fuentes = [[.2,.2,.3,.3],[.4,.25,.25,.1]]
# alfabeto = ['s1', 's2', 's3','s4']

# for i in range(len(fuentes)):
#     codigo = huffman(fuentes[i])
#     print(f"--- HUFFMAN FUENTE {i+1} ---")
#     print(f"Probabilidades: {fuentes[i]}")
#     print(f"Códigos: {codigo}")
    
#     print(f"--- SHANNON-FANO FUENTE {i+1} ---")
#     codigo = shannon_fano(fuentes[i])
#     print(f"Probabilidades: {fuentes[i]}")
#     print(f"Códigos: {codigo}")
    