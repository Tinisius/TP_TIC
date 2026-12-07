import math
def getAlfabetoProbabilidades(fuente):
    alfabeto = sorted(set(fuente))
    probabilidades = [0 for _ in range(len(alfabeto))]
    for s in fuente: #cuenta las apariciones de un simbolo
        probabilidades[alfabeto.index(s)] += 1
    n = len(fuente)
    probabilidades = [p/n for p in probabilidades]
    return alfabeto, probabilidades


def getMatrizCanal(entrada, salida):
    # P(bj/ai) = veces que entró ai y salió bj / veces que entró ai
    alf_a = sorted(set(entrada))
    alf_b = sorted(set(salida))
    matriz = []
    for a in alf_a:
        # todo lo que salió cada vez que entró 'a'
        salidas_de_a = [b for x, b in zip(entrada, salida) if x == a]
        matriz.append([salidas_de_a.count(b) / len(salidas_de_a) for b in alf_b])
    return matriz

def columna(matriz, j):
    return [fila[j] for fila in matriz]

def es_sin_ruido(matriz):
    # Un solo elemento distinto de cero en cada COLUMNA
    # (viendo la salida se sabe con certeza qué entró)
    return all(sum(1 for p in columna(matriz, j) if p != 0) == 1 for j in range(len(matriz[0])))


def es_determinante(matriz):
    # Un solo elemento distinto de cero en cada FILA
    # (cada entrada va siempre a la misma salida)
    return all(sum(1 for p in fila if p != 0) == 1 for fila in matriz)

def clasificacion(matriz):
    sin_ruido = es_sin_ruido(matriz)
    determinante = es_determinante(matriz)
    if sin_ruido and determinante:
        return "Canal sin ruido y determinante"
    elif sin_ruido:
        return "Canal sin ruido"
    elif determinante:
        return "Canal determinante"
    else:
        return "Ninguno"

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

def probabilidades_salida(priori, matriz):
    # P(bj) = sum_i P(ai) * P(bj/ai)
    r, s = len(matriz), len(matriz[0])
    return [sum(priori[i] * matriz[i][j] for i in range(r)) for j in range(s)]

 
def ruido(priori, matriz):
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

def buscar_par_combinable(matriz):
    # Devuelve el primer par de columnas (j1, j2) que se puede combinar, o None.
    s = len(matriz[0])
    for j1 in range(s):
        for j2 in range(j1 + 1, s):
            if se_pueden_combinar(matriz, j1, j2):
                return j1, j2
    return None
def canal_acoplado(m1, m2):
    # A -> m1 -> B -> m2 -> C
    # P(ck/ai) = sum_j P(bj/ai) * P(ck/bj)  -> es el producto de matrices m1 x m2
    r, s, t = len(m1), len(m2), len(m2[0])
    return [[sum(m1[i][j] * m2[j][k] for j in range(s)) for k in range(t)] for i in range(r)]


def reducir_canal(matriz):
    # Mientras haya dos columnas proporcionales, se combinan
    # poniendo un canal determinante en serie (ej 20 + ej 22).
    par = buscar_par_combinable(matriz)
    while par is not None:
        matriz = canal_acoplado(matriz, matriz_determinante(matriz, *par))
        par = buscar_par_combinable(matriz)
    return matriz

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

#calcula de forma aproximada la capacidad de un canal binario
def getCapacidadBarrido(matriz, paso):
    # Devuelve (capacidad, P(0), P(1)).
    mejor_i = -1
    mejor_p = 0
    n = round(1 / paso)   # cantidad de pasos entre 0 y 1
    for k in range(n + 1):
        p = k * paso
        i = informacion_mutua([p, 1 - p], matriz)
        if i > mejor_i:
            mejor_i = i
            mejor_p = p
    return mejor_i, mejor_p, 1 - mejor_p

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


def cadena_a_matriz(cad, col=8):
    mat = []
    fila = []
    for i in range(len(cad)):
        if(i != 0 and i%col == 0):
            mat.append(fila)
            fila = []
        fila.append(cad[i])
    mat.append(fila)
    return mat

def paridad_cruzada_ok(mat):
    # toma toda la fila excepto el último elemento
    paridad_vertical = "".join(mat[0])
    paridad_horizontal = "".join([fila[-1] for fila in mat])
    return paridad_vertical.count('1') % 2 == 0 and paridad_horizontal.count('1') % 2 == 0 

