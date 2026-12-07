from math import log
def getAlfabeto(cadena):
    return sorted(set(cadena))
#Al cabo de mucho tiempo, las probabilidades de los simbolos se estabilizan y convergen
def getVectorEstacionario(mat: list, tolerancia=0.01):
    # Vector de probabilidad inicial uniforme
    vector_ant = [1/len(mat) for x in mat]
    dif = None 

    while (tolerancia >=0 and (dif is None or dif > tolerancia)):
        # 1. Itera sobre las filas de la matriz
        # 2. Une las columnas de la fila con vector_ant
        # 3. Obtiene los valores mat[i][j] y vector_ant[j] y los multiplica
        # 4. Suma las multiplicaciones (agrupado por filas)
        vector = [0 for x in mat]
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                vector[i]+=mat[i][j]*vector_ant[j]
        
        # Calcula la mayor diferencia absoluta entre componentes
        dif = max(abs(v_a - v) for v_a, v in zip(vector_ant, vector))
        
        
        vector_ant = vector.copy() 

    return vector
def getAlfabetoProbabilidades(fuente):
    alfabeto = sorted(set(fuente))
    probabilidades = [0 for _ in range(len(alfabeto))]
    for s in fuente: #cuenta las apariciones de un simbolo
        probabilidades[alfabeto.index(s)] += 1
    n = len(fuente)
    probabilidades = [p/n for p in probabilidades]
    return alfabeto, probabilidades

def getMatriz(cadena):
    # Matriz de transicion: matriz[i][j] = P(simbolo i | anterior j)
    # Filas = simbolo nuevo, columnas = simbolo anterior (cada columna suma 1)
    alfabeto = getAlfabeto(cadena)
    # matriz de conteos inicializada en 0 (n x n)
    matriz = [ [0 for y in alfabeto] for x in alfabeto ]
    # cantidad de veces que cada simbolo fue "anterior" (o sea, el total de cada columna)
    suma_col = [0 for x in alfabeto]

    # recorre los pares consecutivos (anterior, nuevo) de la cadena
    for i in range(1, len(cadena)): #como uso i-1, arranco i en 1
        pos_nuevo = alfabeto.index(cadena[i])
        pos_anterior = alfabeto.index(cadena[i-1])
        # cuenta la transicion anterior -> nuevo
        matriz[pos_nuevo][pos_anterior] += 1
        suma_col[pos_anterior] += 1

    # divide cada conteo por el total de su columna para obtener probabilidades
    matriz = [[round(x[i]/suma_col[i], 6) for i in range(len(x))] for x in matriz]

    return matriz

def esMemoriaNula(matriz:list, tolerancia=0.01):
    return max([max(x) - min(x) for x in matriz]) <= tolerancia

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

def getEntropiaFuenteNoNula(mat:list, tolerancia=0.01):
    # H = sum_i V_i * H_j, donde H_j es la entropía de la columna j
    vector = getVectorEstacionario(mat, tolerancia)
    res=0

    # Recorre cada columna j (símbolo de origen)
    for j in range(len(mat)):
        sum_col = 0
        # Suma p*log2(1/p) de cada elemento de la columna j
        for fila in mat:
            p = fila[j]
            if p != 0:  
                sum_col += p*log(1/p, 2)
        # entropía de la columna por la probabilidad estacionaria de j
        res += sum_col*vector[j]
    return res
def getCantidadInformacion(probabilidades:list, base=2) -> list:
    return [log(1/p, base) for p in probabilidades]
def recorrer_dfs(nodo_actual, matriz, visitados):
    """
    Realiza un recorrido en profundidad (DFS) de forma recursiva 
    para marcar todos los nodos alcanzables.
    """
    visitados.add(nodo_actual)
    num_nodos = len(matriz)
    
    for vecino in range(num_nodos):
        # Si existe arista y el vecino no ha sido visitado, avanzamos
        if matriz[nodo_actual][vecino] != 0 and vecino not in visitados:
            recorrer_dfs(vecino, matriz, visitados)


def es_conexo(matriz):
    """
    Determina si un grafo es conexo validando si el DFS 
    logra visitar todos los nodos desde el nodo 0.
    """
    if not matriz:
        return True
        
    num_nodos = len(matriz)
    visitados = set()

    # Iniciamos el recorrido modular desde el nodo 0
    recorrer_dfs(0, matriz, visitados)

    # Es conexo si visitamos la totalidad de los nodos
    return len(visitados) == num_nodos
def getEntropiaFuenteNula(probabilidades: list,base=2) -> float:
    info = getCantidadInformacion(probabilidades,base)
    res = 0.0
    for i in range(len(probabilidades)):
        res += probabilidades[i] * info[i]
    return res

mensaje = "BBCCAABBCCAABBCCAABBCCAABBCCAA"
alfabeto, probabilidades = getAlfabetoProbabilidades(mensaje)
matriz = getMatriz(mensaje)
memoria_nula = esMemoriaNula(matriz, 0.000001)
for simbolo, prob in zip(alfabeto, probabilidades):
        print(f"P({simbolo}): {prob}\n")

print(f"MATRIZ: {matriz}\n")
if(memoria_nula):
    print("MEMORIA NULA\n")
else:
    if es_conexo(matriz):
        vector_estacionario = getVectorEstacionario(matriz, 0.000001)
        alf_ext, prob_ext = extension(alfabeto, vector_estacionario, 2) 
        print(f"FUENTE CON MEMORIA\n\nVECTOR ESTACIONARIO:{vector_estacionario}\n")
        for simbolo, prob in zip(alf_ext, prob_ext):
            print(f"P({simbolo}): {prob}\n")
        print(f"Entropia H2(S): {getEntropiaFuenteNoNula(matriz,0.000001)}")
        print(f"Entropia H2(S^2): {getEntropiaFuenteNula(prob_ext)}")
    else:
        print("La fuente no es ergodica")