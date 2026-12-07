from math import log2

# Dadas las siguientes fuentes de memoria nula:
# Alfabeto          {x, y, z}           {0, 1}          {A, B, C, D}
# Probabilidades    {0.5, 0.1, 0.4}     {0.5, 0.5}      {0.1, 0.3, 0.4, 0.2}

# a. Obtener la cantidad de información de cada símbolo
# b. Calcular la entropía de la fuente

def cantidad_informacion(probabilidades:list) -> list:
    return [round(log2(1/p),2) for p in probabilidades]

def entropia_fuente(fuente_prob: list) -> float:
    info = cantidad_informacion(fuente_prob)
    res = 0.0
    for i in range(len(fuente_prob)):
        res += fuente_prob[i] * info[i]
    return res

def ejercicio4(alf, prob):
    cant_inf = cantidad_informacion(prob)
    print(f"ALFABETO: {alf} -- PROBABILIDADES: {prob} -- CANTIDAD DE INFORMACIÓN: {cant_inf}bits -- ENTROPIA: {entropia_fuente(prob)}\n")

alfabetos = [["x", "y", "z"],["0", "1"],["A", "B", "C", "D"]]
probabilidades = [[0.5,0.1,0.4], [0.5,0.5], [0.1,0.3,0.4,0.2]]

for i in range(len(alfabetos)):
    ejercicio4(alfabetos[i], probabilidades[i])
