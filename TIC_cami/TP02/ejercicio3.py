# Suponiendo una fuente de memoria nula, dada por el resultado de la tirada de un dado,
# calcular la entropía en los siguientes casos:

# a. Los sucesos son equiprobables

# b. Las probabilidades son: P(1) = 1/9, P(2) = 1/6, P(3) = 1/9, P(4) = 1/9, P(5) = 1/6 y
# P(6) = 1/3
from math import log2
def cantidad_informacion(probabilidades:list) -> list:
    return [log2(1/p) for p in probabilidades]

def entropia_eq(n):
    return log2(1/(1/n))

def entropia_fuente(fuente_prob: list) -> float:
    info = cantidad_informacion(fuente_prob)
    res = 0.0
    for i in range(len(fuente_prob)):
        res += fuente_prob[i] * info[i]
    return res

dado = [i+1 for i in range(6)]
prob_dado = [1/len(dado) for i in range(len(dado))]
prob_dado_b = [1/9, 1/6, 1/9, 1/9, 1/6, 1/3]
print(entropia_eq(len(dado)))
print(f"A. {entropia_fuente(prob_dado)}")
print(f"B. {entropia_fuente(prob_dado_b)}")


