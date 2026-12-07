
import math

# - - - - - - - - - - - - PARCIAL 2 - - - - - - - - - - - -

def informacionTexto(mensaje, r):
    #recibe un string y calcula la informacion de cada simbolo a modo de diccionario
    probs = probabilidadesTexto(mensaje)
    informacion = {
        simbolo: round(-math.log(probs[simbolo], r), 4) for simbolo in probs    #compresion de listas
        #math.log(pow(NUM, -1), 2) 
        # ES LO MISMO QUE 
        #-math.log(NUM, 2)
    }
    return informacion      #en formato {"a":1.5851, "b":0.4307}

def generarAlfabeto(mensaje):
    #recibe un string y lista todos sus simbolos fuente
    alfabeto = []
    for char in mensaje:
        if char not in alfabeto:
            alfabeto.append(char)

    return alfabeto #en formato ['L', 'J', 'M', 'K']

def generarExtensionFuente(alfabeto, probabilidades, n):
    #recibe 2 listas (alfabeto y sus probabilidades(lista o dict, de preferencia lista)) 
    #y devuelve una extension de orden N a modo de 2 listas (alfabeto y sus probabilidades)
    alfabetoExtendido = []
    probabilidadesExtendido = []
    posiciones = [0] * n
    carry = 0
    q = len(alfabeto)

    while (carry != 1):
        # construir la palabra extendida y la probabilidad
        palabra = ""
        prob = 1
        for pos in posiciones:
            palabra += alfabeto[pos]
            #el ternario distingue si probabilidades es un diccionario o un lista
            prob *= probabilidades[alfabeto[pos]] if isinstance(probabilidades, dict) else probabilidades[pos]

        alfabetoExtendido.append(palabra)
        probabilidadesExtendido.append(prob)

        # avanzar la posición
        carry = 1
        i = n - 1
        while (carry == 1 and i >= 0):
            if (posiciones[i] + 1 < q): #si encuentra una pos que no esta en su ultimo caracter
                posiciones[i] += 1
                carry = 0
            else:
                posiciones[i] = 0
                carry = 1
                i -= 1
        
    return alfabetoExtendido, probabilidadesExtendido

def entropiaProbs(probs, r):
    #recibe una lista de probabilidades o un diccionario de probabilidades y calcula la entropia total de la fuente
    entropia = 0

    if isinstance(probs, dict):
        probs = probs.values()
    
    for prob in probs:
        entropia += prob * -math.log(prob, r)

    return round(entropia, 4)     #en formato int ej: 0.9183 BITS/SIMBOLO


#se llama eficiencia huffman ya que solo con el mensaje no hay codificacion, proponemos huffman
def eficienciaHuffman(mensaje):
    entropia = entropiaTexto(mensaje,2)
    print("entropia en efic: ", entropia)
    longMediaHuffman = longMediaCod(codificacion_huffman(mensaje), probabilidadesTexto(mensaje))
    print("longMedia en efic: ", longMediaHuffman)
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

def entropiaTexto(mensaje, r):
    #recibe un string y calcula la entropia del mensaje

    #if not esMemoriaNula(mensaje):
    #    return entropiaTextoMarkov(mensaje, r)

    probs = probabilidadesTexto(mensaje)
    info = informacionTexto(mensaje, r)
    entropia = 0
    for simbolo in probs:
        entropia += probs[simbolo] * info[simbolo]

    return round(entropia, 4)     #en formato int ej: 0.9183 


def codificacion_huffman(mensaje):
    if not mensaje:
        return {}

    return codificacion_huffman_probabilidades(probabilidadesTexto(mensaje))

#transforma {"aa": 0.1, "ab": 0.5, "ac": 0.4} en => {'ac': '0', 'aa': '10', 'ab': '11'}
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

def longMediaCod(codigo, probsCod):
    #si el llamado es long_media_cod({'0': '0', '1': '1'}, {'1': 0.4, '0': 0.6})
    if isinstance(codigo, dict) and isinstance(probsCod, dict):
        return sum(len(codigo[s]) * probsCod[s] for s in codigo)
        codList = [v for k, v in sorted(codigo.items())]
        probs = [v for k, v in sorted(probsCod.items())]
        L = 0
        for i in range(len(codList)):
            L += len(codList[i])*probs[i]
        return L

    L = 0
    for i in range(len(codigo)):
        L += len(codigo[i])*probsCod[i]
    return L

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


mensaje = "000001000100000100110000001000"


print("entropia:", entropiaTexto(codificacion_huffman(mensaje),2))

print("long media", longMediaCod(codificacion_huffman(mensaje), probabilidadesTexto(mensaje)))
print("eficiencia:", eficienciaHuffman(mensaje))

probabilidades = probabilidadesTexto(mensaje)
alfabeto = generarAlfabeto(mensaje)

fuenteExtendidaO2, probabilidadesExtendidasO2 = generarExtensionFuente(alfabeto, probabilidades, 2) #extendemos la fuente de orden 2
#junto ambos diccionarios
probabilidadesFuenteExtendidaOrden2 = dict(zip(fuenteExtendidaO2, probabilidadesExtendidasO2))

codigoHuffmanOrden2 = codificacion_huffman_probabilidades(probabilidadesFuenteExtendidaOrden2)

print("long media orden 2: ", longMediaCod(codigoHuffmanOrden2, probabilidadesFuenteExtendidaOrden2))
print("eficiencia orden 2:", eficienciaProbs(probabilidadesFuenteExtendidaOrden2, codigoHuffmanOrden2))

#----------
fuenteExtendidaO3, probabilidadesExtendidasO3 = generarExtensionFuente(alfabeto, probabilidades, 3) #extendemos la fuente de orden 2
#junto ambos diccionarios
probabilidadesFuenteExtendidaOrden3 = dict(zip(fuenteExtendidaO3, probabilidadesExtendidasO3))

codigoHuffmanOrden3 = codificacion_huffman_probabilidades(probabilidadesFuenteExtendidaOrden3)

print("long media orden 3: ", longMediaCod(codigoHuffmanOrden3, probabilidadesFuenteExtendidaOrden3))
print("eficiencia orden 3:", eficienciaProbs(probabilidadesFuenteExtendidaOrden3, codigoHuffmanOrden3))