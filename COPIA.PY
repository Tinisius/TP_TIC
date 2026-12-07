import os
import sys
# Añade el directorio padre (dos niveles arriba o ajustando los niveles) a sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from functions.functions import *
from functions.functions2 import *

# - - - - - - - - - - - - PARCIAL 2 - - - - - - - - - - - -

def perdida(priori, matriz):
    # H(B/A) = sum P(a,b) * log2( 1 / P(b/a) )
    conj = probabilidades_simultaneas(priori, matriz)
    total = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if conj[i][j] > 0:
                total += conj[i][j] * math.log2(1 / matriz[i][j])
    return total

def probabilidades_simultaneas(priori, matriz):
    # P(ai,bj) = P(ai) * P(bj/ai)  -> cada fila se multiplica por su P(ai)
    return [[priori[i] * p for p in matriz[i]] for i in range(len(matriz))]

def probabilidades_salida(priori, matriz):
    # P(bj) = sum_i P(ai) * P(bj/ai)
    r, s = len(matriz), len(matriz[0])
    return [sum(priori[i] * matriz[i][j] for i in range(r)) for j in range(s)]


def informacion_mutua(priori, matriz):
    # I(A,B) = sum P(a,b) * log2( P(a,b) / (P(a) * P(b)) )
    conj = probabilidades_simultaneas(priori, matriz)
    pb = probabilidades_salida(priori, matriz)
    total = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if conj[i][j] > 0:
                total += conj[i][j] * math.log2(conj[i][j] / (priori[i] * pb[j]))
    return total

def capacidad_binaria(matriz, paso=0.00001):
    # Prueba P(a1) = 0, paso, 2*paso, ..., 1 (con P(a2) = 1 - P(a1))
    # y se queda con la mayor información mutua.
    # Devuelve (capacidad, P(a1) que la logra).
    mejor_i, mejor_p = -1, 0
    n = round(1 / paso)
    for k in range(n + 1):
        p = k * paso
        i = informacion_mutua([p, 1 - p], matriz)
        if i > mejor_i:
            mejor_i, mejor_p = i, p
    return mejor_i, mejor_p

def canal_acoplado(m1, m2):
    # A -> m1 -> B -> m2 -> C
    # P(ck/ai) = sum_j P(bj/ai) * P(ck/bj)  -> es el producto de matrices m1 x m2
    r, s, t = len(m1), len(m2), len(m2[0])
    return [[sum(m1[i][j] * m2[j][k] for j in range(s)) for k in range(t)] for i in range(r)]

canal1 = [[0.5, 0, 0.5, 0], [0, 0.3, 0, 0.7]]

canal2 = [[0, 1], [1, 0], [0, 1], [1, 0]]

mejor_i, mejor_p = capacidad_binaria(canal1)

print("probabilidades a priori optimas para 0 (canal 1): ", mejor_p)

print("probabilidades a priori optimas para 1 (canal 1): ", 1 - mejor_p)

print("equivocacion del canal 1: ", equivocacionCanal(canal1, [mejor_p, 1-mejor_p]))

print("perdida del canal 1: ", perdidaCanal(canal1, [mejor_p, 1-mejor_p]))

print("informacion mutua del canal 1: ", informacion_mutua([mejor_p, 1-mejor_p], canal1))

print("probabilidad de error del canal 1: ", probabilidadError(canal1, [mejor_p, 1-mejor_p]))

#canal 2

mejor_p_2 = 0.5

print("equivocacion del canal 2: ", equivocacionCanal(canal2, [mejor_p_2, 1-mejor_p_2]))

print("perdida del canal 2: ", perdidaCanal(canal2, [mejor_p_2, 1-mejor_p_2]))

print("informacion mutua del canal 2: ", informacion_mutua([mejor_p_2, 1-mejor_p_2], canal2))

print("probabilidad de error del canal 2: ", probabilidadError(canal2, [mejor_p_2, 1-mejor_p_2]))

#canal acoplado

canal_acoplado = canal_acoplado(canal1, canal2)

mejor_i_acop, mejor_p_acop = capacidad_binaria(canal_acoplado)

print("equivocacion del canal acoplado: ", equivocacionCanal(canal_acoplado, [mejor_p_acop, 1-mejor_p_acop]))

print("perdida del canal acoplado: ", perdidaCanal(canal_acoplado, [mejor_p_acop, 1-mejor_p_acop]))

print("informacion mutua del canal acoplado: ", informacion_mutua([mejor_p_acop, 1-mejor_p_acop], canal_acoplado))

print("probabilidad de error del canal acoplado: ", probabilidadError(canal_acoplado, [mejor_p_acop, 1-mejor_p_acop]))