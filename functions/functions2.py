from functions.functions import *

#comparamos cuando ocupa cada caracter en ascii (8bits) respecto a cuando ocuparia con huffman
def tasaCompresionTexto(mensaje):
    sinComprimir = len(mensaje)*8
    
    huffman = codificacion_huffman(mensaje)
    comprimido = 0
    for char in mensaje:
        comprimido += len(huffman[char])
    return sinComprimir/comprimido


def codificacion_huffman(mensaje):
    if not mensaje:
        return {}

    return codificacion_huffman_probabilidades(probabilidadesTexto(mensaje))

#transforma {"aa": 0.1, "ab": 0.5, "ac": 0.4} en => {'ac': '0', 'aa': '10', 'ab': '11'}
#Se parte de los símbolos ordenados por probabilidad. Se fusionan los dos menos probables en un símbolo equivalente de probabilidad igual a la suma, repitiendo hasta quedar con dos estados. Luego, hacia atrás, se asigna 0 y 1 a los dos últimos y cada símbolo fusionado hereda el código de su padre agregando un bit
def codificacion_huffman_probabilidades(probabilidades: dict):
    if not probabilidades:
        return {}

    # caso especial, hay un unico simbolo
    if len(probabilidades) == 1:
        return {next(iter(probabilidades)): "0"}

    grupos = []
    for simbolo, probabilidad in probabilidades.items():
        grupos.append([probabilidad, {simbolo: ""}])

    # Unimos siempre los dos grupos de menor frecuencia
    while len(grupos) > 1:
        #g[0] es la frecuencia de cada gupo, ordena por ese criterio
        grupos.sort(key=lambda g: g[0])
        menor = grupos.pop(0)
        segundo = grupos.pop(0)

        for simbolo in menor[1]:
            menor[1][simbolo] = "0" + menor[1][simbolo]
        for simbolo in segundo[1]:
            segundo[1][simbolo] = "1" + segundo[1][simbolo]

        menor[1].update(segundo[1])
        grupos.append([menor[0] + segundo[0], menor[1]])

    return grupos[0][1]

# - - - - - - - - - - - - EFICIENCIA Y REDUNDANCIA

#se llama eficiencia huffman ya que solo con el mensaje no hay codificacion, proponemos huffman
def eficienciaHuffman(mensaje):
    entropia = entropiaTexto(mensaje,2)
    longMediaHuffman = longMediaCod(codificacion_huffman(mensaje), probabilidadesTexto(mensaje))
    return entropia / longMediaHuffman

#se llama redundancia huffman ya que solo con el mensaje no hay codificacion, proponemos huffman
def redundanciaHuffman(mensaje):
    return 1 - eficienciaHuffman(mensaje)

#eficiencia = H(S)/L
def eficienciaProbs(probs:dict, cod:dict):
    longMedia = longMediaCod(cod, probs)
    entropia = entropiaProbs(probs, 2)
    return entropia / longMedia

#redundancia = 1 - eficiencia
def redundanciaProbs(probs:dict, cod:dict):
    return 1 - eficienciaProbs(probs, cod)

# - - - - - - - - - - - - PRIMER TEOREMA SHANNON

def cumplePrimerShannon(mensaje):
    probabilidades = probabilidadesTexto(mensaje)
    longMedia = longMediaCod(codificacion_huffman(mensaje), probabilidades)
    entropia = entropiaTexto(mensaje, 2)
    return entropia <= longMedia < entropia + 1

def cumplePrimerShannonProbs(probs:dict, cod:dict):
    longMedia = longMediaCod(cod, probs)
    entropia = entropiaProbs(probs, 2)
    return entropia <= longMedia < entropia + 1

# - - - - - - - - - - - - CANALES DE TRANSMISION

#entrada = "10111101100111101000001010100101" (len = 32)
#salida = "GGHHIIGHGFFGIIFGHGGGGFGGFGGFGFFG" (len = 32)
def generarMatrizCanal(entrada, salida):
    alfEntrada = sorted(generarAlfabeto(entrada))    #['0', '1']
    alfSalida = sorted(generarAlfabeto(salida))    #['F', 'G', 'H', 'I']

    #[[0, 0, 0, 0], [0, 0, 0, 0]]
    mat = [[0 for _ in range(len(alfSalida))] for _ in range(len(alfEntrada))]

    for i in range(len(entrada)):
        mat[alfEntrada.index(entrada[i])][alfSalida.index(salida[i])] += 1

    for i in range(len(alfEntrada)):
        sumaFila = sum(mat[i])
        for j in range(len(alfSalida)):
            mat[i][j] /= sumaFila
    return mat  #[[0.3333, 0.6666, 0.0, 0.0], [0.1764, 0.3529, 0.2352, 0.2352]]