def descifrar_ascii(mat):
    # matriz[1:] elimina la primera fila
    # fila[:-1] elimina la última columna de cada fila
    matriz_ascii = ["".join(fila[:-1]) for fila in mat[1:]]
    return "".join([chr(int(fila,2)) for fila in matriz_ascii])

#recibe la matriz generada por cadena_a_matriz(cadenaBinaria)
def validacion(mat):
    unidas = ["".join(fila) for fila in mat]
    # por tener paridad horizontal, vertical y cruzada hamming = 4 
    alpha = 3 # hamming -1 = cantidad de errores que puede detectar
    resultado = ""
    errores = [] 
    #filas y columnas con errores 
    filas_mal = [fila for fila in unidas if fila.count('1') % 2 != 0]
    columnas_mal = [j for j in range(len(unidas[0])) if "".join([fila[j] for fila in mat]).count('1') % 2 != 0]
    #si no tienen la misma cantidad de errores -> no lo puedo corregir 
    if(paridad_cruzada_ok(mat) and len(filas_mal) == len(columnas_mal)):
        for i in range(len(unidas)):
            fila = unidas[i]
            for j in range(len(fila)):
                columna = "".join([fila[j] for fila in mat])
                if(columna.count('1') % 2 != 0 and fila.count('1') % 2 != 0):
                    errores.append((i,j))
            
        if(len(errores) == len(filas_mal) == len(columnas_mal) <= math.floor(alpha/2)):
            for i,j in errores:
                mat[i][j] = str(int(mat[i][j]) ^ 1)
            resultado = descifrar_ascii(mat)
        
    return resultado, max(len(filas_mal), len(columnas_mal))      

entrada = "10111101100111101000001010100101"
salida = "GGHHIIGHGFFGIIFGHGGGGFGGFGGFGFFG"

alf_entrada, prob_entrada = getAlfabetoProbabilidades(entrada)
alf_salida, prob_salida = getAlfabetoProbabilidades(salida)
matriz_canal = getMatrizCanal(entrada, salida)
for s in alf_entrada:
    print(f"Probabilidad a priori ({s}): {prob_entrada[alf_entrada.index(s)]}")
print(matriz_canal)
print(f"Clasificacion del canal: {clasificacion(matriz_canal)}")

print(f"H(A/B): {ruido(prob_entrada, matriz_canal)}")
print(f"H(B/A): {perdida(prob_entrada, matriz_canal)}")
print(f"I(A,B): {informacion_mutua(prob_entrada, matriz_canal)}")

matriz_reducida = reducir_canal(matriz_canal)
print(f"Canal reducido: {matriz_reducida}")

capacidad, p0 = capacidad_binaria(matriz_reducida, 0.00001)
print("Capacidad del canal:")
print(f"C(A,B) = {capacidad:.8f}")
print(f"P(0) = {p0:.8f}")
print(f"P(1) = {1 - p0:.8f}")

# La función calcula cuánto se equivoca el receptor si, cada vez que le llega una salida, adivina qué entrada se mandó usando la regla de máxima posibilidad.
# Para cada salida bj, el código recorre la columna j de la matriz del canal y se queda con la entrada que tiene el P(bj/a) más alto.
# Es la entrada que con más probabilidad produce esa salida, así que es la apuesta del receptor.
# Esa apuesta sale bien cuando realmente se mandó esa entrada y además salió bj, lo que pasa con probabilidad P(a*) · P(bj/a*).
# El código suma esos aciertos para todas las salidas y a 1 le resta el total. Lo que queda es la probabilidad de equivocarse.

print(f"Probabilidad de error: {probabilidad_error(prob_entrada, matriz_canal)}")
mat = cadena_a_matriz(entrada)
resultado, errores = validacion(mat)
print(f"Resultado: {resultado}, Errores: {errores}")
# Como la reducción es suficiente, la información mutua del canal reducido es la misma que la del original. Por eso alcanza con calcularla sobre el canal de 2×2, que es más simple.

# Forma 1, barrido (como la capacidad_binaria del ejercicio 26): se prueba p = 0, 0.00001, 0.00002, ..., 1. Para cada valor se calcula informacion_mutua([p, 1-p], matriz) y se queda con el mayor. Da I = 0.29877 en p = 0.60251. Obtuve lo mismo con la matriz original y con la reducida.