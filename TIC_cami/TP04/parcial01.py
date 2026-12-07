# 1. Para cada uno de los siguientes mensajes, emitidos por fuentes de información:

# a. Determinar el alfabeto y las probabilidades de sus símbolos
# b. Obtener la matriz de transición de la fuente
# c. Estimar si se trata de una fuente de memoria nula o no nula
# d. Calcular la entropía de la fuente
# e. Si es una fuente de memoria nula, generar la extensión de orden 2 y calcular su entropía a partir de sus probabilidades
# f. Si es una fuente con memoria, obtener el vector estacionario
from math import log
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


def esMemoriaNula(matriz:list, tolerancia=0.001):
    return max([max(x) - min(x) for x in matriz]) <= tolerancia


def getAlfabetoCodigo(codigo):
    return sorted(set("".join(codigo)))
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



def cantidad_informacion(probabilidades:list, base=2) -> list:
    return [log(1/p, base) for p in probabilidades]

def entropia_fuente(probabilidades: list, base=2) -> float:
    info = cantidad_informacion(probabilidades, base)
    res = 0.0
    for i in range(len(probabilidades)):
        res += probabilidades[i] * info[i]
    return res

def recorrer_dfs(nodo_actual, matriz, visitados):
   
    visitados.add(nodo_actual)
    num_nodos = len(matriz)
    
    for vecino in range(num_nodos):
        # Si existe arista y el vecino no ha sido visitado, avanzamos
        if matriz[nodo_actual][vecino] != 0 and vecino not in visitados:
            recorrer_dfs(vecino, matriz, visitados)


def es_conexo(matriz):
    
    if not matriz:
        return True
        
    num_nodos = len(matriz)
    visitados = set()
    recorrer_dfs(0, matriz, visitados)

    # es conexo si visitamos la totalidad de los nodos
    return len(visitados) == num_nodos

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
        
        # Copia el contenido para evitar problemas de referencia
        vector_ant = vector.copy() 

    return vector
def entropia_fuente_no_nula(mat:list, tolerancia=0.0000001):
    # H = sum_i V_i * H_i, donde H_i es la entropía de la columna i
    vector = vector_estacionario(mat, tolerancia)
    res=0

    # Recorre cada columna i (símbolo de origen)
    for i in range(len(mat)):
        sum_col = 0
        # Suma p*log2(1/p) de cada elemento de la columna i
        for fila in mat:
            p = fila[i]
            if p != 0:  
                sum_col += p*log(1/p, 2)
        # entropía de la columna por la probabilidad estacionaria de i
        res += sum_col*vector[i]
    return res

def getLongitudMedia(codigo, probabilidades):
    return sum([prob*len(cod) for cod,prob in zip(codigo, probabilidades)])



# for mensaje in [";;,;,;:,,,.;,,.,,,::,;;;,:;.,,;:,,,:..;,;;.,;,,.:;","-+-+*//++///*/-////+---////-+/+--+-+/-/+-+/-+*++//"]:
#     alf, prob = getAlfabetoProbabilidades(mensaje)
#     matriz = getMatriz(mensaje)
#     memoria_nula = esMemoriaNula(matriz, 0.01)
    
        
#     print(f"MENSAJE:\t{mensaje}\nALFABETO:\t{alf}\n")
    
#     print("PROBABILIDADES: \n")
    
#     for simbolo, p in zip(alf, prob):
#         print(f"P({simbolo}): {p}\n")
    
#     print(f"MATRIZ DE TRANSICION:\t{matriz}\n{"FUENTE DE MEMORIA NULA" if memoria_nula else "FUENTE CON MEMORIA"}\n")
    
#     if(memoria_nula):
#         alf_ext_2, prob_ext_2 = extension(alf,prob,2)
#         entropia_ord_2 = entropia_fuente(prob_ext_2)
#         print(f"ENTROPIA H(S)=\t{entropia_fuente(prob)}\n--- EXTENSION ORDEN 2 ---\nENTROPIA H(S^2):\t{entropia_ord_2}\nALFABETO:\t{alf_ext_2}\n")
#         print("PROBABILIDADES: \n")
#         for simbolo, p in zip(alf_ext_2, prob_ext_2):
#                 print(f"P({simbolo}): {p}\n")
#     else:
#         if es_conexo(matriz):
#             print(f"ENTROPIA H(S):\t{entropia_fuente_no_nula(matriz,0.001)}\nVECTOR ESTACINARIO: {vector_estacionario(matriz, 0.00001)}\n\n")
#         else:
#             print("La fuente no es ergodica, no se puede calcular el vector estacionario\n\n")
            
        
        