def mostrarMatrizCanal(entrada, salida):
    alfEntrada = sorted(generarAlfabeto(entrada))    #['0', '1']
    alfSalida = sorted(generarAlfabeto(salida))    #['F', 'G', 'H', 'I']
    mat = generarMatrizCanal(entrada, salida)
    
    print("\nMATRIZ DEL CANAL:")
    for c in alfSalida:
        print("         " + c, end="")
    print("\n")

    for i in range(len(alfEntrada)):
        print(alfEntrada[i], "= ", end="")
        for prob in mat[i]:
            print(" | ", format(prob, ".4f"), end="")
        print("\n")

def clasificarCanal(matriz, tol=0.000000001):
    filas = len(matriz)     #cantidad de filas
    cols = len(matriz[0])   #cantidad de columnas

    sin_ruido = True
    for j in range(cols):   #por cada COLUMNA nos fijamos que solo tenga un elemento no nulo
        no_nulos = 0
        for i in range(filas):  #iteramos por cada fila de esa columna  
            if abs(matriz[i][j]) > tol:
                no_nulos += 1
        if no_nulos != 1:
            sin_ruido = False

    determinante = True
    for i in range(filas):  #por cada FILA nos fijamos que solo tenga un elemento no nulo
        no_nulos = 0
        for j in range(cols):       #iteramos por cada columna de esa fila
            if abs(matriz[i][j]) > tol:
                no_nulos += 1
        if no_nulos != 1:
            determinante = False

    if sin_ruido and determinante:
        return "ambos"
    if sin_ruido:
        return "sin ruido"
    if determinante:
        return "determinante"
    return "ninguna"

# - - - - - - - - - - - - METRICAS DEL CANAL

#P(bj)
def probSalida_bj(entrada:str, salida:str, bj:str):
    matriz = generarMatrizCanal(entrada, salida)
    probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    alfSalida = sorted(generarAlfabeto(salida))
    prob = 0
    for i in range(len(matriz)):
        prob += probsEntrada[i] * matriz[i][alfSalida.index(bj)]
    return prob

#P(ai/bj)
def probAPosteriori(entrada:str, salida:str, ai:str, bj:str):
    matriz = generarMatrizCanal(entrada, salida)
    alfEntrada = sorted(generarAlfabeto(entrada))
    alfSalida = sorted(generarAlfabeto(salida))
    probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    return matriz[alfEntrada.index(ai)][alfSalida.index(bj)] * probsEntrada[alfEntrada.index[ai]] / probSalida_bj(entrada, salida, bj)

#H(A)
def entropiaAprioriA(entrada):
    if isinstance(entrada, str):
        probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    else:
        probsEntrada = entrada

    return entropiaProbs(probsEntrada, 2)

#H(B)
def entropiaDeSalidaB(matriz, entrada):
    if isinstance(entrada, str):
        probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    else:
        probsEntrada = entrada

    entropiaSalida = 0  #H(B)
    for j in range(len(matriz[0])):      #por cada COLUMNA (salida bj) P(bj)
        probSalida = 0
        for i in range(2):      #por cada FILA de esa columna
            probSalida += probsEntrada[i] * matriz[i][j]      # P(bj) = suma de P(ai) * P(bj/ai) (SE USA PAR CALCULAR H(B))
        if probSalida > 0:
            entropiaSalida += probSalida * math.log(1 / probSalida, 2)   #H(B) = suma de P(bj) * log2(1/P(bj))
    return entropiaSalida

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
    if clasificarCanal(matriz) == "determinante":
        print("\033[33m > es determinante asi que H(B/A) = 0 \033[0m")
        return 0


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
def informacionMutua(matriz, entrada):
    if isinstance(entrada, str):
        probsEntrada = [p for _, p in sorted(probabilidadesTexto(entrada).items())]   #ordenado por simbolo
    else:
        probsEntrada = entrada
    
    if clasificarCanal(matriz) == "sin ruido":
        print("\033[33m > es sin ruido asi que I(A,B) = H(A) \033[0m")
        return entropiaAprioriA(entrada)

    if clasificarCanal(matriz) == "determinante":
        print("\033[33m > es determinante asi que I(A,B) = H(B) \033[0m")
        return entropiaProbs(probsEntrada, 2)
    
    return entropiaAprioriA(entrada) - equivocacionCanal(matriz, entrada)

# - - - - - - - - - - - - CANAL REDUCIDO

#para reducir la matriz
def columnasProporcionales(matriz, j1, j2, tol=1e-3):
    filas = len(matriz)
    k = None            #constante de proporcionalidad

    for i in range(filas):          #por cada FILA comparamos las dos columnas
        a = matriz[i][j1]
        b = matriz[i][j2]

        if a == 0 and b == 0:           #ambos cero: no aporta restriccion
            continue
        if a == 0 or b == 0:            #uno cero y el otro no: no son proporcionales
            return False

        if k is None:
            k = a / b           #fijamos la constante con la primera fila util
        elif abs(a / b - k) > tol:          #otra fila con distinta razon
            return False

    return True

