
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

def formatea_fuente(mensaje):
    alfabeto = []
    probabilidades = []
    for m in mensaje:
        if m in alfabeto:
            probabilidades[alfabeto.index(m)] += 1
        else:
            alfabeto.append(m)
            probabilidades.append(1)
    n = len(mensaje)
    probabilidades = [round(p/n, 2) for p in probabilidades]
    return alfabeto, probabilidades


alf, prob = formatea_fuente("ABDAACAABACADAABDAADABDAAABDCDCDCDC")
for i in range(len(alf)):
    print(f"P({alf[i]}): {prob[i]}")
print(round(entropia_fuente(prob),2))