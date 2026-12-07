# 9. Dada una lista que contiene las palabras código de una codificación, implementar
# funciones en Python que resuelvan lo siguiente:
# a. obtener una cadena de caracteres con el alfabeto código.
# b. generar otra lista con las longitudes de las palabras (utilizar comprensión de listas).
# c. calcular la sumatoria de la inecuación de Kraft (utilizar las funciones anteriores).
import math

def cantidad_informacion(probabilidades:list, base=2) -> list:
    return [math.log(1/p, base) for p in probabilidades]

def entropia_fuente_nula(probabilidades: list, base=2) -> float:
    info = cantidad_informacion(probabilidades, base)
    res = 0.0
    for i in range(len(probabilidades)):
        res += probabilidades[i] * info[i]
    return res

def getAlfabetoCodigo(codigo):
    return sorted(set("".join(codigo)))

def getLongitudes(alfabeto:list):
    return [len(x) for x in alfabeto]

def sumatoria_kraft(codigo):
    r = len(getAlfabetoCodigo(codigo))
    return sum([r**-len(cod) for cod in codigo])

def getLongitudMedia(codigo, probabilidades):
    return sum([prob*len(cod) for cod,prob in zip(codigo, probabilidades)])

def getEntropiaCodigo(codigo, probabilidades):
    r=len(getAlfabetoCodigo(codigo))
    return entropia_fuente_nula(probabilidades, r)

def cumpleCotaCompacto(codigo, probabilidades):
    r=len(getAlfabetoCodigo(codigo))
    return all([len(cod) <= math.ceil(math.log(prob**-1,r)) for cod, prob in zip(codigo, probabilidades)])
    
def esCompacto(codigo, probabilidades):
    return es_univocamente_decodificable(codigo) and cumpleCotaCompacto(codigo, probabilidades)

def es_no_singular(codigo:list)->bool:
    return len(set(codigo)) == len(codigo)

def es_prefijo(codigo:list, palabra_pre:str)->bool:
    return len([palabra for palabra in codigo if codigo.index(palabra) != codigo.index(palabra_pre) and palabra.startswith(palabra_pre)]) != 0

def es_univocamente_decodificable(codigo):
    # conjunto inicial: s1 = codigo

    s1 = set(codigo)
    si = s1
    anteriores = [s1]
    es_ud = None 
    
    if not es_no_singular(codigo):
        es_ud = False

    while es_ud is None:
        
        # genera nuevo conjuto con cada par (x en s1, y en si)
        aux = set()
        for x in s1:
            for y in si:
                if x != y:
                    if y.startswith(x):
                        # x es prefijo de y -> sufijo de y
                        aux.add(y[len(x):])
                    elif x.startswith(y):
                        # y es prefijo de x -> sufijo de x
                        aux.add(x[len(y):])

        # condicines de corte: una palabra del codigo está en el nuevo conjunto o el nuevo conjunto ya se habia generado
        for palabra in aux:
            if palabra in s1:
                es_ud = False

        
        if es_ud is None and aux in anteriores:
            es_ud = True

        anteriores.append(aux)
        si = aux

    return es_ud
        

    
def es_instantaneo(codigo:list):
    #es univoco y no tiene prefijos
    return es_univocamente_decodificable(codigo) and not any([es_prefijo(codigo, palabra) for palabra in codigo]) 
        
def getClasificacionCodigo(codigo):
    res="CODIGO BLOQUE"
    if es_instantaneo(codigo):
        res="INSTANTANEO"
    elif es_univocamente_decodificable(codigo):
        res="UNIVOCO"
    elif es_no_singular(codigo):
        res="NO SINGULAR"
    return res
