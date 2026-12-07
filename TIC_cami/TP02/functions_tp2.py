# Dada una lista que representa una distribución de probabilidades de una fuente de
# memoria nula, desarrollar funciones en Python que resuelvan lo siguiente:
# a. generar otra lista con la cantidad de información en bits de cada símbolo (utilizar
# comprensión de listas).
# b. obtener la entropía de la fuente (utilizar la función anterior).
from math import log
import random

def cantidad_informacion(probabilidades:list, base=2) -> list:
    return [log(1/p, base) for p in probabilidades]

def entropia_fuente_nula(fuente: list,base=2) -> float:
    info = cantidad_informacion(fuente,base)
    res = 0.0
    for i in range(len(fuente)):
        res += fuente[i] * info[i]
    return res

def entropia_fuente_binaria(w):
    res = 0
    #Para no dividir por 0, w ni 1-w puede ser 0
    if(w != 0 and w != 1):
        res=entropia_fuente_nula([w, 1-w])

# Implementar funciones en Python que resuelvan lo siguiente:

# a. Dada una cadena de caracteres que representa un mensaje emitido por una fuente
# de memoria nula, devolver dos listas paralelas que contengan: el alfabeto de la
# fuente y las probabilidades de cada símbolo.

# b. Dados un número entero N, una lista que contenga el alfabeto de una fuente y otra
# con las probabilidades de cada símbolo, simular la generación de una cadena de
# caracteres de longitud N emitida por esa fuente.

def getAlfabetoProbabilidades(fuente):
    alfabeto = sorted(set(fuente))
    probabilidades = [0 for _ in range(len(alfabeto))]
    for s in fuente: #cuenta las apariciones de un simbolo
        probabilidades[alfabeto.index(s)] += 1
    n = len(fuente)
    probabilidades = [p/n for p in probabilidades]
    return alfabeto, probabilidades

def getProbabilidadesAcumuladas(probabilidades:list):
    prob_acum = []
    for p in probabilidades:
        if len(prob_acum) == 0:
            prob_acum.append(p)
        else:
            prob_acum.append(prob_acum[len(prob_acum)-1] + p)
    return prob_acum



def generarMensajeMemNula(n, alfabeto,probabilidades)->str:
    prob_acum = getProbabilidadesAcumuladas(probabilidades)
    res = ""
    for i in range(n):
        x = random.random()
        #1. Obtiene las probabilidades acumuladas mayores que x
        #2. Se queda con la menor
        #3.Obtiene el indice de esa probabilidad
        #4.Obtiene el simbolo del alfabeto correspondiente al indice de la probablidad
        res+=(alfabeto[prob_acum.index([p for p in prob_acum if  x < p][0])])
    return res

#Desarrollar una función en Python que reciba: una lista con el alfabeto de una fuente, otra
# con su distribución de probabilidades y un número entero N. Esta función debe generar
# dos nuevas listas con la extensión de orden N y su distribución de probabilidades.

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

#Al cabo de mucho tiempo, las probabilidades de los simbolos se estabilizan y convergen
def vector_estacionario(mat: list, tolerancia=0.01):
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

def entropia_fuente_no_nula(mat:list, tolerancia=0.0000001):
    # H = sum_i V_i * H_j, donde H_j es la entropía de la columna j
    vector = vector_estacionario(mat, tolerancia)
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

def esMemoriaNula(matriz:list, tolerancia=0.1):
    return max([max(x) - min(x) for x in matriz]) <= tolerancia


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
def getAlfabeto(cadena):
    return sorted(set(cadena))
def getMatriz(cadena):
    # Matriz de transicion: matriz[i][j] = P(simbolo i | anterior j)
    # Filas = simbolo nuevo, columnas = simbolo anterior (cada columna suma 1)
    alfabeto = sorted(set(cadena))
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

    # normaliza: divide cada conteo por el total de su columna para obtener probabilidades
    matriz = [[round(x[i]/suma_col[i], 6) for i in range(len(x))] for x in matriz]

    return matriz
