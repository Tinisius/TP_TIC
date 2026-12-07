# 15. Codificar funciones en Python que resuelvan los siguiente:
# a. Dada una cadena de caracteres que representa un mensaje emitido por una fuente,
# devolver una lista con su alfabeto y su matriz de transición.

# b. Dados un número entero N, una lista que contenga el alfabeto de una fuente y su
# matriz de transición, simular la generación de una cadena de caracteres de longitud
# N emitida por esa fuente.

# c. Dada una matriz de transición y una tolerancia máxima, determinar si se trata de
# una fuente de memoria nula o una fuente con memoria.

# Convención usada en todo el archivo:
#   matriz[i][j] = P(alfabeto[i] | alfabeto[j])
#   -> la FILA es el símbolo nuevo y la COLUMNA es el símbolo anterior,
#      por eso cada COLUMNA debe sumar 1.
import random
from ejercicio2 import getProbabilidadesAcumuladas
from ejercicio14 import entropia_fuente_no_nula
def getAlfabetoMatriz(cadena):
    """Inciso a. Devuelve el alfabeto (ordenado) y la matriz de transición de la cadena.

    Cuenta cada par de símbolos consecutivos (cadena[i-1] -> cadena[i]) y después
    divide cada columna por su total para pasar de frecuencias a probabilidades.
    """
    alfabeto = sorted(set(cadena))
    matriz = [ [0 for y in alfabeto] for x in alfabeto ]
    # cantidad de veces que cada simbolo fue "anterior" (o sea, el total de cada columna)
    suma_col = [0 for x in alfabeto]

    # CORRECCIÓN: antes el bucle arrancaba en 0 y suma_col contaba TODAS las apariciones
    # de cada símbolo. El denominador de la columna j es la cantidad de veces que j fue
    # el símbolo ANTERIOR, es decir sin contar la última letra de la cadena (no tiene
    # sucesor). Por eso las columnas no sumaban 1. Ahora se recorren los pares (i-1, i)
    # y se acumula sobre pos_anterior.
    for i in range(1, len(cadena)):
        pos_nuevo = alfabeto.index(cadena[i])
        pos_anterior = alfabeto.index(cadena[i-1])
        matriz[pos_nuevo][pos_anterior] += 1
        suma_col[pos_anterior] += 1

    matriz = [[x[i]/suma_col[i] for i in range(len(x))] for x in matriz]

    return alfabeto, matriz

def getColumna(matriz, col)->list:
    """Devuelve la columna col de la matriz como lista."""
    return [x[col] for x in matriz]

def sumarColumna(matriz, col):
    """Suma los valores de la columna col (sirve para verificar que dé 1)."""
    return sum([x[col] for x in matriz])

def generarSimbolo(alfabeto,probabilidades):
    prob_acum = getProbabilidadesAcumuladas(probabilidades)
    
    x = random.random()
    index = prob_acum.index([p for p in prob_acum if  x < p][0])
    
    return alfabeto[index], index

 
   
def inciso_b(n, alfabeto, matriz):
    """Inciso b. Simula una cadena de longitud n emitida por la fuente con memoria.

    Cada símbolo se sortea usando las probabilidades acumuladas de la columna
    correspondiente al símbolo generado inmediatamente antes.
    """
    if n <= 0:
        return ""

    # matriz de prob. acum. por columnas: prob_acum[j] corresponde al simbolo anterior j
    matriz_prob_acum = [getProbabilidadesAcumuladas(getColumna(matriz, j)) for j in range(len(alfabeto))]

    # CORRECCIÓN: el primer símbolo no tiene anterior, así que no hay columna que usar.
    # Antes se hacía int(max(candidatas)), que mezclaba probabilidades con índices y
    # sólo podía devolver 0 o 1. Ahora se elige al azar dentro del alfabeto.


    mensaje, indice_simbolo = generarSimbolo(alfabeto, [sum(x)/len(matriz) for x in matriz])
  

    for i in range(n - 1):
        prob_acum = matriz_prob_acum[indice_simbolo]
        x = random.random()
        # 1. se queda con las prob. acumuladas mayores que x
        # 2. toma la primera (la menor)
        # 3. busca su indice y obtiene el simbolo
        indice_simbolo = prob_acum.index([p for p in prob_acum if x < p][0])
        mensaje += alfabeto[indice_simbolo]

    return mensaje


def esMemoriaNula(matriz:list, tolerancia=0.1):
    return max([max(x) - min(x) for x in matriz]) <= tolerancia

    


# BBAAACCAAABCCCAACCCBBACCAABBAA
# CAAACAABAACBBCABACCAAABCBBACC
# mensajes = [".;.:.:.::;:,::.;:,::,;,:;.:.;.;;:,.::.:,.:.;:::::.","+-/+/-//-/*-/**-*---////-+--*+*/-----/--+/++--*/-+", "]]]([[]))([(])]([]([([([)([([([[([))][([([[([)([(]", ";;,;,;:,,,.;,,.,,,::,;;;,:;.,,;:,,,:..;,;;.,;,,.:;", "-+-+*//++///*/-////+---////-+/+--+-+/-/+-+/-+*++//", ")[))[([()))()[[]](([[)))])))][))(][)[[[)()]))[)[])"]
# for m in mensajes:
#     alf, mat = getAlfabetoMatriz(m)
#     mem_nula = esMemoriaNula(mat)
#     entropia = entropia_fuente_no_nula(mat, 0.00001)
#     # print(f"--- ALFABETO ---\n{alf}\n---MATRIZ---\n{mat}\n")
#     # print(f"--- GENERACION ---\n{inciso_b(30, alf, mat)}\n")
#     print(f"--- {mensajes.index(m)}: {"MEMORIA NULA" if mem_nula else "CON MEMORIA" }\t H(S)={entropia} ---\n")