#fusionamos columnas proporcionales
def matrizReducida(entrada, salida):
    matriz = generarMatrizCanal(entrada, salida)
    
    a = 0
    while a < len(matriz[0]):       #por cada columna a (el largo cambia al fusionar)
        b = a + 1
        while b < len(matriz[0]):       #todas las columnas por delante de a
            if columnasProporcionales(matriz, a, b):        #2 columnas proporcionales, juntamos
                for i in range(len(matriz)):        #por cada FILA sumamos b en a y borramos b
                    matriz[i][a] += matriz[i][b]
                    matriz[i].pop(b)
                #no avanzamos b: la columna siguiente ocupa ahora el lugar de b
            else:
                b += 1          #no se fusiono, pasamos a la siguiente
        a += 1          #pasamos a la siguiente columna base

    return matriz

def mostrarMatrizReducida(entrada, salida):
    matRed = matrizReducida(entrada, salida)
    alfEntrada = sorted(generarAlfabeto(entrada))    #['0', '1']
    print("\nCANAL REDUCIDO: ")
    for i in range(len(alfEntrada)):
        print(alfEntrada[i], "= ", end="")
        for prob in matRed[i]:
            print(" | ", format(prob, ".4f"), end="")
        print("\n")

#si la matriz es de 2xN
def capacidadCanal2xN(matriz2xN, pasos=10000):

    if clasificarCanal(matriz2xN) == "sin ruido":
        print("\033[33m > es sin ruido asi que las probabilidades son equiprobables (no hace falta \"derivar\") \033[0m")
    
    mejorI = 0
    mejorX = 0

    for k in range(pasos + 1):    #itera por cada posible probabilidad de entrada (a priori):
        x = k / pasos
        #defino arbitrariamente que X = P(1) (y 1-X = P(0))
        probEntrada = [1 - x, x]    #[0.0001, 0.9999] => [0.0003, 0.9997] => ... => [0.9999, 0.0001]

        entropiaSalida = 0  #H(B)
        for j in range(len(matriz2xN[0])):      #por cada COLUMNA (salida bj) P(bj)
            probSalida = 0
            for i in range(2):      #por cada FILA de esa columna
                probSalida += probEntrada[i] * matriz2xN[i][j]      # P(bj) = suma de P(ai) * P(bj/ai) (SE USA PAR CALCULAR H(B))
            if probSalida > 0:
                entropiaSalida += probSalida * math.log(1 / probSalida, 2)   #H(B) = suma de P(bj) * log2(1/P(bj))

        # H(B/A) = suma de P(ai) * H(fila i)
        perdida = perdidaCanal(matriz2xN, probEntrada)

        info = entropiaSalida - perdida             #I(A,B) = H(B) - H(B/A) (por simetria es lo mismo que H(A) - H(A/B))
        if info > mejorI:           #nos quedamos con el maximo
            mejorI = info
            mejorX = x

    # P(0) = 1-Max(x) y P(1) = Max(x)  => representa con que valores se encuentra la maxima informacion (capacidad)
    return mejorI, 1 - mejorX, mejorX       #devuelve C, P(0), P(1)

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


# - - - - - - - - - - - - CORREGIR CON LRC Y VRC

#LRC Y VRC, busca interseccion e invierte el bit (ASUME PARIDAD PAR)
def corregirParidad(mensaje):
    # armamos las 4 filas de 8 bits
    filas = []
    for i in range(0, len(mensaje), 8):             #por cada bloque de 8 bits
        filas.append([int(b) for b in mensaje[i:i+8]])

    lrc = filas[0]                                  #primera fila: paridad longitudinal
    datos = filas[1:]                               #resto: caracteres + bit VRC

    # filas con paridad VRC incorrecta (paridad par: la suma debe ser par)
    filasMal = []
    for i in range(len(datos)):                     #por cada FILA de datos
        if sum(datos[i]) % 2 != 0:
            filasMal.append(i)

    # columnas con paridad LRC incorrecta
    colsMal = []
    for j in range(8):                              #por cada COLUMNA
        suma = 0
        for i in range(len(datos)):                 #por cada fila de esa columna
            suma += datos[i][j]
        if suma % 2 != lrc[j]:
            colsMal.append(j)

    # error simple: la interseccion de fila y columna fallidas
    if len(filasMal) == 1 and len(colsMal) == 1:
        datos[filasMal[0]][colsMal[0]] ^= 1         #invertimos el bit

    # decodificamos los 7 bits de datos de cada fila a ASCII
    texto = ""
    for fila in datos:                              #por cada caracter
        bits = "".join(str(b) for b in fila[:7])
        texto += chr(int(bits, 2))
    return texto

def probsSalidaCanal(matriz, entrada):
    #P(bj) = sum_i P(ai) * P(bj/ai)
    return [sum(entrada[i] * matriz[i][j] for i in range(len(matriz)))
            for j in range(len(matriz[0]))]

def canalCompuesto(canal1, canal2):
    #simplemente multiplica las matrices
    return [[sum(canal1[i][k] * canal2[k][j] for k in range(len(canal2)))
             for j in range(len(canal2[0]))]
            for i in range(len(canal1))]