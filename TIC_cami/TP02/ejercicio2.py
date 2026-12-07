import random
# Implementar funciones en Python que resuelvan lo siguiente:

# a. Dada una cadena de caracteres que representa un mensaje emitido por una fuente
# de memoria nula, devolver dos listas paralelas que contengan: el alfabeto de la
# fuente y las probabilidades de cada símbolo.

# b. Dados un número entero N, una lista que contenga el alfabeto de una fuente y otra
# con las probabilidades de cada símbolo, simular la generación de una cadena de
# caracteres de longitud N emitida por esa fuente.


def formatea_fuente(fuente):
    alfabeto = []
    probabilidades = []
    for s in fuente:
        if s in alfabeto:
            probabilidades[alfabeto.index(s)] += 1
        else:
            alfabeto.append(s)
            probabilidades.append(1)
    n = len(fuente)
    probabilidades = [p/n for p in probabilidades]
    return alfabeto, probabilidades

def getAlfabetoProbabilidades(fuente):
    alfabeto = sorted(set(fuente))
    probabilidades = [0 for _ in range(len(alfabeto))]
    for s in fuente: #cuenta las apariciones de un simbolo
        probabilidades[alfabeto.index(s)] += 1
    n = len(fuente)
    probabilidades = [p/n for p in probabilidades]
    return alfabeto, probabilidades

def getProbabilidadesAcumuladas(probabilidades:list):
    prob_acum = []
    for p in probabilidades:
        if len(prob_acum) == 0:
            prob_acum.append(p)
        else:
            prob_acum.append(prob_acum[len(prob_acum)-1] + p)
    return prob_acum




def generarMensajeMemNula(n, alfabeto,probabilidades)->str:
    prob_acum = getProbabilidadesAcumuladas(probabilidades)
    res = ""
    
    
    for i in range(n):
        x = random.random()
        #1. Obtiene las probabilidades acumuladas mayores que x
        #2. Se queda con la menor
        #3.Obtiene el indice de esa probabilidad
        #4.Obtiene el simbolo del alfabeto correspondiente al indice de la probablidad
        res+=(alfabeto[prob_acum.index([p for p in prob_acum if  x < p][0])])
    return res

fuente_s = "Holaa"
alf,prob = getAlfabetoProbabilidades(fuente_s)
print(f"FUENTE: {fuente_s}\n------ \nALFABETO: {alf} \nPROBABILIDADES: {prob} \n------- \nGENERACION: {generarMensajeMemNula(16, alf,prob)}")


