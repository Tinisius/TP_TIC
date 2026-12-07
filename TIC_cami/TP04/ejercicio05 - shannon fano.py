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
from parcial01 import extension, getLongitudMedia
from ejercicio01 import cumpleShannon

def shannon_fano_extension(alfabeto, probabilidades, n):
    # se genera la extensión de orden n y se codifica cada símbolo extendido
    alf_ext, prob_ext = extension(alfabeto, probabilidades, n)
    return alf_ext, prob_ext, shannon_fano(prob_ext)

# Codificar la extensión de orden 2 mediante el algoritmo de Shannon-Fano
# Comprobar si las codificaciones cumplen con el Primer Teorema de Shannon
w = 0.7
alfabeto = ['s1', 's2']
probabilidades = [w, 1-w]
alf_ext, prob_ext, codigos = shannon_fano_extension(alfabeto, probabilidades, 2)
print(f"--- EXTENSION ORDEN {2} ---")
for s, p, c in zip(alf_ext, prob_ext, codigos):
    print(f"{s}\t{p:.3f}\t{c}")
print(f"Ln/n: {getLongitudMedia(codigos, prob_ext)/2}")
print(cumpleShannon(probabilidades, codigos, 2))