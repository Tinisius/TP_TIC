# Dada una lista que representa una distribución de probabilidades de una fuente de
# memoria nula, desarrollar funciones en Python que resuelvan lo siguiente:
# a. generar otra lista con la cantidad de información en bits de cada símbolo (utilizar
# comprensión de listas).
# b. obtener la entropía de la fuente (utilizar la función anterior).
from math import log2

def cantidad_informacion(probabilidades:list) -> list:
    return [log2(1/p) for p in probabilidades]

def entropia_fuente(fuente: list) -> float:
    info = cantidad_informacion(fuente)
    res = 0.0
    for i in range(len(fuente)):
        res += fuente[i] * info[i]
    return res

# lista_probabilidades = [0.1, 0.5, 0.3, 0.1]
# print(cantidad_informacion(lista_probabilidades))
# print(entropia_fuente(lista_probabilidades))






