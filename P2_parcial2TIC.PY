import math
# - - - - - - - - - - - - PARCIAL 2 - - - - - - - - - - - -

#H(A)
def entropiaAprioriA(matriz, entrada: str):
    filas = len(matriz) #R
    probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    entropia = 0

    for i in range(filas):
        if probsEntrada[i] > 0:
            entropia += probsEntrada[i] *  math.log(1 / probsEntrada[i], 2)
    return entropia

#H(A/B)
def equivocacionCanal(matriz, entrada):
    if isinstance(entrada, str):
        probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    else:
        probsEntrada = entrada
        
    filas = len(matriz)
    cols = len(matriz[0])
    equivocacion = 0

    for j in range(cols):   # por cada COLUMNA (salida bj) => P(bj) = suma de P(ai) * P(bj/ai)
        probSalida = 0
        for i in range(filas):      #iteramos por cada fila de esa columna 
            probSalida += probsEntrada[i] * matriz[i][j]

        if probSalida == 0:    # salida imposible, no aporta
            continue

        # H(A/bj) = suma de P(ai/bj) * log2(1/P(ai/bj))
        entropiaColumna = 0
        for i in range(filas):
            pPosteriori = probsEntrada[i] * matriz[i][j] / probSalida   # teorema de bayes
            if pPosteriori > 0: #valido division por 0
                entropiaColumna += pPosteriori * math.log(1 / pPosteriori, 2)

        equivocacion += probSalida * entropiaColumna

    return equivocacion

def probabilidadesTexto(mensaje):
    #recibe un string y calcula la prob de cada simbolo a modo de diccionario
    alfabeto = []
    repeticiones = []
    for char in mensaje:
        if char in alfabeto:
            i = alfabeto.index(char)
            repeticiones[i] += 1
        else:
            alfabeto.append(char)
            repeticiones.append(1)

    probs = [round(count / len(mensaje), 4) for count in repeticiones]

    return dict(zip(alfabeto, probs))   #en formato {"a":0.2346, "b":0.4307}

#qué tan seguido te equivocas al adivinar la entrada cuando solo ves la salida
def probabilidadError(matriz, entrada: str):
    if isinstance(entrada, str):
        probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    else:
        probsEntrada = entrada
    error = 0

    for j in range(len(matriz[0])):         #por cada COLUMNA (salida bj)
        conjuntas = []      #probabilidades conjuntas de esa columna, es decir P(ai) * P(bj/ai)
        for i in range(len(matriz)):        #por cada FILA de esa columna
            conjuntas.append(probsEntrada[i] * matriz[i][j])    #P(ai) * P(bj/ai)

        error += sum(conjuntas) - max(conjuntas)    #todo menos la entrada elegida

    return error

#H(A/B)
def equivocacionCanal(matriz, entrada):
    if isinstance(entrada, str):
        probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    else:
        probsEntrada = entrada
        
    filas = len(matriz)
    cols = len(matriz[0])
    equivocacion = 0

    for j in range(cols):   # por cada COLUMNA (salida bj) => P(bj) = suma de P(ai) * P(bj/ai)
        probSalida = 0
        for i in range(filas):      #iteramos por cada fila de esa columna 
            probSalida += probsEntrada[i] * matriz[i][j]

        if probSalida == 0:    # salida imposible, no aporta
            continue

        # H(A/bj) = suma de P(ai/bj) * log2(1/P(ai/bj))
        entropiaColumna = 0
        for i in range(filas):
            pPosteriori = probsEntrada[i] * matriz[i][j] / probSalida   # teorema de bayes
            if pPosteriori > 0: #valido division por 0
                entropiaColumna += pPosteriori * math.log(1 / pPosteriori, 2)

        equivocacion += probSalida * entropiaColumna

    return equivocacion

#H(B/A)
def perdidaCanal(matriz, entrada):
    if isinstance(entrada, str):
        probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    else:
        probsEntrada = entrada

    perdida = 0
    for i in range(len(matriz)):        # por cada FILA (entrada ai)
        entropiaFila = 0
        for j in range(len(matriz[0])):     #iteramos por cada columna de esa fila
            p = matriz[i][j]
            if p > 0:
                entropiaFila += p * math.log(1 / p, 2)
        perdida += probsEntrada[i] * entropiaFila
    return perdida

#I(A,B)
def informacionMutua(matriz, entrada: str):
    return entropiaAprioriA(matriz, entrada) - equivocacionCanal(matriz, entrada)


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

#canal acoplado

canal_acop = canal_acoplado(canal1, canal2)
print(canal_acop)

mejor_i_acop, mejor_p_acop = capacidad_binaria(canal_acoplado)

print("equivocacion del canal acoplado: ", equivocacionCanal(canal_acop, [mejor_p_acop, 1-mejor_p_acop]))

print("perdida del canal acoplado: ", perdidaCanal(canal_acop, [mejor_p_acop, 1-mejor_p_acop]))

print("informacion mutua del canal acoplado: ", informacion_mutua([mejor_p_acop, 1-mejor_p_acop], canal_acop))

print("probabilidad de error del canal acoplado: ", probabilidadError(canal_acop, [mejor_p_acop, 1-mejor_p_acop]))