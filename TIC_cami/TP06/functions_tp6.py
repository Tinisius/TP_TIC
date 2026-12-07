import math

# Convención usada en todo el archivo:
#   priori  -> lista con P(ai)               (una por símbolo de entrada)
#   matriz  -> matriz[i][j] = P(bj/ai)       (filas = entradas, columnas = salidas)
#   r = cantidad de entradas (filas), s = cantidad de salidas (columnas)


# ---------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------

def entropia(probabilidades):
    # H = sum p * log2(1/p). Los p = 0 no aportan nada, se saltean.
    return sum(p * math.log2(1 / p) for p in probabilidades if p > 0)


def columna(matriz, j):
    return [fila[j] for fila in matriz]


def mostrar_matriz(matriz, decimales=4):
    for fila in matriz:
        print("   " + "  ".join(f"{x:.{decimales}f}" for x in fila))


# ---------------------------------------------------------------
# Ej 2: matriz del canal a partir de las secuencias
# ---------------------------------------------------------------

def frecuencias_relativas(cadena):
    # P(x) = veces que aparece x / largo de la cadena.
    # Sirve para la entrada (a priori) y para la salida (ej 8).
    # Los símbolos se toman en orden alfabético.
    alfabeto = sorted(set(cadena))
    return [cadena.count(x) / len(cadena) for x in alfabeto]


def matriz_canal(entrada, salida):
    # P(bj/ai) = veces que entró ai y salió bj / veces que entró ai
    alf_a = sorted(set(entrada))
    alf_b = sorted(set(salida))
    matriz = []
    for a in alf_a:
        # todo lo que salió cada vez que entró 'a'
        salidas_de_a = [b for x, b in zip(entrada, salida) if x == a]
        matriz.append([salidas_de_a.count(b) / len(salidas_de_a) for b in alf_b])
    return matriz


# ---------------------------------------------------------------
# Ej 7: probabilidades de salida, a posteriori y simultáneas
# ---------------------------------------------------------------

def probabilidades_salida(priori, matriz):
    # P(bj) = sum_i P(ai) * P(bj/ai)
    r, s = len(matriz), len(matriz[0])
    return [sum(priori[i] * matriz[i][j] for i in range(r)) for j in range(s)]


def probabilidades_simultaneas(priori, matriz):
    # P(ai,bj) = P(ai) * P(bj/ai)  -> cada fila se multiplica por su P(ai)
    return [[priori[i] * p for p in matriz[i]] for i in range(len(matriz))]


def probabilidades_a_posteriori(priori, matriz):
    # Bayes: P(ai/bj) = P(ai,bj) / P(bj)
    # Si P(bj) = 0 esa salida nunca ocurre, se deja en 0.
    # Devuelve post[i][j] = P(ai/bj) (misma forma que la matriz del canal).
    pb = probabilidades_salida(priori, matriz)
    conj = probabilidades_simultaneas(priori, matriz)
    r, s = len(matriz), len(matriz[0])
    return [[conj[i][j] / pb[j] if pb[j] > 0 else 0 for j in range(s)] for i in range(r)]


# ---------------------------------------------------------------
# Ej 11: entropías a posteriori
# ---------------------------------------------------------------

def entropias_a_posteriori(priori, matriz):
    # H(A/bj) = entropía de la columna j de la matriz a posteriori
    post = probabilidades_a_posteriori(priori, matriz)
    return [entropia(columna(post, j)) for j in range(len(post[0]))]


# ---------------------------------------------------------------
# Ej 15: ruido, pérdida, entropía afín e información mutua
# (por definición: sumas sobre P(a,b), sin usar las relaciones)
# ---------------------------------------------------------------

def equivocacion(priori, matriz):
    # Ruido: H(A/B) = sum P(a,b) * log2( 1 / P(a/b) )
    conj = probabilidades_simultaneas(priori, matriz)
    post = probabilidades_a_posteriori(priori, matriz)
    total = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if conj[i][j] > 0:
                total += conj[i][j] * math.log2(1 / post[i][j])
    return total


def perdida(priori, matriz):
    # H(B/A) = sum P(a,b) * log2( 1 / P(b/a) )
    conj = probabilidades_simultaneas(priori, matriz)
    total = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if conj[i][j] > 0:
                total += conj[i][j] * math.log2(1 / matriz[i][j])
    return total


def entropia_afin(priori, matriz):
    # H(A,B) = sum P(a,b) * log2( 1 / P(a,b) )
    conj = probabilidades_simultaneas(priori, matriz)
    total = 0
    for fila in conj:
        for p in fila:
            if p > 0:
                total += p * math.log2(1 / p)
    return total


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


# ---------------------------------------------------------------
# Ej 18: canal sin ruido / determinante
# ---------------------------------------------------------------

def es_sin_ruido(matriz):
    # Un solo elemento distinto de cero en cada COLUMNA
    # (viendo la salida se sabe con certeza qué entró)
    return all(sum(1 for p in columna(matriz, j) if p != 0) == 1 for j in range(len(matriz[0])))


def es_determinante(matriz):
    # Un solo elemento distinto de cero en cada FILA
    # (cada entrada va siempre a la misma salida)
    return all(sum(1 for p in fila if p != 0) == 1 for fila in matriz)


# ---------------------------------------------------------------
# Ej 20: canales en serie
# ---------------------------------------------------------------

def canal_serie(m1, m2):
    # A -> m1 -> B -> m2 -> C
    # P(ck/ai) = sum_j P(bj/ai) * P(ck/bj)  -> es el producto de matrices m1 x m2
    r, s, t = len(m1), len(m2), len(m2[0])
    return [[sum(m1[i][j] * m2[j][k] for j in range(s)) for k in range(t)] for i in range(r)]


# ---------------------------------------------------------------
# Ej 22: reducción suficiente de dos columnas
# ---------------------------------------------------------------

def se_pueden_combinar(matriz, j1, j2):
    # Reducción suficiente: las columnas j1 y j2 deben ser proporcionales,
    # P(b1/a) = k * P(b2/a) para toda a.
    # Se chequea sin dividir (así los ceros no molestan):
    # dos columnas u, v son proporcionales si u[i]*v[k] == u[k]*v[i] para todo par de filas.
    u, v = columna(matriz, j1), columna(matriz, j2)
    for i in range(len(u)):
        for k in range(len(u)):
            if not math.isclose(u[i] * v[k], u[k] * v[i], abs_tol=1e-9):
                return False
    return True


def matriz_determinante(matriz, j1, j2):
    # Canal determinante de s entradas y s-1 salidas que junta las salidas j1 y j2.
    # Cada salida original va a una sola salida nueva:
    #   - j2 va a parar al mismo lugar que j1
    #   - las columnas que estaban después de j2 se corren un lugar a la izquierda
    j1, j2 = min(j1, j2), max(j1, j2)
    s = len(matriz[0])
    det = [[0.0] * (s - 1) for _ in range(s)]
    for j in range(s):
        if j == j2:
            destino = j1
        elif j > j2:
            destino = j - 1
        else:
            destino = j
        det[j][destino] = 1.0
    return det


# ---------------------------------------------------------------
# Ej 23: todas las reducciones suficientes
# ---------------------------------------------------------------

def buscar_par_combinable(matriz):
    # Devuelve el primer par de columnas (j1, j2) que se puede combinar, o None.
    s = len(matriz[0])
    for j1 in range(s):
        for j2 in range(j1 + 1, s):
            if se_pueden_combinar(matriz, j1, j2):
                return j1, j2
    return None


def reducir_canal(matriz):
    # Mientras haya dos columnas proporcionales, se combinan
    # poniendo un canal determinante en serie (ej 20 + ej 22).
    par = buscar_par_combinable(matriz)
    while par is not None:
        matriz = canal_serie(matriz, matriz_determinante(matriz, *par))
        par = buscar_par_combinable(matriz)
    return matriz


# ---------------------------------------------------------------
# Ej 25: capacidad de canales determinantes y sin ruido
# ---------------------------------------------------------------

def capacidad_determinante(matriz):
    # H(B/A) = 0 -> I = H(B), máxima cuando las salidas son equiprobables.
    # C = log2(cantidad de salidas). Solo se cuentan las salidas que pueden
    # ocurrir (columnas que no son todas cero).
    salidas = sum(1 for j in range(len(matriz[0])) if any(columna(matriz, j)))
    return math.log2(salidas)


def capacidad_sin_ruido(matriz):
    # H(A/B) = 0 -> I = H(A), máxima con entradas equiprobables.
    # C = log2(cantidad de entradas)
    return math.log2(len(matriz))


# ---------------------------------------------------------------
# Ej 26: capacidad de un canal binario por barrido
# ---------------------------------------------------------------

def capacidad_binaria(matriz, paso):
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


# ---------------------------------------------------------------
# Ej 30: probabilidad de error con máxima posibilidad
# ---------------------------------------------------------------

def probabilidad_error(priori, matriz):
    # Regla de máxima posibilidad: para cada salida bj se decide la entrada
    # a* con mayor P(bj/a) (el mayor valor de la columna j de la matriz).
    # Se acierta con probabilidad P(a*, bj) = P(a*) * P(bj/a*).
    # PE = 1 - sum_j P(a*, bj)
    aciertos = 0
    for j in range(len(matriz[0])):
        col = columna(matriz, j)
        a_elegida = col.index(max(col))
        aciertos += priori[a_elegida] * matriz[a_elegida][j]
    return 1 - aciertos
